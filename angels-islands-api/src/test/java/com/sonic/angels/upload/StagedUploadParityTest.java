package com.sonic.angels.upload;

import com.fasterxml.jackson.databind.ObjectMapper;
import jakarta.servlet.http.HttpServletRequest;
import org.junit.jupiter.api.Test;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.SpringBootConfiguration;
import org.springframework.boot.autoconfigure.EnableAutoConfiguration;
import org.springframework.boot.autoconfigure.jdbc.DataSourceAutoConfiguration;
import org.springframework.boot.test.context.SpringBootTest;
import org.springframework.boot.test.web.server.LocalServerPort;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Import;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestParam;
import org.springframework.web.bind.annotation.RestController;
import org.springframework.web.multipart.MaxUploadSizeExceededException;
import org.springframework.web.multipart.MultipartException;
import org.springframework.web.multipart.MultipartFile;
import org.springframework.web.servlet.DispatcherServlet;

import java.io.ByteArrayOutputStream;
import java.io.IOException;
import java.io.InputStream;
import java.net.URI;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.security.MessageDigest;
import java.text.Normalizer;
import java.util.ArrayList;
import java.util.HexFormat;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.UUID;
import java.util.concurrent.ConcurrentHashMap;

import static org.assertj.core.api.Assertions.assertThat;
import static org.assertj.core.api.Assertions.assertThatThrownBy;

/**
 * An upload staged in the bucket must reach a controller as the very same MultipartFile its part would have made:
 * same field, file name, content type, size, emptiness and bytes, with the request's other fields as they were.
 * A real Tomcat with the API's resolver gets each file twice — as the multipart part a browser (or Python's
 * requests) sends, and as a staged reference — and what the controller sees is compared field by field.
 */
@SpringBootTest(classes = StagedUploadParityTest.EchoApp.class, webEnvironment = SpringBootTest.WebEnvironment.RANDOM_PORT)
class StagedUploadParityTest {

    /** The bucket, as the resolver sees it in this test. */
    static final Map<String, byte[]> BUCKET = new ConcurrentHashMap<>();
    static final String BOUNDARY = "----staged-parity-7f3a9c";

    @SpringBootConfiguration
    @EnableAutoConfiguration(exclude = DataSourceAutoConfiguration.class)
    @Import(Echo.class)
    static class EchoApp {
        @Bean(name = DispatcherServlet.MULTIPART_RESOLVER_BEAN_NAME)
        StagedMultipartResolver multipartResolver() {
            return new StagedMultipartResolver((key, target) -> Files.write(target, BUCKET.get(key)), -1, -1, null);
        }
    }

    /** Reports what an upload endpoint would get: every file of "files" and the request's other fields. */
    @RestController
    static class Echo {
        @PostMapping("/echo")
        public Map<String, Object> echo(@RequestParam("files") MultipartFile[] files,
                                        @RequestParam(value = "lastModified", required = false) Long[] lastModified,
                                        @RequestParam(required = false) String galleryId,
                                        HttpServletRequest req) throws Exception {
            List<Map<String, Object>> out = new ArrayList<>();
            for (MultipartFile f : files) {
                Map<String, Object> m = new LinkedHashMap<>();
                m.put("name", f.getName());
                m.put("originalFilename", f.getOriginalFilename());
                m.put("contentType", f.getContentType());
                m.put("size", f.getSize());
                m.put("empty", f.isEmpty());
                m.put("bytes", sha256(f.getBytes()));
                try (InputStream in = f.getInputStream()) { m.put("stream", sha256(in.readAllBytes())); }
                out.add(m);
            }
            Map<String, Object> r = new LinkedHashMap<>();
            r.put("files", out);
            r.put("lastModified", lastModified == null ? null : List.of(lastModified));
            r.put("galleryId", galleryId);
            r.put("params", new ArrayList<>(req.getParameterMap().keySet()));
            return r;
        }
    }

    @LocalServerPort
    int port;

    @Autowired
    StagedMultipartResolver resolver;

    private final ObjectMapper json = new ObjectMapper();
    private final HttpClient http = HttpClient.newHttpClient();

