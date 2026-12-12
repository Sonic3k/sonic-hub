package com.sonic.angels.config;

import com.sonic.angels.model.entity.AppSetting;
import com.sonic.angels.repository.AppSettingRepository;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.boot.ApplicationArguments;
import org.springframework.boot.ApplicationRunner;
import org.springframework.core.io.Resource;
import org.springframework.core.io.support.PathMatchingResourcePatternResolver;
import org.springframework.jdbc.core.JdbcTemplate;
import org.springframework.stereotype.Component;

import java.io.InputStream;
import java.nio.charset.StandardCharsets;
import java.security.MessageDigest;
import java.util.ArrayList;
import java.util.HexFormat;
import java.util.List;
import java.util.UUID;

/**
 * Descriptions and keywords written for photos that had none: {@code resources/media-keywords/*.tsv}, one row per
 * file, {@code id <TAB> caption <TAB> keywords} (first line is the header). On start, each file not yet applied in
 * this form is applied: a photo gets the caption only if it has none, the keywords only if it has none, so nothing
 * written by hand is replaced. The file's hash is kept in app_settings, so an unchanged file is not read again;
 * applying it twice changes nothing anyway. A row whose id is not in the database is skipped.
 */
@Component
public class MediaKeywordImport implements ApplicationRunner {

    private static final Logger log = LoggerFactory.getLogger(MediaKeywordImport.class);
    private final JdbcTemplate jdbc;
    private final AppSettingRepository settings;

    public MediaKeywordImport(JdbcTemplate jdbc, AppSettingRepository settings) { this.jdbc = jdbc; this.settings = settings; }

    @Override
    public void run(ApplicationArguments args) {
        Resource[] files;
        try { files = new PathMatchingResourcePatternResolver().getResources("classpath*:media-keywords/*.tsv"); }
        catch (Exception e) { log.warn("media keywords: cannot list files: {}", e.getMessage()); return; }
        for (Resource f : files) {
            try { apply(f); }
            catch (Exception e) { log.warn("media keywords: {} skipped: {}", f.getFilename(), e.getMessage()); }
        }
    }

    private void apply(Resource f) throws Exception {
        byte[] bytes;
        try (InputStream in = f.getInputStream()) { bytes = in.readAllBytes(); }
        String hash = HexFormat.of().formatHex(MessageDigest.getInstance("SHA-256").digest(bytes));
        String key = "media-keywords:" + f.getFilename();
        if (settings.findById(key).map(s -> hash.equals(s.getValue())).orElse(false)) return;

        List<Object[]> captions = new ArrayList<>(), keywords = new ArrayList<>();
        String[] lines = new String(bytes, StandardCharsets.UTF_8).replace("﻿", "").split("\r?\n");
        for (int i = 1; i < lines.length; i++) {
            String[] c = lines[i].split("\t", -1);
            if (c.length < 3) continue;
            UUID id;
            try { id = UUID.fromString(c[0].trim()); } catch (IllegalArgumentException e) { continue; }
            if (!c[1].isBlank()) captions.add(new Object[]{c[1].trim(), id});
            if (!c[2].isBlank()) keywords.add(new Object[]{c[2].trim(), id});
        }
        int nc = sum(jdbc.batchUpdate("UPDATE media_files SET caption = ? WHERE id = ? AND (caption IS NULL OR caption = '')", captions));
        int nk = sum(jdbc.batchUpdate("UPDATE media_files SET keywords = ? WHERE id = ? AND (keywords IS NULL OR keywords = '')", keywords));
        settings.save(new AppSetting(key, hash));
        log.info("media keywords {}: {} rows, {} captions and {} keyword sets written", f.getFilename(), lines.length - 1, nc, nk);
    }

    private static int sum(int[] a) { int n = 0; for (int x : a) n += Math.max(x, 0); return n; }
}
