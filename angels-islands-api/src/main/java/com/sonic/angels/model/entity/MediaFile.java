package com.sonic.angels.model.entity;
import com.fasterxml.jackson.annotation.JsonIgnore;

import java.util.UUID;
import jakarta.persistence.*;
import org.hibernate.annotations.BatchSize;

import java.time.LocalDateTime;
import java.util.ArrayList;
import java.util.HashSet;
import java.util.List;
import java.util.Set;

@Entity
@Table(name = "media_files", indexes = {
    @Index(name = "idx_media_content_hash", columnList = "content_hash"),
    @Index(name = "idx_media_effective_date", columnList = "effective_date")
})
public class MediaFile extends BaseEntity {

    @Id
    @GeneratedValue(strategy = GenerationType.UUID)
    private UUID id;

    @Column(name = "file_name", nullable = false)
    private String fileName;

    @Column(name = "storage_key", unique = true)
    private String storageKey;

    @Enumerated(EnumType.STRING)
    @Column(name = "storage_provider")
    private StorageProvider storageProvider = StorageProvider.B2;

    /** A still image shown in place of a file that is not an image itself (a Flash card, a recording, a video's first
     *  frame), stored on B2 beside it. */
    @Column(name = "poster_storage_key", length = 1024)
    private String posterStorageKey;

    /** Music that plays with the file, for a Flash card whose player used to play it from outside the movie. */
    @Column(name = "soundtrack_storage_key", length = 1024)
    private String soundtrackStorageKey;

    @Column(name = "video_provider")
    private String videoProvider;

    @Column(name = "video_id")
    private String videoId;

    @Enumerated(EnumType.STRING)
    @Column(name = "file_type", nullable = false)
    private FileType fileType;

    @Enumerated(EnumType.STRING)
    @Column(name = "media_category")
    private MediaCategory mediaCategory;

    @Column(name = "file_size")
    private Long fileSize;

    @Column(name = "width")
    private Integer width;

    @Column(name = "height")
    private Integer height;

    @Enumerated(EnumType.STRING)
    @Column(name = "orientation")
    private Orientation orientation;

    @Column(name = "aspect_ratio")
    private Float aspectRatio;

    @Column(name = "duration")
    private Integer duration;

    @Column(name = "is_favorite")
    private Boolean isFavorite = false;

    @Column(name = "is_featured")
    private Boolean isFeatured = false;

    @Column(name = "mime_type")
    private String mimeType;

    @Column(name = "is_animated")
    private Boolean isAnimated;

    @Column(name = "caption", columnDefinition = "TEXT")
    private String caption;

    @Column(name = "date_taken")
    private LocalDateTime dateTaken;

    @Column(name = "file_date_created")
    private LocalDateTime fileDateCreated;

    @Column(name = "file_date_modified")
    private LocalDateTime fileDateModified;

    @Column(name = "effective_date")
    private LocalDateTime effectiveDate;

    /** When the moment in the picture really happened, as far as it is known (a scan from 1970 carries 1970 here,
     *  while dateTaken keeps the day it was scanned). Start of the known span; see eventPrecision. */
    @Column(name = "event_date")
    private LocalDateTime eventDate;

    @Enumerated(EnumType.STRING)
    @Column(name = "event_precision", length = 16)
    private DatePrecision eventPrecision;

    /** "khoảng" — the span itself is a guess (~1970). */
    @Column(name = "event_approx")
    private Boolean eventApprox;

    /** The album this event date was taken from; null when it was set on the file itself. */
    @Column(name = "event_collection_id")
    private UUID eventCollectionId;

    /** End (exclusive) of the known span — lets a month filter leave out files known only to the year. */
    @Column(name = "event_end")
    private LocalDateTime eventEnd;

    /** Tie-break under effective_date: vaguer dates first (DatePrecision.rank), camera / file dates last. */
    @Column(name = "date_rank")
    private Integer dateRank;

    /** Lowercase extension without the dot (jpg, heic, mp4...). Null when the name has none. */
    @Column(name = "file_extension", length = 16)
    private String fileExtension;

    /** SHA-256 of file bytes — duplicate detection. Not unique: user may intentionally keep clones. */
    @Column(name = "content_hash", length = 64)
    private String contentHash;

    /** Who TOOK this photo/video — distinct from persons (who appears in it). */
    @ManyToOne(fetch = FetchType.LAZY)
    @JoinColumn(name = "taken_by_person_id")
    private Person takenBy;

    /** Provenance, free-form (FACEBOOK, IPHONE, NOKIA, DIGITAL_CAMERA, ZALO, ...).
     *  Deliberately NOT an enum — new sources appear without code/DB changes. Null = unknown. */
    @Column(name = "media_source")
    private String mediaSource;

    @Column(name = "latitude")
    private Double latitude;

