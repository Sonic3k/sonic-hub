package com.sonic.angels.repository;

import com.sonic.angels.model.entity.MediaFile;
import org.springframework.data.domain.Page;
import org.springframework.data.domain.Pageable;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.data.jpa.repository.Modifying;
import org.springframework.data.jpa.repository.Query;
import org.springframework.data.repository.query.Param;
import org.springframework.stereotype.Repository;
import java.util.List;
import java.util.UUID;

@Repository
public interface MediaFileRepository extends JpaRepository<MediaFile, UUID> {

    /** what the pictures of many files are made of — [id, posterStorageKey, fileType, storageKey, storageProvider] —
     *  without loading the files (each loaded file also reads its three 1:1 detail rows) */
    @org.springframework.data.jpa.repository.Query("select m.id, m.posterStorageKey, m.fileType, m.storageKey, m.storageProvider from MediaFile m where m.id in :ids")
    java.util.List<Object[]> pictureKeysOf(java.util.Collection<java.util.UUID> ids);

    boolean existsByStorageKey(String storageKey);

    @Query("SELECT m FROM MediaFile m JOIN m.persons p WHERE p.id = :personId ORDER BY m.effectiveDate DESC")
    List<MediaFile> findByPersonId(UUID personId);

    /** For the geocoder. An estimated position came with its place's name: that one stays. */
    @Query("SELECT m FROM MediaFile m WHERE m.latitude IS NOT NULL AND m.longitude IS NOT NULL AND m.locationSource IS NULL")
    Page<MediaFile> findWithLatLng(Pageable pageable);

    @Query("SELECT m FROM MediaFile m WHERE m.latitude IS NOT NULL AND m.longitude IS NOT NULL AND m.locationDetails IS EMPTY")
    Page<MediaFile> findWithLatLngNoLocation(Pageable pageable);

    @Query("SELECT COUNT(m) FROM MediaFile m WHERE m.latitude IS NOT NULL AND m.longitude IS NOT NULL AND m.locationDetails IS EMPTY")
    long countWithLatLngNoLocation();

    Page<MediaFile> findByStorageKeyIsNotNull(Pageable pageable);

    /** The library list (optionally favourites only); Social Media pictures and assets stay in their own folders, as in search. */
    @Query("SELECT m FROM MediaFile m WHERE (:favoriteOnly = false OR m.isFavorite = true)" +
           " AND (m.mediaCategory IS NULL OR m.mediaCategory NOT IN (com.sonic.angels.model.entity.MediaFile.MediaCategory.SOCIAL, com.sonic.angels.model.entity.MediaFile.MediaCategory.ASSET))")
    Page<MediaFile> library(@Param("favoriteOnly") boolean favoriteOnly, Pageable pageable);

    java.util.Optional<MediaFile> findFirstByContentHash(String contentHash);

    List<MediaFile> findByContentHashIn(java.util.Collection<String> hashes);

    /** Duplicate scope = destination collection, not the whole library. */
    @Query("SELECT m FROM Collection c JOIN c.mediaFiles m WHERE c.id = :collectionId AND m.contentHash = :hash")
    List<MediaFile> findInCollectionByHash(@Param("collectionId") UUID collectionId, @Param("hash") String hash);

    /** Everything filed directly in this collection. */
    @Query("SELECT m FROM Collection c JOIN c.mediaFiles m WHERE c.id = :collectionId")
    List<MediaFile> findInCollection(@Param("collectionId") UUID collectionId);

    /** Pre-flight resume check: which of these names already live in this collection. */
    @Query("SELECT m FROM Collection c JOIN c.mediaFiles m WHERE c.id = :collectionId AND m.fileName IN :names")
    List<MediaFile> findInCollectionByNames(@Param("collectionId") UUID collectionId, @Param("names") java.util.Collection<String> names);

    @Query("SELECT m FROM MediaFile m LEFT JOIN FETCH m.imageDetails WHERE m.mediaSource IS NULL")
    List<MediaFile> findSourcelessWithDetail();

    @Modifying
    @Query(value = "UPDATE media_files SET file_extension = LOWER((regexp_match(file_name, '\\.([A-Za-z0-9]{1,15})$'))[1]) " +
        "WHERE file_extension IS NULL AND file_name ~ '\\.[A-Za-z0-9]{1,15}$'", nativeQuery = true)
    int backfillFileExtension();

    @Query(value = "SELECT file_extension, COUNT(*) FROM media_files WHERE file_extension IS NOT NULL " +
        "GROUP BY file_extension ORDER BY COUNT(*) DESC", nativeQuery = true)
    List<Object[]> countByExtension();

