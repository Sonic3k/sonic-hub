package com.sonic.angels.upload;

import org.springframework.web.multipart.MultipartFile;

import java.io.File;
import java.io.IOException;
import java.io.InputStream;
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.StandardCopyOption;

/**
 * A file the client put straight into the bucket (under {@code incoming/}) and then named in the request in place of
 * the file itself. By the time a controller sees it, it is on local disk like any uploaded part, with the name and
 * content type the part would have carried, so everything that reads an upload (metadata, sizes, checks) reads it
 * the same way. Storage looks for this type to copy it inside B2 instead of sending it out of the API again.
 */
public final class StagedMultipartFile implements MultipartFile {

    private final String name;
    private final String originalFilename;
    private final String contentType;
    private final Path path;
    private final long size;
    private final String stagingKey;

    public StagedMultipartFile(String name, String originalFilename, String contentType, Path path, String stagingKey) throws IOException {
        this.name = name;
        this.originalFilename = originalFilename;
        this.contentType = contentType;
        this.path = path;
        this.size = Files.size(path);
        this.stagingKey = stagingKey;
    }

    /** Where the client put it: the source of the copy or fetch that stores it for good. */
    public String getStagingKey() { return stagingKey; }

    public Path getPath() { return path; }

    @Override public String getName() { return name; }
    @Override public String getOriginalFilename() { return originalFilename; }
    @Override public String getContentType() { return contentType; }
    @Override public boolean isEmpty() { return size == 0; }
    @Override public long getSize() { return size; }
    @Override public byte[] getBytes() throws IOException { return Files.readAllBytes(path); }
    @Override public InputStream getInputStream() throws IOException { return Files.newInputStream(path); }

    @Override
    public void transferTo(File dest) throws IOException {
        Files.copy(path, dest.toPath(), StandardCopyOption.REPLACE_EXISTING);
    }
}