    /** UTC offset of the capture location, e.g. "+07:00". Display-only label; dateTaken stays local wall-clock. */
    @Column(name = "timezone")
    private String timezone;

    @Column(name = "longitude")
    private Double longitude;

    /** Where latitude / longitude come from. Null = the camera wrote them into the file. {@link #ESTIMATE} = worked out later
     *  from the picture and what is known of that day; how near and how sure is in the location detail. */
    @Column(name = "location_source", length = 16)
    private String locationSource;

    public static final String ESTIMATE = "ESTIMATE";

    @Column(name = "displayed_address")
    private String displayedAddress;

    @Column(name = "uploaded_at")
    private LocalDateTime uploadedAt;

    // ── Detail tables (1:1) ──────────────────────────────────────────────────
    // A detail row shares its file's id: there is at most one of each. From this side they are mapped as collections
    // (of none or one row), not as one-to-one, on purpose: Hibernate cannot leave the inverse side of a one-to-one
    // unloaded (it has to look whether the row is there), so as one-to-one every file read anywhere — a page of 200
    // photos, a person's avatar, the cover of a note — cost three more statements whether the details were asked for
    // or not. A collection is not touched until something reads it (inclDetails, the upload, the geocoder), and is
    // then fetched for a whole page of files at once. Use getImageDetail() and friends; never the lists themselves.

    @JsonIgnore
    @OneToMany(mappedBy = "mediaFile", cascade = CascadeType.ALL, fetch = FetchType.LAZY, orphanRemoval = true)
    @BatchSize(size = 200)
    private List<MediaImageDetail> imageDetails = new ArrayList<>();

    @JsonIgnore
    @OneToMany(mappedBy = "mediaFile", cascade = CascadeType.ALL, fetch = FetchType.LAZY, orphanRemoval = true)
    @BatchSize(size = 200)
    private List<MediaVideoDetail> videoDetails = new ArrayList<>();

    @JsonIgnore
    @OneToMany(mappedBy = "mediaFile", cascade = CascadeType.ALL, fetch = FetchType.LAZY, orphanRemoval = true)
    @BatchSize(size = 200)
    private List<MediaLocationDetail> locationDetails = new ArrayList<>();

    // ── Relations ────────────────────────────────────────────────────────────

    @JsonIgnore
    @ManyToMany
    @JoinTable(name = "media_file_persons",
        joinColumns = @JoinColumn(name = "media_file_id"),
        inverseJoinColumns = @JoinColumn(name = "person_id"))
    private Set<Person> persons = new HashSet<>();

    @JsonIgnore
    @ManyToMany
    @JoinTable(name = "media_file_tags",
        joinColumns = @JoinColumn(name = "media_file_id"),
        inverseJoinColumns = @JoinColumn(name = "tag_id"))
    private Set<Tag> tags = new HashSet<>();

    // ── Enums ────────────────────────────────────────────────────────────────

    /** DOCUMENT = a PDF (a magazine, a scan): opened in the browser, shown by its poster (its first page). */
    public enum FileType { IMAGE, VIDEO, FLASH, AUDIO, DOCUMENT }
    /** SOCIAL = a picture of the Social Media portal (a profile picture, a post's photo): it lives under the Social
     *  Media album and never shows in the photo streams (home, photos, years, regions, people, a random day).
     *  ASSET = a picture Sonic Hub itself uses that is not one of his photos (a wallpaper of the machines, the photo
     *  of a machine): it lives under the Assets album and is kept out of the same streams. */
    public enum MediaCategory { REGULAR, COVER, BANNER, AVATAR, SCREENSHOT, MEMORY, SOCIAL, ASSET }
    public enum Orientation { HORIZONTAL, VERTICAL, SQUARE }
    public enum StorageProvider { B2, FLICKR, GOOGLE_DRIVE, S3, EXTERNAL }

    // ── Methods ──────────────────────────────────────────────────────────────

    public MediaFile() {}

    @PrePersist
    @Override
    protected void onCreate() {
        super.onCreate();
        calculateEffectiveDate();
    }

    @PreUpdate
    @Override
    protected void onUpdate() {
        super.onUpdate();
        calculateEffectiveDate();
    }

    public void calculateEffectiveDate() {
        if (eventDate != null) {
            DatePrecision p = eventPrecision != null ? eventPrecision : DatePrecision.DAY;
            eventPrecision = p;
            eventDate = p.floor(eventDate);
            effectiveDate = eventDate;
            eventEnd = p.end(eventDate);
            dateRank = p.rank();
            return;
        }
        eventPrecision = null; eventApprox = null; eventEnd = null; eventCollectionId = null;
        dateRank = DatePrecision.DIGITAL_RANK;
        if (dateTaken != null) effectiveDate = dateTaken;
        else if (fileDateModified != null) effectiveDate = fileDateModified;
        else if (fileDateCreated != null) effectiveDate = fileDateCreated;
        else if (uploadedAt != null) effectiveDate = uploadedAt;
        else effectiveDate = LocalDateTime.now();
    }