    /** One-shot migration: retire the legacy ORIGINAL default (null now means unknown). */
    @org.springframework.data.jpa.repository.Modifying
    @Query(value = "UPDATE media_files SET media_source = NULL WHERE media_source = 'ORIGINAL'", nativeQuery = true)
    int clearOriginalSource();

    @Query("SELECT m FROM MediaFile m WHERE m.storageKey IS NOT NULL AND (SELECT COUNT(t) FROM m.tags t WHERE t.name = 'CLASSIFIED') = 0")
    Page<MediaFile> findUnscanned(Pageable pageable);

    @Modifying
    @Query(value = "DELETE FROM collection_media WHERE media_file_id = :mediaId", nativeQuery = true)
    void removeFromAllCollections(UUID mediaId);

    /** the memories it was a photo of keep their text, only the link goes */
    @Modifying
    @Query(value = "DELETE FROM episode_media WHERE media_file_id = :mediaId", nativeQuery = true)
    void removeFromAllEpisodes(UUID mediaId);

    // ── Super search: one shared WHERE, sorted + random variants ─────────────
    // Optional scalars use (:x IS NULL OR ...) null-guards; list/uuid filters use
    // boolean guards + EXISTS / NOT EXISTS subqueries (safe with empty lists,
    // no joins on the root query -> no DISTINCT needed, Pageable sort just works).
    String SEARCH_WHERE =
        " WHERE (:type IS NULL OR m.fileType = :type)" +
        " AND (:orientation IS NULL OR m.orientation = :orientation)" +
        // SOCIAL pictures (the Social Media portal's) and ASSETs (the machines' wallpapers…) stay out of every stream
        // unless asked for by category or album
        " AND ((:category IS NULL AND (:hasCollection = true OR m.mediaCategory IS NULL" +
        "      OR m.mediaCategory NOT IN (com.sonic.angels.model.entity.MediaFile.MediaCategory.SOCIAL, com.sonic.angels.model.entity.MediaFile.MediaCategory.ASSET)))" +
        "      OR m.mediaCategory = :category)" +
        " AND (:source IS NULL OR m.mediaSource = :source)" +
        " AND (:ext IS NULL OR m.fileExtension = :ext)" +
        // a file whose known span (event_end) runs past the window counts only with :vague — then any overlap does
        " AND (:hasFrom = false OR (m.eventEnd IS NULL AND m.effectiveDate >= :fromDate)" +
        "      OR (m.eventEnd IS NOT NULL AND (m.effectiveDate >= :fromDate OR (:vague = true AND m.eventEnd > :fromDate))))" +
        " AND (:hasTo = false OR (m.effectiveDate < :toDate AND (m.eventEnd IS NULL OR m.eventEnd <= :toDate OR :vague = true)))" +
        " AND (:favorite IS NULL OR m.isFavorite = :favorite)" +
        " AND (:featured IS NULL OR m.isFeatured = :featured)" +
        " AND (:hasGps IS NULL OR (:hasGps = true AND m.latitude IS NOT NULL) OR (:hasGps = false AND m.latitude IS NULL))" +
        " AND (:hasBox = false OR (m.latitude BETWEEN :south AND :north AND m.longitude BETWEEN :west AND :east))" +
        " AND (:hasPerson = false" +
        "   OR EXISTS (SELECT 1 FROM MediaFile mp JOIN mp.persons pp WHERE mp.id = m.id AND pp.id = :personId)" +
        "   OR EXISTS (SELECT 1 FROM Collection cc JOIN cc.mediaFiles cm JOIN cc.persons cp WHERE cm.id = m.id AND cp.id = :personId))" +
        " AND (:hasTakenBy = false OR EXISTS (" +
        "   SELECT 1 FROM MediaFile mtb WHERE mtb.id = m.id AND mtb.takenBy.id = :takenById))" +
        " AND (:hasCollection = false OR EXISTS (" +
        "   SELECT 1 FROM Collection col JOIN col.mediaFiles colm WHERE col.id = :collectionId AND colm.id = m.id))" +
        " AND (:hasInclude = false OR EXISTS (" +
        "   SELECT 1 FROM MediaFile mi JOIN mi.tags ti WHERE mi.id = m.id AND (ti.id IN :tagIds OR ti.name IN :tagNames)))" +
        " AND (:hasExclude = false OR NOT EXISTS (" +
        "   SELECT 1 FROM MediaFile mx JOIN mx.tags tx WHERE mx.id = m.id AND (tx.id IN :excludeTagIds OR tx.name IN :excludeTagNames)))" +
        " AND (:hasQuery = false OR (LOWER(m.fileName) LIKE :query OR LOWER(m.caption) LIKE :query" +
        "   OR LOWER(m.displayedAddress) LIKE :query" +
        "   OR EXISTS (SELECT 1 FROM MediaFile mq JOIN mq.persons pq WHERE mq.id = m.id" +
        "     AND (LOWER(pq.name) LIKE :query OR LOWER(pq.displayName) LIKE :query))))";

