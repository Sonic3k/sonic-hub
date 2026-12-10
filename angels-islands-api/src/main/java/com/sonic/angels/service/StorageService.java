package com.sonic.angels.service;

import com.sonic.angels.model.entity.MediaFile;
import com.sonic.angels.upload.StagedMultipartFile;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.stereotype.Service;
import org.springframework.web.multipart.MultipartFile;
import software.amazon.awssdk.auth.credentials.AwsBasicCredentials;
import software.amazon.awssdk.auth.credentials.StaticCredentialsProvider;
import software.amazon.awssdk.core.sync.RequestBody;
import software.amazon.awssdk.regions.Region;
import software.amazon.awssdk.services.s3.S3Client;
import software.amazon.awssdk.services.s3.S3Configuration;
import software.amazon.awssdk.services.s3.model.*;
import software.amazon.awssdk.services.s3.presigner.S3Presigner;

import jakarta.annotation.PostConstruct;
import java.io.IOException;
import java.io.InputStream;
import java.net.URI;
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.StandardCopyOption;
import java.time.Duration;

@Service
public class StorageService {

    @Value("${storage.b2.endpoint}") private String endpoint;
    @Value("${storage.b2.region}") private String region;
    @Value("${storage.b2.key-id}") private String keyId;
    @Value("${storage.b2.app-key}") private String appKey;
    @Value("${storage.b2.bucket}") private String bucket;
    @Value("${storage.cdn-base-url}") private String cdnBaseUrl;
    @Value("${storage.prefix}") private String prefix;
    /** Path-style URLs for S3-compatible test servers; B2 itself works either way. */
    @Value("${storage.b2.path-style:false}") private boolean pathStyle;
    /** The private bucket for game files (ROMs, DOS games, saves): never behind the CDN, read only through the API. */
    @Value("${storage.b2.games-bucket:sonic-hub-games}") private String gamesBucket;
    /** His music (the audio of his song lists): a folder of its own (music/, next to the photos' root), read only through
     *  /api/music/tracks/{key}/audio. Moving it to a bucket of its own = copying the folder and setting the bucket. */
    @Value("${storage.b2.music-bucket:${storage.b2.bucket}}") private String musicBucket;
    @Value("${storage.b2.music-root:music}") private String musicRoot;

    private static final Logger log = LoggerFactory.getLogger(StorageService.class);

    private S3Client s3Client;
    private S3Presigner presigner;

    @PostConstruct
    public void init() {
        if (keyId == null || keyId.isBlank()) return;
        s3Client = S3Client.builder()
            .endpointOverride(URI.create(endpoint))
            .region(Region.of(region))
            .credentialsProvider(StaticCredentialsProvider.create(AwsBasicCredentials.create(keyId, appKey)))
            .forcePathStyle(pathStyle)
            .build();
        presigner = S3Presigner.builder()
            .endpointOverride(URI.create(endpoint))
            .region(Region.of(region))
            .credentialsProvider(StaticCredentialsProvider.create(AwsBasicCredentials.create(keyId, appKey)))
            .serviceConfiguration(S3Configuration.builder().pathStyleAccessEnabled(pathStyle).build())
            .build();
    }

    public String withPrefix(String storageKey) { return prefix + "/" + storageKey; }
    /** The key as upload() takes it: a full key without the "<prefix>/" in front. */
    public String withoutPrefix(String fullKey) { return fullKey != null && fullKey.startsWith(prefix + "/") ? fullKey.substring(prefix.length() + 1) : fullKey; }

    /** A file the client already put in the bucket (staged, see upload/) is copied there inside B2 instead: the same
     *  object with the same content type, without the bytes going out of the API again. */
    public String upload(MultipartFile file, String storageKey) throws IOException {
        if (s3Client == null) throw new IllegalStateException("Storage not configured");
        String fullKey = prefix + "/" + storageKey;
        if (file instanceof StagedMultipartFile staged) {
            copyStaged(staged, bucket, fullKey, file.getContentType());
            return fullKey;
        }
        s3Client.putObject(
            PutObjectRequest.builder().bucket(bucket).key(fullKey)
                .contentType(file.getContentType()).contentLength(file.getSize()).build(),
            RequestBody.fromInputStream(file.getInputStream(), file.getSize())
        );
        return fullKey;
    }

    public String upload(byte[] data, String storageKey, String contentType) {
        if (s3Client == null) throw new IllegalStateException("Storage not configured");
        String fullKey = prefix + "/" + storageKey;
        s3Client.putObject(
            PutObjectRequest.builder().bucket(bucket).key(fullKey)
                .contentType(contentType).contentLength((long) data.length).build(),
            RequestBody.fromBytes(data)
        );
        return fullKey;
    }

    public boolean isConfigured() { return s3Client != null; }