    public void calculateOrientation() {
        if (width != null && height != null && width > 0 && height > 0) {
            this.aspectRatio = (float) width / height;
            if (Math.abs(aspectRatio - 1.0f) <= 0.05f) this.orientation = Orientation.SQUARE;
            else if (aspectRatio > 1.0f) this.orientation = Orientation.HORIZONTAL;
            else this.orientation = Orientation.VERTICAL;
        }
    }

    public boolean isVideo() { return fileType == FileType.VIDEO; }

    public MediaImageDetail getOrCreateImageDetail() {
        if (imageDetails.isEmpty()) { MediaImageDetail d = new MediaImageDetail(); d.setMediaFile(this); imageDetails.add(d); }
        return imageDetails.get(0);
    }

    public MediaVideoDetail getOrCreateVideoDetail() {
        if (videoDetails.isEmpty()) { MediaVideoDetail d = new MediaVideoDetail(); d.setMediaFile(this); videoDetails.add(d); }
        return videoDetails.get(0);
    }

    public MediaLocationDetail getOrCreateLocationDetail() {
        if (locationDetails.isEmpty()) { MediaLocationDetail d = new MediaLocationDetail(); d.setMediaFile(this); locationDetails.add(d); }
        return locationDetails.get(0);
    }

    // ── Getters / Setters ────────────────────────────────────────────────────

    public UUID getId() { return id; }
    public void setId(UUID id) { this.id = id; }
    public String getFileName() { return fileName; }
    public void setFileName(String fileName) { this.fileName = fileName; }
    public String getStorageKey() { return storageKey; }
    public void setStorageKey(String storageKey) { this.storageKey = storageKey; }
    public StorageProvider getStorageProvider() { return storageProvider; }
    public void setStorageProvider(StorageProvider storageProvider) { this.storageProvider = storageProvider; }
    public String getPosterStorageKey() { return posterStorageKey; }
    public void setPosterStorageKey(String posterStorageKey) { this.posterStorageKey = posterStorageKey; }
    public String getSoundtrackStorageKey() { return soundtrackStorageKey; }
    public void setSoundtrackStorageKey(String soundtrackStorageKey) { this.soundtrackStorageKey = soundtrackStorageKey; }
    /** The B2 keys of this file and what belongs to it (poster, soundtrack): what has to go when it is deleted. */
    public java.util.List<String> storageKeys() {
        return java.util.stream.Stream.of(storageKey, posterStorageKey, soundtrackStorageKey).filter(java.util.Objects::nonNull).toList();
    }
    public String getVideoProvider() { return videoProvider; }
    public void setVideoProvider(String videoProvider) { this.videoProvider = videoProvider; }
    public String getVideoId() { return videoId; }
    public void setVideoId(String videoId) { this.videoId = videoId; }
    public FileType getFileType() { return fileType; }
    public void setFileType(FileType fileType) { this.fileType = fileType; }
    public MediaCategory getMediaCategory() { return mediaCategory; }
    public void setMediaCategory(MediaCategory mediaCategory) { this.mediaCategory = mediaCategory; }
    public Long getFileSize() { return fileSize; }
    public void setFileSize(Long fileSize) { this.fileSize = fileSize; }
    public Integer getWidth() { return width; }
    public void setWidth(Integer width) { this.width = width; }
    public Integer getHeight() { return height; }
    public void setHeight(Integer height) { this.height = height; }
    public Orientation getOrientation() { return orientation; }
    public void setOrientation(Orientation orientation) { this.orientation = orientation; }
    public Float getAspectRatio() { return aspectRatio; }
    public void setAspectRatio(Float aspectRatio) { this.aspectRatio = aspectRatio; }
    public Integer getDuration() { return duration; }
    public void setDuration(Integer duration) { this.duration = duration; }
    public Boolean getIsFavorite() { return isFavorite; }
    public void setIsFavorite(Boolean isFavorite) { this.isFavorite = isFavorite; }
    public Boolean getIsFeatured() { return isFeatured; }
    public void setIsFeatured(Boolean isFeatured) { this.isFeatured = isFeatured; }
    public String getMimeType() { return mimeType; }
    public void setMimeType(String mimeType) { this.mimeType = mimeType; }
    public Boolean getIsAnimated() { return isAnimated; }
    public void setIsAnimated(Boolean isAnimated) { this.isAnimated = isAnimated; }
    public String getCaption() { return caption; }
    public void setCaption(String caption) { this.caption = caption; }
    public LocalDateTime getDateTaken() { return dateTaken; }
    public void setDateTaken(LocalDateTime dateTaken) { this.dateTaken = dateTaken; }
    public LocalDateTime getFileDateCreated() { return fileDateCreated; }
    public void setFileDateCreated(LocalDateTime fileDateCreated) { this.fileDateCreated = fileDateCreated; }
    public LocalDateTime getFileDateModified() { return fileDateModified; }
    public void setFileDateModified(LocalDateTime fileDateModified) { this.fileDateModified = fileDateModified; }
    public LocalDateTime getEventDate() { return eventDate; }
    public void setEventDate(LocalDateTime v) { this.eventDate = v; }
    public DatePrecision getEventPrecision() { return eventPrecision; }
    public void setEventPrecision(DatePrecision v) { this.eventPrecision = v; }
    public Boolean getEventApprox() { return eventApprox; }
    public void setEventApprox(Boolean v) { this.eventApprox = v; }
    public UUID getEventCollectionId() { return eventCollectionId; }
    public void setEventCollectionId(UUID v) { this.eventCollectionId = v; }
    public LocalDateTime getEventEnd() { return eventEnd; }
    public Integer getDateRank() { return dateRank; }
    /** Set (or with null clear) the event date in one go; source = the album it comes from, null = the file's own. */
    public void setEvent(LocalDateTime date, DatePrecision precision, Boolean approx, UUID source) {
        this.eventDate = date; this.eventPrecision = date == null ? null : precision;
        this.eventApprox = date == null ? null : Boolean.TRUE.equals(approx); this.eventCollectionId = date == null ? null : source;
        calculateEffectiveDate();
    }
    public LocalDateTime getEffectiveDate() { return effectiveDate; }
    public void setEffectiveDate(LocalDateTime effectiveDate) { this.effectiveDate = effectiveDate; }
    public String getTimezone() { return timezone; }
    public void setTimezone(String timezone) { this.timezone = timezone; }