    @Query("SELECT m FROM MediaFile m" + SEARCH_WHERE)
    Page<MediaFile> searchSorted(
        @Param("type") MediaFile.FileType type,
        @Param("orientation") MediaFile.Orientation orientation,
        @Param("category") MediaFile.MediaCategory category,
        @Param("source") String source,
        @Param("ext") String ext,
        @Param("hasFrom") boolean hasFrom,
        @Param("fromDate") java.time.LocalDateTime fromDate,
        @Param("hasTo") boolean hasTo,
        @Param("toDate") java.time.LocalDateTime toDate,
        @Param("vague") boolean vague,
        @Param("favorite") Boolean favorite,
        @Param("featured") Boolean featured,
        @Param("hasGps") Boolean hasGps,
        @Param("hasBox") boolean hasBox,
        @Param("south") double south,
        @Param("west") double west,
        @Param("north") double north,
        @Param("east") double east,
        @Param("hasPerson") boolean hasPerson,
        @Param("personId") UUID personId,
        @Param("hasTakenBy") boolean hasTakenBy,
        @Param("takenById") UUID takenById,
        @Param("hasCollection") boolean hasCollection,
        @Param("collectionId") UUID collectionId,
        @Param("hasInclude") boolean hasInclude,
        @Param("tagIds") List<UUID> tagIds,
        @Param("tagNames") List<String> tagNames,
        @Param("hasExclude") boolean hasExclude,
        @Param("excludeTagIds") List<UUID> excludeTagIds,
        @Param("excludeTagNames") List<String> excludeTagNames,
        @Param("hasQuery") boolean hasQuery,
        @Param("query") String query,
        Pageable pageable);

    // ── Timeline index: how many files fall in each month, newest first ──────
    // effective_date holds UTC in a naive column; months are cut in the caller's
    // zone so the scrubber agrees with what the web shows. Counts the same rows
    // as an unfiltered search, so summing newer buckets gives a page offset.
    @Query(value =
        "SELECT CAST(EXTRACT(YEAR FROM t) AS int) AS y, CAST(EXTRACT(MONTH FROM t) AS int) AS m, COUNT(*) AS c" +
        " FROM (SELECT (effective_date AT TIME ZONE 'UTC') AT TIME ZONE :tz AS t FROM media_files WHERE effective_date IS NOT NULL" +
        "   AND (media_category IS NULL OR media_category NOT IN ('SOCIAL', 'ASSET'))) x" +
        " GROUP BY 1, 2 ORDER BY 1 DESC, 2 DESC", nativeQuery = true)
    List<Object[]> timelineIndex(@Param("tz") String tz);

    @Query("SELECT m FROM MediaFile m" + SEARCH_WHERE + " ORDER BY FUNCTION('RANDOM')")
    List<MediaFile> searchRandom(
        @Param("type") MediaFile.FileType type,
        @Param("orientation") MediaFile.Orientation orientation,
        @Param("category") MediaFile.MediaCategory category,
        @Param("source") String source,
        @Param("ext") String ext,
        @Param("hasFrom") boolean hasFrom,
        @Param("fromDate") java.time.LocalDateTime fromDate,
        @Param("hasTo") boolean hasTo,
        @Param("toDate") java.time.LocalDateTime toDate,
        @Param("vague") boolean vague,
        @Param("favorite") Boolean favorite,
        @Param("featured") Boolean featured,
        @Param("hasGps") Boolean hasGps,
        @Param("hasBox") boolean hasBox,
        @Param("south") double south,
        @Param("west") double west,
        @Param("north") double north,
        @Param("east") double east,
        @Param("hasPerson") boolean hasPerson,
        @Param("personId") UUID personId,
        @Param("hasTakenBy") boolean hasTakenBy,
        @Param("takenById") UUID takenById,
        @Param("hasCollection") boolean hasCollection,
        @Param("collectionId") UUID collectionId,
        @Param("hasInclude") boolean hasInclude,
        @Param("tagIds") List<UUID> tagIds,
        @Param("tagNames") List<String> tagNames,
        @Param("hasExclude") boolean hasExclude,
        @Param("excludeTagIds") List<UUID> excludeTagIds,
        @Param("excludeTagNames") List<String> excludeTagNames,
        @Param("hasQuery") boolean hasQuery,
        @Param("query") String query,
        Pageable pageable);
}