    /** Streams a known-length body straight to the bucket; returns the full object key. */
    public String upload(java.io.InputStream data, long size, String storageKey, String contentType) {
        if (s3Client == null) throw new IllegalStateException("Storage not configured");
        String fullKey = prefix + "/" + storageKey;
        s3Client.putObject(
            PutObjectRequest.builder().bucket(bucket).key(fullKey)
                .contentType(contentType).contentLength(size).build(),
            RequestBody.fromInputStream(data, size)
        );
        return fullKey;
    }

    // ── Direct uploads: the client puts a file under incoming/ and the API takes it from there (upload/) ──

    /** A URL the client can PUT one file to, for this long: the main bucket, key used as given (incoming/…). */
    public String presignPut(String key, Duration ttl) {
        if (presigner == null) throw new IllegalStateException("Storage not configured");
        PutObjectRequest put = PutObjectRequest.builder().bucket(bucket).key(key).build();
        return presigner.presignPutObject(b -> b.signatureDuration(ttl).putObjectRequest(put)).url().toString();
    }

    /** Fetches a staged object to a local file (B2 to the API costs nothing: Railway charges for what goes out). */
    public void downloadTo(String key, Path target) throws IOException {
        try (InputStream in = downloadStream(key)) {
            Files.copy(in, target, StandardCopyOption.REPLACE_EXISTING);
        }
    }

    /** The staged file, copied inside B2 to the main bucket under storageKey (as upload(InputStream…) stores); returns the full key. */
    public String uploadStaged(StagedMultipartFile file, String storageKey, String contentType) {
        if (s3Client == null) throw new IllegalStateException("Storage not configured");
        String fullKey = prefix + "/" + storageKey;
        copyStaged(file, bucket, fullKey, contentType);
        return fullKey;
    }

    /** The staged file, copied inside B2 to the games bucket under the key given (as uploadGameFile stores). */
    public void uploadStagedGameFile(StagedMultipartFile file, String key, String contentType) {
        if (s3Client == null) throw new IllegalStateException("Storage not configured");
        copyStaged(file, gamesBucket, key, contentType);
    }

    /** The staged file, copied inside B2 to the music folder under the (full) key given (as uploadMusicFile stores). */
    public void uploadStagedMusicFile(StagedMultipartFile file, String key, String contentType) {
        if (s3Client == null) throw new IllegalStateException("Storage not configured");
        copyStaged(file, musicBucket, key, contentType);
    }

    /** Copies a staged object into place with the content type a streamed upload would store, then lets it go. */
    private void copyStaged(StagedMultipartFile file, String toBucket, String toKey, String contentType) {
        s3Client.copyObject(CopyObjectRequest.builder()
            .sourceBucket(bucket).sourceKey(file.getStagingKey())
            .destinationBucket(toBucket).destinationKey(toKey)
            .metadataDirective(MetadataDirective.REPLACE)
            .contentType(storedContentType(contentType))
            .build());
        try {
            s3Client.deleteObject(DeleteObjectRequest.builder().bucket(bucket).key(file.getStagingKey()).build());
        } catch (RuntimeException ex) {
            log.warn("could not delete {}: {}", file.getStagingKey(), ex.getMessage());   // the bucket's rule for incoming/ will
        }
    }

    /**
     * The Content-Type a streamed PutObject stores: the one given, or, with none, the SDK's default for a streamed
     * body (RequestBody.fromInputStream), application/octet-stream. B2 itself would say binary/octet-stream, which
     * is what the client's staging PUT leaves, so a copy cannot keep the source's.
     */
    public static String storedContentType(String contentType) {
        return contentType != null ? contentType : "application/octet-stream";
    }

    public java.io.InputStream downloadStream(String storageKey) {
        if (s3Client == null) throw new IllegalStateException("Storage not configured");
        return s3Client.getObject(GetObjectRequest.builder().bucket(bucket).key(storageKey).build());
    }

    // ── the private games bucket (keys are used as given, no prefix) ─────────

    /** Streams a known-length body into the games bucket under the key given. */
    public void uploadGameFile(java.io.InputStream data, long size, String key, String contentType) {
        if (s3Client == null) throw new IllegalStateException("Storage not configured");
        s3Client.putObject(
            PutObjectRequest.builder().bucket(gamesBucket).key(key)
                .contentType(contentType == null ? "application/octet-stream" : contentType).contentLength(size).build(),
            RequestBody.fromInputStream(data, size)
        );
    }

    public java.io.InputStream downloadGameFile(String key) {
        if (s3Client == null) throw new IllegalStateException("Storage not configured");
        return s3Client.getObject(GetObjectRequest.builder().bucket(gamesBucket).key(key).build());
    }

    /** Size and tag of an object of the games bucket, or null when there is none under that key. */
    public record ObjectInfo(long size, String etag) {}

    public ObjectInfo gameFileInfo(String key) {
        if (s3Client == null) throw new IllegalStateException("Storage not configured");
        try {
            HeadObjectResponse h = s3Client.headObject(HeadObjectRequest.builder().bucket(gamesBucket).key(key).build());
            return new ObjectInfo(h.contentLength(), h.eTag() == null ? null : h.eTag().replace("\"", ""));
        } catch (NoSuchKeyException e) {
            return null;
        } catch (S3Exception e) {
            if (e.statusCode() == 404) return null;
            throw e;
        }
    }

