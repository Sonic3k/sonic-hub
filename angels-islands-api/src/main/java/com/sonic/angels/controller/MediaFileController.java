package com.sonic.angels.controller;

import com.sonic.angels.model.dto.MediaFileDto;
import com.sonic.angels.service.MediaFileService;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;
import org.springframework.web.multipart.MultipartFile;
import java.io.IOException;
import java.util.List;
import java.util.Map;
import java.util.UUID;

@RestController
@RequestMapping("/api/media-files")
public class MediaFileController {

    private final MediaFileService mediaFileService;
    private final com.sonic.angels.service.GeocodingService geocodingService;
    private final com.sonic.angels.service.CollectionService collectionService;
    private final com.sonic.angels.service.MediaMergeService mergeService;
    private final com.sonic.angels.repository.MediaFileRepository mediaFileRepository;
    private final com.sonic.angels.service.MediaPlaceService placeService;

    public MediaFileController(MediaFileService mediaFileService,
                               com.sonic.angels.service.GeocodingService geocodingService,
                               com.sonic.angels.service.CollectionService collectionService,
                               com.sonic.angels.service.MediaMergeService mergeService,
                               com.sonic.angels.repository.MediaFileRepository mediaFileRepository,
                               com.sonic.angels.service.MediaPlaceService placeService) {
        this.mediaFileService = mediaFileService;
        this.geocodingService = geocodingService;
        this.collectionService = collectionService;
        this.mergeService = mergeService;
        this.mediaFileRepository = mediaFileRepository;
        this.placeService = placeService;
    }

    public record MergePair(UUID from, UUID into) {}
    public record MergeRequest(List<MergePair> pairs, Boolean sameContentOnly) {}

    /** Fold duplicate files into the copy to keep (see MediaMergeService): every pair on its own,
     *  by default only when both hold the same content hash. */
    @PostMapping("/merge")
    public Map<String, Object> merge(@RequestBody MergeRequest req) {
        boolean same = req.sameContentOnly() == null || req.sameContentOnly();
        List<com.sonic.angels.service.MediaMergeService.Outcome> out = new java.util.ArrayList<>();
        for (MergePair p : req.pairs() == null ? List.<MergePair>of() : req.pairs()) {
            try { out.add(mergeService.merge(p.from(), p.into(), same)); }
            catch (Exception e) { out.add(new com.sonic.angels.service.MediaMergeService.Outcome(p.from(), p.into(), false, String.valueOf(e.getMessage()))); }
        }
        return Map.of("merged", out.stream().filter(com.sonic.angels.service.MediaMergeService.Outcome::merged).count(), "results", out);
    }

    /** Files already stored with these SHA-256 hashes: hash -> ids (oldest first), so an uploader can link instead of uploading again. */
    @PostMapping("/by-hash")
    public Map<String, List<UUID>> byHash(@RequestBody List<String> hashes) {
        Map<String, List<UUID>> out = new java.util.LinkedHashMap<>();
        if (hashes == null || hashes.isEmpty()) return out;
        for (int i = 0; i < hashes.size(); i += 500) {
            var chunk = hashes.subList(i, Math.min(hashes.size(), i + 500)).stream().map(h -> h.trim().toLowerCase()).toList();
            mediaFileRepository.findByContentHashIn(chunk).stream()
                .sorted(java.util.Comparator.comparing(m -> m.getUploadedAt() == null ? java.time.LocalDateTime.MIN : m.getUploadedAt()))
                .forEach(m -> out.computeIfAbsent(m.getContentHash(), k -> new java.util.ArrayList<>()).add(m.getId()));
        }
        return out;
    }

    @PostMapping("/rescan-batch")
    public Map<String, Object> rescanBatch(@RequestParam(defaultValue = "20") int batchSize,
        @RequestParam(defaultValue = "0") int page,
                                           @RequestParam(defaultValue = "false") boolean force) {
        return mediaFileService.rescanMetadataBatch(batchSize, force, page);
    }

    @PostMapping("/geocode-batch")
    public Map<String, Object> geocodeBatch(@RequestParam(defaultValue = "20") int batchSize,
        @RequestParam(defaultValue = "0") int page,
                                            @RequestParam(defaultValue = "false") boolean force) {
        return geocodingService.geocodeBatch(batchSize, force, page);
    }