    public Double getLatitude() { return latitude; }
    public void setLatitude(Double latitude) { this.latitude = latitude; }
    public Double getLongitude() { return longitude; }
    public void setLongitude(Double longitude) { this.longitude = longitude; }
    public String getLocationSource() { return locationSource; }
    public void setLocationSource(String locationSource) { this.locationSource = locationSource; }
    /** No position read from the file itself: none at all, or only an estimate. */
    public boolean lacksCameraPosition() { return latitude == null || longitude == null || locationSource != null; }
    /** A position read from the file. It takes the place of an estimate, with the address and detail that came with that. */
    public void setCameraPosition(double lat, double lon) {
        if (locationSource != null) { locationSource = null; displayedAddress = null; locationDetails.clear(); }
        latitude = lat; longitude = lon;
    }
    public String getDisplayedAddress() { return displayedAddress; }
    public void setDisplayedAddress(String displayedAddress) { this.displayedAddress = displayedAddress; }
    public LocalDateTime getUploadedAt() { return uploadedAt; }
    public void setUploadedAt(LocalDateTime uploadedAt) { this.uploadedAt = uploadedAt; }
    /** The one detail row of its kind, or null. Reading it loads the row (with those of the other files being read). */
    public MediaImageDetail getImageDetail() { return imageDetails.isEmpty() ? null : imageDetails.get(0); }
    public void setImageDetail(MediaImageDetail d) { putOnly(imageDetails, d); if (d != null) d.setMediaFile(this); }
    public MediaVideoDetail getVideoDetail() { return videoDetails.isEmpty() ? null : videoDetails.get(0); }
    public void setVideoDetail(MediaVideoDetail d) { putOnly(videoDetails, d); if (d != null) d.setMediaFile(this); }
    public MediaLocationDetail getLocationDetail() { return locationDetails.isEmpty() ? null : locationDetails.get(0); }
    public void setLocationDetail(MediaLocationDetail d) { putOnly(locationDetails, d); if (d != null) d.setMediaFile(this); }

    /** the list holds d and nothing else (null: nothing); a list already holding just d is left as it is */
    private static <T> void putOnly(List<T> list, T d) {
        if (d != null && list.size() == 1 && list.get(0) == d) return;
        list.clear();
        if (d != null) list.add(d);
    }
    public Set<Person> getPersons() { return persons; }
    public void setPersons(Set<Person> persons) { this.persons = persons; }
    public Set<Tag> getTags() { return tags; }
    public void setTags(Set<Tag> tags) { this.tags = tags; }
    public String getContentHash() { return contentHash; }
    public void setContentHash(String contentHash) { this.contentHash = contentHash; }
    public Person getTakenBy() { return takenBy; }
    public void setTakenBy(Person takenBy) { this.takenBy = takenBy; }
    public String getMediaSource() { return mediaSource; }
    public void setMediaSource(String mediaSource) { this.mediaSource = mediaSource; }
    public String getFileExtension() { return fileExtension; }
    public void setFileExtension(String fileExtension) { this.fileExtension = fileExtension; }
}