    public void deleteGameFile(String key) {
        if (s3Client == null || key == null) return;
        s3Client.deleteObject(DeleteObjectRequest.builder().bucket(gamesBucket).key(key).build());
    }

    // ── his music (keys are full keys, "music/…"; see musicKey) ─────────────

    /** The full key of a file of the music folder: "audio/x/y.mp3" → "music/audio/x/y.mp3". */
    public String musicKey(String relative) { return musicRoot + "/" + relative; }

    /** Streams a known-length body into the music folder under the (full) key given. */
    public void uploadMusicFile(java.io.InputStream data, long size, String key, String contentType) {
        if (s3Client == null) throw new IllegalStateException("Storage not configured");
        s3Client.putObject(
            PutObjectRequest.builder().bucket(musicBucket).key(key)
                .contentType(contentType == null ? "application/octet-stream" : contentType).contentLength(size).build(),
            RequestBody.fromInputStream(data, size)
        );
    }

    public java.io.InputStream downloadMusicFile(String key) {
        if (s3Client == null) throw new IllegalStateException("Storage not configured");
        return s3Client.getObject(GetObjectRequest.builder().bucket(musicBucket).key(key).build());
    }

    public java.io.InputStream downloadMusicRange(String key, long start, long end) { return range(musicBucket, key, start, end); }

    public void deleteMusicFile(String key) {
        if (s3Client == null || key == null) return;
        s3Client.deleteObject(DeleteObjectRequest.builder().bucket(musicBucket).key(key).build());
    }

    /**
     * Bytes start..end (inclusive) of an object, for HTTP Range requests (video/audio seeking).
     * A server that ignores Range sends the whole object; then the unwanted bytes are skipped here.
     */
    public java.io.InputStream downloadRange(String storageKey, long start, long end) { return range(bucket, storageKey, start, end); }

    private java.io.InputStream range(String inBucket, String storageKey, long start, long end) {
        if (s3Client == null) throw new IllegalStateException("Storage not configured");
        software.amazon.awssdk.core.ResponseInputStream<GetObjectResponse> body = s3Client.getObject(
            GetObjectRequest.builder().bucket(inBucket).key(storageKey).range("bytes=" + start + "-" + end).build());
        if (body.response().contentRange() != null) return body;
        try { body.skipNBytes(start); }
        catch (IOException e) { body.abort(); throw new java.io.UncheckedIOException(e); }
        return new java.io.FilterInputStream(body) {
            private long left = end - start + 1;
            @Override public int read() throws IOException {
                if (left <= 0) return -1;
                int b = super.read(); if (b >= 0) left--; return b;
            }
            @Override public int read(byte[] buf, int off, int len) throws IOException {
                if (left <= 0) return -1;
                int n = super.read(buf, off, (int) Math.min(len, left)); if (n > 0) left -= n; return n;
            }
            @Override public void close() throws IOException { if (left > 0) body.abort(); super.close(); }
        };
    }

    /** Copies an object inside the bucket (no bytes go through this server); returns the new full key.
     *  fromFullKey is a stored key (with the prefix), toStorageKey one as upload() takes it (without). */
    public String copy(String fromFullKey, String toStorageKey) {
        if (s3Client == null) throw new IllegalStateException("Storage not configured");
        String fullKey = prefix + "/" + toStorageKey;
        s3Client.copyObject(CopyObjectRequest.builder()
            .sourceBucket(bucket).sourceKey(fromFullKey)
            .destinationBucket(bucket).destinationKey(fullKey).build());
        return fullKey;
    }

    public void delete(String storageKey) {
        if (s3Client == null) return;
        s3Client.deleteObject(DeleteObjectRequest.builder().bucket(bucket).key(storageKey).build());
    }

    public String buildCdnUrl(String storageKey) {
        if (storageKey == null) return null;
        String base = cdnBaseUrl.endsWith("/") ? cdnBaseUrl : cdnBaseUrl + "/";
        // URL-encode each path segment to handle any remaining special chars
        String[] segments = storageKey.split("/");
        String encodedPath = java.util.Arrays.stream(segments)
            .map(s -> java.net.URLEncoder.encode(s, java.nio.charset.StandardCharsets.UTF_8).replace("+", "%20"))
            .collect(java.util.stream.Collectors.joining("/"));
        return base + encodedPath;
    }

    public String buildCdnUrl(String storageKey, MediaFile.StorageProvider provider) {
        if (storageKey == null) return null;
        if (provider == null || provider == MediaFile.StorageProvider.B2) return buildCdnUrl(storageKey);
        return storageKey;
    }

    public String buildThumbnailUrl(String storageKey, int width) {
        return buildCdnUrl(storageKey) + "?width=" + width;
    }
}