    @GetMapping
    public List<MediaFileDto.Response> findAll(
        @RequestParam(defaultValue = "false") boolean inclDetails,
        @RequestParam(defaultValue = "false") boolean inclPersons,
        @RequestParam(defaultValue = "false") boolean inclTags) {
        return mediaFileService.findAllDto(new MediaFileDto.Includes(inclDetails, inclPersons, inclTags));
    }

    /** Month buckets for the timeline scrubber; months cut in {@code tz} (default Vietnam). */
    @GetMapping("/timeline-index")
    public List<MediaFileDto.TimelineBucket> timelineIndex(@RequestParam(required = false) String tz) {
        return mediaFileService.timelineIndex(tz);
    }

    @GetMapping("/library")
    public org.springframework.data.domain.Page<MediaFileDto.Response> library(
        @RequestParam(defaultValue = "0") int page,
        @RequestParam(defaultValue = "100") int size,
        @RequestParam(required = false) Boolean favorite,
        @RequestParam(defaultValue = "false") boolean inclDetails,
        @RequestParam(defaultValue = "false") boolean inclPersons,
        @RequestParam(defaultValue = "false") boolean inclTags) {
        return mediaFileService.library(page, size, favorite, new MediaFileDto.Includes(inclDetails, inclPersons, inclTags));
    }

    /** Super search — one endpoint for every list need on the web:
     *  filters (type/orientation/category/favorite/featured/hasGps/box/person/collection/tags incl+excl/free-text q),
     *  sort or random, paging, and incl* flags for relationship payload. */
    @GetMapping("/search")
    public org.springframework.data.domain.Page<MediaFileDto.Response> search(
        @RequestParam(required = false) String type,
        @RequestParam(required = false) String orientation,
        @RequestParam(required = false) String category,
        @RequestParam(required = false) Boolean favorite,
        @RequestParam(required = false) Boolean featured,
        @RequestParam(required = false) Boolean hasGps,
        /** taken inside this piece of the map: south,west,north,east in degrees */
        @RequestParam(required = false) String box,
        @RequestParam(required = false) UUID personId,
        @RequestParam(required = false) UUID takenById,
        @RequestParam(required = false) String source,
        @RequestParam(required = false) String ext,
        @RequestParam(required = false) @org.springframework.format.annotation.DateTimeFormat(iso = org.springframework.format.annotation.DateTimeFormat.ISO.DATE) java.time.LocalDate from,
        @RequestParam(required = false) @org.springframework.format.annotation.DateTimeFormat(iso = org.springframework.format.annotation.DateTimeFormat.ISO.DATE) java.time.LocalDate to,
        @RequestParam(required = false) UUID collectionId,
        /** with from/to: also files whose known span only overlaps the window (a "1998" file in a June 1998 filter) */
        @RequestParam(defaultValue = "false") boolean vague,
        @RequestParam(required = false) List<UUID> tagIds,
        @RequestParam(required = false) List<String> tagNames,
        @RequestParam(required = false) List<UUID> excludeTagIds,
        @RequestParam(required = false) List<String> excludeTagNames,
        @RequestParam(required = false) String q,
        @RequestParam(defaultValue = "false") boolean random,
        @RequestParam(defaultValue = "0") int page,
        @RequestParam(defaultValue = "60") int size,
        @RequestParam(defaultValue = "effectiveDate") String sortBy,
        @RequestParam(defaultValue = "desc") String sortDir,
        @RequestParam(defaultValue = "false") boolean inclDetails,
        @RequestParam(defaultValue = "false") boolean inclPersons,
        @RequestParam(defaultValue = "false") boolean inclTags) {
        return mediaFileService.search(type, orientation, category, favorite, featured, hasGps, parseBox(box),
            personId, takenById, source, ext, from, to, vague, collectionId, tagIds, tagNames, excludeTagIds, excludeTagNames,
            q, random, page, size, sortBy, sortDir,
            new MediaFileDto.Includes(inclDetails, inclPersons, inclTags));
    }

    private static double[] parseBox(String box) {
        if (box == null || box.isBlank()) return null;
        String[] p = box.split(",");
        try { if (p.length == 4) return new double[] { Double.parseDouble(p[0]), Double.parseDouble(p[1]), Double.parseDouble(p[2]), Double.parseDouble(p[3]) }; }
        catch (NumberFormatException ignored) {}
        throw new IllegalArgumentException("box must be south,west,north,east");
    }

    /** The map: its points and how many files each holds, in one statement. The files of a point: /search?box=… */
    @GetMapping("/map-points")
    public List<com.sonic.angels.service.MediaPlaceService.Point> mapPoints() { return placeService.points(); }

