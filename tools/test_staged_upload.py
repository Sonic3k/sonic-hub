"""Tests of staged_upload.py against a local fake of the API and the bucket.  python3 -m unittest tools/test_staged_upload.py"""
import email.parser
import email.policy
import http.server
import json
import os
import sys
import tempfile
import threading
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import staged_upload  # noqa: E402


class Fake(http.server.BaseHTTPRequestHandler):
    calls = []          # (method, path, headers, body)
    stage_status = 200

    def _body(self):
        return self.rfile.read(int(self.headers.get("Content-Length") or 0))

    def do_POST(self):
        body = self._body()
        Fake.calls.append(("POST", self.path, dict(self.headers), body))
        if self.path == "/api/uploads/stage":
            if Fake.stage_status != 200:
                return self._send(Fake.stage_status, b"{}")
            host = f"http://127.0.0.1:{self.server.server_port}"
            asked = json.loads(body)
            return self._send(200, json.dumps([{"key": f"incoming/{i}", "url": f"{host}/bucket/incoming/{i}?sig=x", "method": "PUT"}
                                               for i, _ in enumerate(asked)]).encode())
        return self._send(200, b'{"ok": true}')

    def do_PUT(self):
        Fake.calls.append(("PUT", self.path, dict(self.headers), self._body()))
        self._send(200, b"")

    def _send(self, status, body):
        self.send_response(status)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *a):
        pass


def parts(body, content_type):
    """The parts of a multipart body: [(name, filename, content type, bytes)]."""
    msg = email.parser.BytesParser(policy=email.policy.HTTP).parsebytes(b"Content-Type: " + content_type.encode() + b"\r\n\r\n" + body)
    return [(p.get_param("name", header="content-disposition"), p.get_filename(), p.get("Content-Type"), p.get_payload(decode=True))
            for p in msg.iter_parts()]


class StagedUploadTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Fake)
        threading.Thread(target=cls.server.serve_forever, daemon=True).start()
        cls.api = f"http://127.0.0.1:{cls.server.server_port}/api"

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()

    def setUp(self):
        Fake.calls.clear()
        Fake.stage_status = 200

    def test_post_staged_names_the_file_and_keeps_the_fields(self):
        r = staged_upload.post_staged(self.api + "/media-files/upload", files={"file": ("Bài 1.jpg", b"JPEGDATA", "image/jpeg")},
                                      data={"collectionId": "c1"}, headers={"X-Admin-Token": "t"}, timeout=10)
        self.assertEqual(r.json(), {"ok": True})
        stage, put, post = Fake.calls
        self.assertEqual(json.loads(stage[3]), [{"name": "Bài 1.jpg", "size": 8, "type": "image/jpeg"}])
        self.assertEqual(stage[2].get("X-Admin-Token"), "t")
        self.assertEqual((put[3], put[2].get("Content-Type"), put[2].get("X-Admin-Token")), (b"JPEGDATA", "image/jpeg", None))
        got = {n: (f, v) for n, f, _, v in parts(post[3], post[2]["Content-Type"])}
        self.assertEqual(got["collectionId"], (None, b"c1"))
        self.assertEqual(json.loads(got["staged:file"][1]), {"key": "incoming/0", "name": "Bài 1.jpg", "type": "image/jpeg"})
        self.assertNotIn("file", got)

    def test_post_staged_sends_the_file_when_staging_fails(self):
        Fake.stage_status = 503
        staged_upload.post_staged(self.api + "/import/raw", files=[("file", ("a.mp4", b"MP4"))], data={"path": "x/a.mp4"}, timeout=10)
        post = Fake.calls[-1]
        got = {n: (f, t, v) for n, f, t, v in parts(post[3], post[2]["Content-Type"])}
        self.assertEqual(got["file"], ("a.mp4", None, b"MP4"))
        self.assertEqual(got["path"][2], b"x/a.mp4")

    def test_stage_path_streams_the_file_and_returns_the_field(self):
        with tempfile.NamedTemporaryFile(delete=False) as f:
            f.write(b"V" * 300000)
        try:
            ref = staged_upload.stage_path(self.api + "/media-files/upload", f.name, "IMG_1.MOV", "video/quicktime", timeout=10)
            self.assertEqual(json.loads(ref), {"key": "incoming/0", "name": "IMG_1.MOV", "type": "video/quicktime"})
            stage, put = Fake.calls
            self.assertEqual(json.loads(stage[3]), [{"name": "IMG_1.MOV", "size": 300000, "type": "video/quicktime"}])
            self.assertEqual((len(put[3]), put[2].get("Content-Type")), (300000, "video/quicktime"))
            Fake.calls.clear()
            ref = staged_upload.stage_path(self.api + "/import/raw", f.name, "IMG_1.MOV", None, timeout=10)
            self.assertIsNone(json.loads(ref)["type"])
            self.assertIsNone(Fake.calls[1][2].get("Content-Type"))
        finally:
            os.unlink(f.name)

    def test_stage_path_gives_none_when_the_file_cannot_go_that_way(self):
        with tempfile.NamedTemporaryFile(delete=False) as f:
            f.write(b"x")
        try:
            Fake.stage_status = 500
            self.assertIsNone(staged_upload.stage_path(self.api + "/media-files/upload", f.name, "a.jpg", "image/jpeg", timeout=10))
            self.assertIsNone(staged_upload.stage_path("http://127.0.0.1:1/upload", f.name, "a.jpg", "image/jpeg", timeout=10))
            self.assertIsNone(staged_upload.stage_path(self.api + "/media-files/upload", f.name + ".gone", "a.jpg", "image/jpeg", timeout=10))
        finally:
            os.unlink(f.name)


if __name__ == "__main__":
    unittest.main()
