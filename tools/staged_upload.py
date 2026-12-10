"""Upload to the Angels Islands API (or Mushroom Hills') without the files passing through the API's network.

    from staged_upload import post_staged
    r = post_staged("https://angels-islands-api-production.up.railway.app/api/media-files/upload",
                    files=[("file", ("photo.jpg", open("photo.jpg", "rb"), "image/jpeg"))],
                    data={"collectionId": "…", "lastModified": 1733812345000})
    r.raise_for_status()
    media = r.json()

It takes the same files and data as requests.post (and its other keyword arguments) and returns the endpoint's own
answer. Railway bills every byte the API sends out, and an upload used to come in and go straight back out to the
bucket: here each file is PUT straight into the bucket (with a URL from <api>/uploads/stage), and the same request
goes to the same endpoint naming each file in a field "staged:<field>". The API takes the file from the bucket and
does everything it always did with an upload. If staging fails, the request is sent the old way, files and all.
A script that streams its own multipart body (big files) can stage each file with stage_path instead.
"""
import json
import mimetypes
import os

import requests

MAX_STAGED = 5_000_000_000  # B2 takes one PUT of up to 5 GB; a bigger file goes the old way
USER_AGENT = "staged-upload/1.0"


def post_staged(url, files, data=None, session=None, **kwargs):
    http = session or requests
    parts = _parts(files)
    stage_url = _stage_url(url)
    if stage_url and parts and all(p["size"] <= MAX_STAGED for p in parts if p["file"]):
        try:
            fields = _stage(http, stage_url, [p for p in parts if p["file"]], kwargs)
            return http.post(url, data=data, files=fields + [p["raw"] for p in parts if not p["file"]], **kwargs)
        except (requests.RequestException, ValueError, KeyError) as e:
            print(f"[staged-upload] direct upload unavailable ({e}); sending the files through the API")
    return http.post(url, data=data, files=[p["raw"] for p in parts], **kwargs)


def stage_path(url, path, name, ctype=None, session=None, headers=None, timeout=300):
    """For a script that builds its own multipart body (to stream a big file from disk): puts the file straight into
    the bucket, streamed, and returns the value to send in a field "staged:<field>" in place of the file's part. name and
    ctype are what that part would have said (filename, Content-Type; None: no Content-Type). None when the file cannot
    go that way: then send it the old way."""
    stage_url = _stage_url(url)
    try:
        size = os.path.getsize(path)
        if not stage_url or size > MAX_STAGED:
            return None
        # the API gets the request's own headers (an admin token, say); the bucket gets none of them
        r = (session or requests).post(stage_url, json=[{"name": name, "size": size, "type": ctype}],
                                       headers={"User-Agent": USER_AGENT, **(headers or {})}, timeout=timeout)
        r.raise_for_status()
        ticket = r.json()[0]
        with open(path, "rb") as fh:
            put = requests.put(ticket["url"], data=fh, headers={"Content-Type": ctype} if ctype else {}, timeout=timeout)
        put.raise_for_status()
        return json.dumps({"key": ticket["key"], "name": name, "type": ctype})
    except (requests.RequestException, OSError, ValueError, KeyError, IndexError, TypeError) as e:
        print(f"[staged-upload] direct upload unavailable ({e}); sending the file through the API")
        return None


def _parts(files):
    """Each file as requests would send it: the name in its part, the content type (None: the part has none), the bytes."""
    out = []
    for field, value in (files.items() if isinstance(files, dict) else files):
        if isinstance(value, (tuple, list)):
            filename, body = value[0], value[1]
            ctype = value[2] if len(value) > 2 else None
        else:
            filename, body, ctype = requests.utils.guess_filename(value) or field, value, None
        if hasattr(body, "read"):
            body = body.read()
        if isinstance(body, str):
            body = body.encode("utf-8")
        is_file = filename is not None
        raw = (field, (filename, body) if ctype is None else (filename, body, ctype))
        out.append({"field": field, "name": filename, "type": ctype, "body": body, "size": len(body), "file": is_file, "raw": raw})
    return out


def _stage_url(url):
    i = url.find("/api/")
    return url[:i] + "/api/uploads/stage" if i >= 0 else None


def _stage(http, stage_url, parts, kwargs):
    timeout = kwargs.get("timeout", 300)
    # the API gets the request's own headers (an admin token, say); the bucket gets none of them
    headers = {"User-Agent": USER_AGENT, **(kwargs.get("headers") or {})}
    r = http.post(stage_url, json=[{"name": p["name"], "size": p["size"], "type": p["type"]} for p in parts],
                  headers=headers, timeout=timeout)
    r.raise_for_status()
    tickets = r.json()
    if not isinstance(tickets, list) or len(tickets) != len(parts):
        raise ValueError("staging gave no URL for some files")
    fields = []
    for p, t in zip(parts, tickets):
        put = requests.put(t["url"], data=p["body"], headers={"Content-Type": p["type"]} if p["type"] else {}, timeout=timeout)
        put.raise_for_status()
        ref = {"key": t["key"], "name": p["name"], "type": p["type"]}
        fields.append((f"staged:{p['field']}", (None, json.dumps(ref))))
    return fields


if __name__ == "__main__":
    import sys
    if len(sys.argv) < 3:
        sys.exit("usage: staged_upload.py <endpoint url> <file>... (sends them as field 'files')")
    endpoint, paths = sys.argv[1], sys.argv[2:]
    # the content type a browser would give each file: from its extension
    files = [("files", (os.path.basename(p), open(p, "rb"), mimetypes.guess_type(p)[0] or "application/octet-stream")) for p in paths]
    resp = post_staged(endpoint, files=files, timeout=600)
    print(resp.status_code, resp.text[:2000])