    /** A file as the client holds it: its name, the content type its part carries (null: no header), its bytes. */
    record Upload(String name, String type, byte[] bytes) {}

    @Test
    void aStagedFileReachesTheControllerAsItsPartWould() throws Exception {
        List<Upload> uploads = List.of(
            new Upload("IMG_0001.JPG", "image/jpeg", bytes(3_000)),
            new Upload("Ảnh chụp màn hình 2026-12-10 lúc 10.31.png", "image/png", bytes(70_000)),
            new Upload(Normalizer.normalize("Đà Lạt mùa hoa.jpg", Normalizer.Form.NFD), "image/jpeg", bytes(1_234)),
            new Upload("my \"quoted\" photo.heic", "application/octet-stream", bytes(900)),
            new Upload("two\nlines\r.jpg", "image/jpeg", bytes(10)),
            new Upload("100% real a%22b.jpg", "image/jpeg", bytes(11)),
            new Upload("back\\slash;semi=colon.jpg", "image/jpeg", bytes(12)),
            new Upload("=?utf-8?B?w4FuaA==?=.jpg", "image/jpeg", bytes(13)),
            new Upload("hoa đào 🌸.webp", "image/webp", bytes(14)),
            new Upload("VIDEO 0001.MOV", "video/quicktime", bytes(200_000)),
            new Upload("noext", null, bytes(15)),
            new Upload("empty.txt", "text/plain", new byte[0]),
            new Upload(".hidden.gif", "image/gif", bytes(16)),
            new Upload("blob", "application/octet-stream", bytes(17)),
            new Upload("", "image/png", bytes(18))
        );
        for (Upload u : uploads) {
            Map<?, ?> asPart = post(multipart(List.of(u), false));
            Map<?, ?> asStaged = post(multipart(List.of(u), true));
            assertThat(asStaged).as("staged %s", u.name()).isEqualTo(asPart);
            assertThat(((List<?>) asPart.get("files"))).hasSize(1);
        }
    }

    @Test
    void severalFilesKeepTheirOrderAndTheOtherFieldsTheirs() throws Exception {
        List<Upload> uploads = List.of(new Upload("a.jpg", "image/jpeg", bytes(5)), new Upload("b.png", "image/png", bytes(6)),
                new Upload("c.mp4", "video/mp4", bytes(7)));
        Map<?, ?> asPart = post(multipart(uploads, false));
        Map<?, ?> asStaged = post(multipart(uploads, true));
        assertThat(asStaged).isEqualTo(asPart);
        assertThat((List<Object>) asStaged.get("params")).doesNotContain("staged:files").contains("lastModified", "galleryId");
        assertThat(asStaged.get("lastModified")).isEqualTo(List.of(1700000000000L, 1700000000001L, 1700000000002L));
    }

    @Test
    void localCopiesAreGoneOnceTheRequestIsDone() throws Exception {
        long before = stagedTempFiles();
        post(multipart(List.of(new Upload("x.jpg", "image/jpeg", bytes(50_000))), true));
        assertThat(stagedTempFiles()).isEqualTo(before);
    }

    @Test
    void onlyFilesUnderIncomingCanBeNamed() {
        List<String> asked = new ArrayList<>();
        StagedMultipartResolver r = new StagedMultipartResolver((key, target) -> asked.add(key), -1, -1, null);
        for (String key : List.of("galleries/12/someone-else.jpg", "incoming/../galleries/1.jpg", "incoming/", "x"))
            assertThatThrownBy(() -> r.fetch("files", "{\"key\":\"" + key + "\",\"name\":\"x.jpg\"}"))
                    .isInstanceOf(MultipartException.class);
        assertThat(asked).isEmpty();
    }