    /** Put files at places worked out from the pictures (locationSource ESTIMATE). A camera's own position is never replaced:
     *  such files come back under {@code kept}. Sending a file again replaces its earlier estimate. */
    @PostMapping("/batch/location")
    public com.sonic.angels.service.MediaPlaceService.Result estimateLocation(@RequestBody List<com.sonic.angels.service.MediaPlaceService.Place> places) {
        return placeService.estimate(places);
    }

    /** Take estimates back; a camera's own position stays. */
    @DeleteMapping("/batch/location")
    public Map<String, Integer> clearLocation(@RequestBody List<UUID> ids) { return Map.of("cleared", placeService.clear(ids)); }

    @GetMapping("/{id}")
    public MediaFileDto.Response findById(@PathVariable UUID id) { return mediaFileService.findDtoById(id); }

    /** What an estimated position rests on. It often quotes messages, so no list and no file carries it: the admin's viewer
     *  asks for it when it shows such a position; sonic-hub-web never does. */
    @GetMapping("/{id}/location-note")
    public Map<String, String> locationNote(@PathVariable UUID id) { return Map.of("note", placeService.note(id)); }

    /** The files with these ids, in the order asked (an id that is not there is left out): one request for a set of
     *  photos instead of one request each. At most 200 ids a call; the incl* parameters as on the lists. */
    @GetMapping("/by-ids")
    public List<MediaFileDto.Response> byIds(@RequestParam List<UUID> ids,
        @RequestParam(defaultValue = "false") boolean inclDetails,
        @RequestParam(defaultValue = "false") boolean inclPersons,
        @RequestParam(defaultValue = "false") boolean inclTags) {
        return mediaFileService.byIds(ids, new MediaFileDto.Includes(inclDetails, inclPersons, inclTags));
    }

    @GetMapping("/person/{personId}")
    public List<MediaFileDto.Response> findByPerson(@PathVariable UUID personId,
        @RequestParam(defaultValue = "false") boolean inclDetails,
        @RequestParam(defaultValue = "false") boolean inclPersons,
        @RequestParam(defaultValue = "false") boolean inclTags) {
        return mediaFileService.findDtoByPersonId(personId, new MediaFileDto.Includes(inclDetails, inclPersons, inclTags));
    }

    /** Pre-flight for folder resume: which of these files already exist here (name + size). */
    @PostMapping("/check-existing")
    public Map<String, Object> checkExisting(@RequestBody MediaFileDto.CheckExistingRequest req) {
        return Map.of("existing", mediaFileService.checkExisting(req.getCollectionId(), req.getFiles()));
    }

    @PostMapping("/upload")
    public Map<String, Object> upload(@RequestParam("file") MultipartFile file,
        @RequestParam(value = "personId", required = false) UUID personId,
        @RequestParam(value = "collectionId", required = false) UUID collectionId,
        @RequestParam(value = "subFolder", required = false) String subFolder,
        @RequestParam(value = "lastModified", required = false) Long lastModified,
        @RequestParam(value = "allowDuplicate", defaultValue = "false") boolean allowDuplicate,
        @RequestParam(value = "takenByPersonId", required = false) UUID takenByPersonId) throws IOException {
        return mediaFileService.uploadAsMap(file, personId, collectionId, subFolder, lastModified, allowDuplicate, takenByPersonId);
    }

    @PatchMapping("/{id}")
    public MediaFileDto.Response update(@PathVariable UUID id, @RequestBody MediaFileDto.UpdateRequest req) {
        return mediaFileService.updateMedia(id, req);
    }

    /** The kinds of file this API stores (FLASH = .swf cards played on the web, AUDIO = recordings, DOCUMENT = PDFs), so a client can check before uploading. */
    @GetMapping("/types")
    public List<String> types() { return mediaFileService.fileTypes(); }

    /** Poster of a card: the still shown in grids and as its thumbnail (multipart "file", an image). */
    @PostMapping("/{id}/poster")
    public MediaFileDto.Response poster(@PathVariable UUID id, @RequestParam("file") MultipartFile file) throws IOException {
        return mediaFileService.setPoster(id, file);
    }

    /** Music that plays with a card (multipart "file", audio). */
    @PostMapping("/{id}/soundtrack")
    public MediaFileDto.Response soundtrack(@PathVariable UUID id, @RequestParam("file") MultipartFile file) throws IOException {
        return mediaFileService.setSoundtrack(id, file);
    }

