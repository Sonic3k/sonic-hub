package com.sonic.angels.upload;

import com.sonic.angels.service.StorageService;
import org.springframework.boot.autoconfigure.web.servlet.MultipartProperties;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

import java.time.Duration;
import java.util.List;
import java.util.UUID;

/**
 * Step one of an upload that does not pass through the API: a URL per file to PUT it straight into the bucket,
 * under incoming/. Step two is the upload request the client always sends, naming each staged file in a field
 * "staged:<field>" instead of carrying it (StagedMultipartResolver). What goes wrong here, the client takes as
 * "send it the old way"; a file over the upload limit is refused here too, and then by the old way as before.
 * A write: with ADMIN_TOKEN set it needs the token, as the uploads do (AdminTokenFilter).
 */
@RestController
@RequestMapping("/api/uploads")
public class StagedUploadController {

    /** B2 takes one PUT of up to 5 GB. */
    static final long MAX_PUT_BYTES = 5_000_000_000L;
    static final int MAX_FILES = 500;
    static final Duration URL_TTL = Duration.ofHours(2);

    public record StageRequest(String name, Long size, String type) {}

    public record StageTicket(String key, String url, String method) {}

    private final StorageService storage;
    private final long maxBytes;

    public StagedUploadController(StorageService storage, MultipartProperties multipart) {
        this.storage = storage;
        long limit = multipart.getMaxFileSize().toBytes();
        this.maxBytes = limit >= 0 ? Math.min(limit, MAX_PUT_BYTES) : MAX_PUT_BYTES;
    }

    @PostMapping("/stage")
    public List<StageTicket> stage(@RequestBody List<StageRequest> files) {
        if (!storage.isConfigured()) throw new IllegalStateException("storage not configured");
        if (files == null || files.isEmpty() || files.size() > MAX_FILES)
            throw new IllegalArgumentException("Stage 1 to " + MAX_FILES + " files at a time");
        for (StageRequest f : files) {
            if (f == null || f.size() == null || f.size() < 0 || f.size() > maxBytes)
                throw new IllegalArgumentException("Cannot stage " + (f == null ? "nothing" : f.name()) + ": size must be 0 to " + maxBytes);
        }
        return files.stream().map(f -> {
            String key = StagedMultipartResolver.STAGING_PREFIX + UUID.randomUUID();
            return new StageTicket(key, storage.presignPut(key, URL_TTL), "PUT");
        }).toList();
    }
}