    @Test
    void theUploadLimitsHoldForStagedFiles() throws Exception {
        String key = StagedMultipartResolver.STAGING_PREFIX + UUID.randomUUID();
        BUCKET.put(key, bytes(2_000));
        StagedMultipartResolver limited = new StagedMultipartResolver((k, target) -> Files.write(target, BUCKET.get(k)), 1_000, -1, null);
        org.springframework.mock.web.MockHttpServletRequest req = new org.springframework.mock.web.MockHttpServletRequest("POST", "/echo");
        req.setContentType("multipart/form-data; boundary=" + BOUNDARY);
        org.springframework.mock.web.MockPart ref = new org.springframework.mock.web.MockPart("staged:files",
                ("{\"key\":\"" + key + "\",\"name\":\"big.jpg\"}").getBytes(StandardCharsets.UTF_8));
        req.addPart(ref);
        req.addParameter("staged:files", "{\"key\":\"" + key + "\",\"name\":\"big.jpg\"}");
        long before = stagedTempFiles();
        assertThatThrownBy(() -> limited.resolveMultipart(req)).isInstanceOf(MaxUploadSizeExceededException.class);
        assertThat(stagedTempFiles()).isEqualTo(before);
    }

    // ── requests as clients build them ──

    /** The multipart body a browser builds from a FormData; staged: each file as its reference field instead. */
    private byte[] multipart(List<Upload> uploads, boolean staged) throws IOException {
        ByteArrayOutputStream b = new ByteArrayOutputStream();
        for (Upload u : uploads) {
            if (staged) {
                String key = StagedMultipartResolver.STAGING_PREFIX + UUID.randomUUID();
                BUCKET.put(key, u.bytes());
                Map<String, Object> ref = new LinkedHashMap<>();
                ref.put("key", key);
                ref.put("name", u.name());
                ref.put("type", u.type());
                field(b, "staged:files", json.writeValueAsString(ref));
            } else {
                b.write(("--" + BOUNDARY + "\r\nContent-Disposition: form-data; name=\"files\"; filename=\"" + escape(u.name()) + "\"\r\n").getBytes(StandardCharsets.UTF_8));
                if (u.type() != null) b.write(("Content-Type: " + u.type() + "\r\n").getBytes(StandardCharsets.UTF_8));
                b.write("\r\n".getBytes(StandardCharsets.UTF_8));
                b.write(u.bytes());
                b.write("\r\n".getBytes(StandardCharsets.UTF_8));
            }
        }
        for (int i = 0; i < uploads.size(); i++) field(b, "lastModified", String.valueOf(1700000000000L + i));
        field(b, "galleryId", "42");
        b.write(("--" + BOUNDARY + "--\r\n").getBytes(StandardCharsets.UTF_8));
        return b.toByteArray();
    }

    /** What browsers (HTML's multipart/form-data rules) and urllib3 do to a name in a part header. */
    private static String escape(String s) {
        return s.replace("\n", "%0A").replace("\r", "%0D").replace("\"", "%22");
    }

    private static void field(ByteArrayOutputStream b, String name, String value) throws IOException {
        b.write(("--" + BOUNDARY + "\r\nContent-Disposition: form-data; name=\"" + name + "\"\r\n\r\n" + value + "\r\n").getBytes(StandardCharsets.UTF_8));
    }

    private Map<?, ?> post(byte[] body) throws Exception {
        HttpResponse<String> r = http.send(HttpRequest.newBuilder(URI.create("http://localhost:" + port + "/echo"))
                .header("Content-Type", "multipart/form-data; boundary=" + BOUNDARY)
                .POST(HttpRequest.BodyPublishers.ofByteArray(body)).build(), HttpResponse.BodyHandlers.ofString(StandardCharsets.UTF_8));
        assertThat(r.statusCode()).as(r.body()).isEqualTo(200);
        return json.readValue(r.body(), Map.class);
    }

    private static long stagedTempFiles() throws IOException {
        try (var s = Files.list(java.nio.file.Path.of(System.getProperty("java.io.tmpdir")))) {
            return s.filter(p -> p.getFileName().toString().startsWith("staged-")).count();
        }
    }

    private static byte[] bytes(int n) {
        byte[] b = new byte[n];
        new java.util.Random(n).nextBytes(b);
        return b;
    }

    private static String sha256(byte[] b) throws Exception {
        return HexFormat.of().formatHex(MessageDigest.getInstance("SHA-256").digest(b));
    }
}
