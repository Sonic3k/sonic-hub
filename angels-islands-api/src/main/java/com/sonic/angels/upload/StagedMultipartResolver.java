package com.sonic.angels.upload;

import com.fasterxml.jackson.databind.JsonNode;
import com.fasterxml.jackson.databind.ObjectMapper;
import jakarta.servlet.http.HttpServletRequest;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.http.ContentDisposition;
import org.springframework.util.LinkedMultiValueMap;
import org.springframework.util.MultiValueMap;
import org.springframework.web.multipart.MaxUploadSizeExceededException;
import org.springframework.web.multipart.MultipartException;
import org.springframework.web.multipart.MultipartFile;
import org.springframework.web.multipart.MultipartHttpServletRequest;
import org.springframework.web.multipart.support.DefaultMultipartHttpServletRequest;
import org.springframework.web.multipart.support.StandardServletMultipartResolver;

import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.Collections;
import java.util.Enumeration;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.regex.Pattern;

/*
 * Uploads that skip the API's network. A client may put a file straight into the bucket under incoming/ (with a URL
 * from POST /api/uploads/stage) and then send the very request it sent before, with each file part replaced by a
 * text field "staged:<field>" that names it: {"key": "incoming/<uuid>", "name": <the file's name>, "type": <the
 * part's content type>}. This resolver fetches each such file from the bucket to local disk (the bucket to the API
 * is free; the API to the bucket was what an upload cost) and hands the controllers the same MultipartFile[] they
 * get today, with the name and content type worked out exactly as Spring works them out from a part. Nothing after
 * this point knows the difference, apart from the code that stores an upload, which copies the file inside B2.
 * Requests with real file parts are untouched.
 */
public class StagedMultipartResolver extends StandardServletMultipartResolver {

    private static final Logger log = LoggerFactory.getLogger(StagedMultipartResolver.class);

    public static final String FIELD_PREFIX = "staged:";
    public static final String STAGING_PREFIX = "incoming/";
    private static final Pattern STAGING_KEY = Pattern.compile("incoming/[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}");

    /** Fetches an object of the bucket to a local file. */
    @FunctionalInterface
    public interface StagedSource {
        void download(String key, Path target) throws IOException;
    }

    private final StagedSource source;
    private final long maxFileSize;
    private final long maxRequestSize;
    private final Path tempDir;
    private final ObjectMapper json = new ObjectMapper();

    /** Sizes as spring.servlet.multipart gives them (negative: no limit); tempDir null: the system's. */
    public StagedMultipartResolver(StagedSource source, long maxFileSize, long maxRequestSize, Path tempDir) {
        this.source = source;
        this.maxFileSize = maxFileSize;
        this.maxRequestSize = maxRequestSize;
        this.tempDir = tempDir;
    }

    @Override
    public MultipartHttpServletRequest resolveMultipart(HttpServletRequest request) throws MultipartException {
        MultipartHttpServletRequest parsed = super.resolveMultipart(request);
        Map<String, String[]> staged = new LinkedHashMap<>();
        parsed.getParameterMap().forEach((k, v) -> { if (k.startsWith(FIELD_PREFIX)) staged.put(k, v); });
        if (staged.isEmpty()) return parsed;

        MultiValueMap<String, MultipartFile> files = new LinkedMultiValueMap<>(parsed.getMultiFileMap());
        long total = Math.max(0, request.getContentLengthLong());
        try {
            for (Map.Entry<String, String[]> e : staged.entrySet()) {
                String field = e.getKey().substring(FIELD_PREFIX.length());
                for (String ref : e.getValue()) {
                    StagedMultipartFile f = fetch(field, ref);
                    files.add(field, f);
                    total += f.getSize();
                    if (maxFileSize >= 0 && f.getSize() > maxFileSize) throw new MaxUploadSizeExceededException(maxFileSize);
                    if (maxRequestSize >= 0 && total > maxRequestSize) throw new MaxUploadSizeExceededException(maxRequestSize);
                }
            }
        } catch (RuntimeException ex) {
            deleteLocal(files);
            throw ex;
        }
        return new StagedRequest(parsed, files);
    }

    @Override
    public void cleanupMultipart(MultipartHttpServletRequest request) {
        super.cleanupMultipart(request);
        deleteLocal(request.getMultiFileMap());
    }

    StagedMultipartFile fetch(String field, String ref) {
        JsonNode node;
        try {
            node = json.readTree(ref);
        } catch (IOException ex) {
            throw new MultipartException("Staged upload is not readable: " + ref, ex);
        }
        String key = text(node, "key");
        if (key == null || !STAGING_KEY.matcher(key).matches())
            throw new MultipartException("Staged upload has no key under " + STAGING_PREFIX + ": " + key);
        String name = text(node, "name");
        String filename = filenameOfPart(field, name != null ? name : "");
        Path local = null;
        try {
            local = tempDir != null ? Files.createTempFile(tempDir, "staged-", ".upload") : Files.createTempFile("staged-", ".upload");
            source.download(key, local);
            return new StagedMultipartFile(field, filename, text(node, "type"), local, key);
        } catch (IOException | RuntimeException ex) {
            if (local != null) try { Files.deleteIfExists(local); } catch (IOException ignored) { }
            throw new MultipartException("Staged upload could not be fetched: " + key, ex);
        }
    }

    /**
     * The name Spring gives a file part: browsers (and Python's requests) write the file's name into the part's
     * Content-Disposition with ", CR and LF escaped, and Spring reads it back with ContentDisposition.parse. The
     * same header is built here and read the same way, so a staged file gets the very name its part would have.
     */
    static String filenameOfPart(String field, String fileName) {
        String header = "form-data; name=\"" + escape(field) + "\"; filename=\"" + escape(fileName) + "\"";
        return ContentDisposition.parse(header).getFilename();
    }

    private static String escape(String s) {
        return s.replace("\n", "%0A").replace("\r", "%0D").replace("\"", "%22");
    }

    private static String text(JsonNode node, String field) {
        JsonNode v = node.get(field);
        return v == null || v.isNull() ? null : v.asText();
    }

    private static void deleteLocal(MultiValueMap<String, MultipartFile> files) {
        files.values().forEach(list -> list.forEach(f -> {
            if (f instanceof StagedMultipartFile s) {
                try { Files.deleteIfExists(s.getPath()); } catch (IOException ex) { log.warn("could not delete {}: {}", s.getPath(), ex.getMessage()); }
            }
        }));
    }

    /** The parsed request with the staged files in place of their reference fields, which it no longer shows. */
    static final class StagedRequest extends DefaultMultipartHttpServletRequest {
        StagedRequest(MultipartHttpServletRequest parsed, MultiValueMap<String, MultipartFile> files) {
            super(parsed, files, Collections.emptyMap(), Collections.emptyMap());
        }

        @Override
        public String getParameter(String name) {
            return name.startsWith(FIELD_PREFIX) ? null : super.getParameter(name);
        }

        @Override
        public String[] getParameterValues(String name) {
            return name.startsWith(FIELD_PREFIX) ? null : super.getParameterValues(name);
        }

        @Override
        public Enumeration<String> getParameterNames() {
            List<String> names = Collections.list(super.getParameterNames());
            names.removeIf(n -> n.startsWith(FIELD_PREFIX));
            return Collections.enumeration(names);
        }

        @Override
        public Map<String, String[]> getParameterMap() {
            Map<String, String[]> m = new LinkedHashMap<>(super.getParameterMap());
            m.keySet().removeIf(n -> n.startsWith(FIELD_PREFIX));
            return Collections.unmodifiableMap(m);
        }
    }
}