    /** A Flash card's .swf for the emulator on the web, which fetches it (cross-origin, so through the API with CORS). */
    @GetMapping("/{id}/flash")
    public ResponseEntity<org.springframework.core.io.InputStreamResource> flash(@PathVariable UUID id) {
        var mf = mediaFileService.flashCard(id);
        if (mf == null) return ResponseEntity.notFound().build();
        var r = ResponseEntity.ok()
            .contentType(org.springframework.http.MediaType.parseMediaType("application/x-shockwave-flash"))
            .cacheControl(org.springframework.http.CacheControl.maxAge(java.time.Duration.ofDays(30)).cachePublic());
        if (mf.getFileSize() != null) r = r.contentLength(mf.getFileSize());
        return r.body(new org.springframework.core.io.InputStreamResource(mediaFileService.download(mf)));
    }

    @ExceptionHandler(IllegalArgumentException.class)
    public ResponseEntity<Map<String, String>> bad(IllegalArgumentException e) {
        return ResponseEntity.badRequest().body(Map.of("error", String.valueOf(e.getMessage())));
    }

    @PostMapping("/batch/favorite")
    public Map<String, Integer> favoriteBatch(@RequestBody MediaFileDto.FavoriteBatchRequest req) {
        int updated = mediaFileService.favoriteBatch(req.getIds(), req.isValue());
        return Map.of("updated", updated);
    }

    @PostMapping("/batch/move")
    public Map<String, Integer> moveBatch(@RequestBody MediaFileDto.MoveBatchRequest req) {
        return collectionService.moveMediaBatch(req.getFromCollectionId(), req.getToCollectionId(), req.getIds());
    }

    @PostMapping("/batch/taken-by")
    public Map<String, Integer> takenByBatch(@RequestBody MediaFileDto.PersonBatchRequest req) {
        return Map.of("updated", mediaFileService.takenByBatch(req.getIds(), req.getPersonId()));
    }

    @PostMapping("/batch/persons")
    public Map<String, Integer> addPersonBatch(@RequestBody MediaFileDto.PersonBatchRequest req) {
        return Map.of("updated", mediaFileService.personBatch(req.getIds(), req.getPersonId(), true));
    }

    @DeleteMapping("/batch/persons")
    public Map<String, Integer> removePersonBatch(@RequestBody MediaFileDto.PersonBatchRequest req) {
        return Map.of("updated", mediaFileService.personBatch(req.getIds(), req.getPersonId(), false));
    }

    @PostMapping("/batch/tags")
    public Map<String, Integer> addTagBatch(@RequestBody MediaFileDto.TagBatchRequest req) {
        return Map.of("updated", mediaFileService.tagBatch(req.getIds(), req.getTagId(), true));
    }

    @DeleteMapping("/batch/tags")
    public Map<String, Integer> removeTagBatch(@RequestBody MediaFileDto.TagBatchRequest req) {
        return Map.of("updated", mediaFileService.tagBatch(req.getIds(), req.getTagId(), false));
    }

    @PostMapping("/{id}/tags/{tagId}")
    public MediaFileDto.Response addTag(@PathVariable UUID id, @PathVariable UUID tagId) {
        return mediaFileService.addTag(id, tagId);
    }

    @DeleteMapping("/{id}/tags/{tagId}")
    public MediaFileDto.Response removeTag(@PathVariable UUID id, @PathVariable UUID tagId) {
        return mediaFileService.removeTag(id, tagId);
    }

    @PostMapping("/{id}/persons/{personId}")
    public MediaFileDto.Response addPerson(@PathVariable UUID id, @PathVariable UUID personId) {
        return mediaFileService.addPerson(id, personId);
    }

    @DeleteMapping("/{id}/persons/{personId}")
    public MediaFileDto.Response removePerson(@PathVariable UUID id, @PathVariable UUID personId) {
        return mediaFileService.removePerson(id, personId);
    }

    @DeleteMapping("/{id}")
    public ResponseEntity<Void> delete(@PathVariable UUID id) { mediaFileService.delete(id); return ResponseEntity.noContent().build(); }

    @PostMapping("/delete-batch")
    public ResponseEntity<Map<String, Integer>> deleteBatch(@RequestBody List<UUID> ids) {
        int deleted = mediaFileService.deleteBatch(ids);
        return ResponseEntity.ok(Map.of("deleted", deleted, "total", ids.size()));
    }
}
