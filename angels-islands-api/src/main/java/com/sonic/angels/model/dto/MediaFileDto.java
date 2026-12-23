package com.sonic.angels.model.dto;

import com.sonic.angels.model.entity.MediaFile;
import java.util.UUID;
import java.time.LocalDateTime;
import java.util.Set;

public class MediaFileDto {

    /** Which relationships to populate on Response. Default none (slim); consumers opt in per-call. */
    public record Includes(boolean details, boolean persons, boolean tags) {
        // takenBy rides the persons flag (single lazy FK, still a query per row on lists)
        public static Includes none() { return new Includes(false, false, false); }
        public static Includes all()  { return new Includes(true, true, true); }
    }

    /** One month of the timeline: how many files, newest bucket first. */
    public record TimelineBucket(int year, int month, long count) {}

    public static class UpdateRequest {
        private String caption; private Boolean isFavorite; private String dateTaken;
        private UUID takenByPersonId; private String mediaSource;
        public UUID getTakenByPersonId() { return takenByPersonId; } public void setTakenByPersonId(UUID v) { this.takenByPersonId = v; }
        public String getMediaSource() { return mediaSource; } public void setMediaSource(String v) { this.mediaSource = v; }
        public String getCaption() { return caption; } public void setCaption(String v) { this.caption = v; }
        public Boolean getIsFavorite() { return isFavorite; } public void setIsFavorite(Boolean v) { this.isFavorite = v; }
        public String getDateTaken() { return dateTaken; } public void setDateTaken(String v) { this.dateTaken = v; }
        private EventDateDto event;
        public EventDateDto getEvent() { return event; } public void setEvent(EventDateDto v) { this.event = v; }
    }

    public static class FavoriteBatchRequest {
        private java.util.List<UUID> ids; private boolean value;
        public java.util.List<UUID> getIds() { return ids; } public void setIds(java.util.List<UUID> v) { this.ids = v; }
        public boolean isValue() { return value; } public void setValue(boolean v) { this.value = v; }
    }

    public static class PersonBatchRequest {
        private java.util.List<UUID> ids; private UUID personId;
        public java.util.List<UUID> getIds() { return ids; } public void setIds(java.util.List<UUID> v) { this.ids = v; }
        public UUID getPersonId() { return personId; } public void setPersonId(UUID v) { this.personId = v; }
    }

    public static class FileProbe {
        private String fileName; private Long fileSize;
        public String getFileName() { return fileName; } public void setFileName(String v) { this.fileName = v; }
        public Long getFileSize() { return fileSize; } public void setFileSize(Long v) { this.fileSize = v; }
    }

    public static class CheckExistingRequest {
        private UUID collectionId; private java.util.List<FileProbe> files;
        public UUID getCollectionId() { return collectionId; } public void setCollectionId(UUID v) { this.collectionId = v; }
        public java.util.List<FileProbe> getFiles() { return files; } public void setFiles(java.util.List<FileProbe> v) { this.files = v; }
    }

    public static class TagBatchRequest {
        private java.util.List<UUID> ids; private UUID tagId;
        public java.util.List<UUID> getIds() { return ids; } public void setIds(java.util.List<UUID> v) { this.ids = v; }
        public UUID getTagId() { return tagId; } public void setTagId(UUID v) { this.tagId = v; }
    }

    public static class MoveBatchRequest {
        private UUID fromCollectionId; private UUID toCollectionId; private java.util.List<UUID> ids;
        public UUID getFromCollectionId() { return fromCollectionId; } public void setFromCollectionId(UUID v) { this.fromCollectionId = v; }
        public UUID getToCollectionId() { return toCollectionId; } public void setToCollectionId(UUID v) { this.toCollectionId = v; }
        public java.util.List<UUID> getIds() { return ids; } public void setIds(java.util.List<UUID> v) { this.ids = v; }
    }

    public static class Response {
        private PersonDto.Summary takenBy;
        private String mediaSource;
        private String fileExtension;
        private String contentHash;
        public String getFileExtension() { return fileExtension; } public void setFileExtension(String v) { this.fileExtension = v; }
        /** SHA-256 of the file as uploaded: two rows with the same hash are the same file. */
        public String getContentHash() { return contentHash; } public void setContentHash(String v) { this.contentHash = v; }
        public PersonDto.Summary getTakenBy() { return takenBy; } public void setTakenBy(PersonDto.Summary v) { this.takenBy = v; }
        public String getMediaSource() { return mediaSource; } public void setMediaSource(String v) { this.mediaSource = v; }

        private UUID id; private String fileName; private MediaFile.FileType fileType;
        private MediaFile.MediaCategory mediaCategory; private MediaFile.Orientation orientation;
        private Long fileSize; private Integer width; private Integer height; private Float aspectRatio;
        private Integer duration; private Boolean isFavorite; private Boolean isFeatured;
        private String mimeType; private String caption; private String cdnUrl; private String thumbnailUrl;
        private Boolean isAnimated;
        /** Flash card: the still shown in grids (also its thumbnailUrl) and the music that plays with it. */
        private String posterUrl; private String soundtrackUrl;
        private LocalDateTime dateTaken; private LocalDateTime fileDateCreated;
        private LocalDateTime fileDateModified; private LocalDateTime effectiveDate; private LocalDateTime uploadedAt;
        private Double latitude; private Double longitude; private String displayedAddress; private String timezone;
        /** null = the camera's own position; ESTIMATE = worked out from the picture (locationDetail says how sure and why). */
        private String locationSource;
        private ImageDetailDto imageDetail;
        private VideoDetailDto videoDetail;
        private LocationDetailDto locationDetail;
        private Set<PersonDto.Summary> persons; private Set<TagDto.Response> tags;

        public UUID getId() { return id; } public void setId(UUID v) { this.id = v; }
        public String getFileName() { return fileName; } public void setFileName(String v) { this.fileName = v; }
        public MediaFile.FileType getFileType() { return fileType; } public void setFileType(MediaFile.FileType v) { this.fileType = v; }
        public MediaFile.MediaCategory getMediaCategory() { return mediaCategory; } public void setMediaCategory(MediaFile.MediaCategory v) { this.mediaCategory = v; }
        public MediaFile.Orientation getOrientation() { return orientation; } public void setOrientation(MediaFile.Orientation v) { this.orientation = v; }
        public Long getFileSize() { return fileSize; } public void setFileSize(Long v) { this.fileSize = v; }
        public Integer getWidth() { return width; } public void setWidth(Integer v) { this.width = v; }
        public Integer getHeight() { return height; } public void setHeight(Integer v) { this.height = v; }
        public Float getAspectRatio() { return aspectRatio; } public void setAspectRatio(Float v) { this.aspectRatio = v; }
        public Integer getDuration() { return duration; } public void setDuration(Integer v) { this.duration = v; }
        public Boolean getIsFavorite() { return isFavorite; } public void setIsFavorite(Boolean v) { this.isFavorite = v; }
        public Boolean getIsFeatured() { return isFeatured; } public void setIsFeatured(Boolean v) { this.isFeatured = v; }
        public String getMimeType() { return mimeType; } public void setMimeType(String v) { this.mimeType = v; }
        public String getCaption() { return caption; } public void setCaption(String v) { this.caption = v; }
        public String getCdnUrl() { return cdnUrl; } public void setCdnUrl(String v) { this.cdnUrl = v; }
        public String getThumbnailUrl() { return thumbnailUrl; } public void setThumbnailUrl(String v) { this.thumbnailUrl = v; }
        public String getPosterUrl() { return posterUrl; } public void setPosterUrl(String v) { this.posterUrl = v; }
        public String getSoundtrackUrl() { return soundtrackUrl; } public void setSoundtrackUrl(String v) { this.soundtrackUrl = v; }
        public Boolean getIsAnimated() { return isAnimated; } public void setIsAnimated(Boolean v) { this.isAnimated = v; }
        public LocalDateTime getDateTaken() { return dateTaken; } public void setDateTaken(LocalDateTime v) { this.dateTaken = v; }
        public LocalDateTime getFileDateCreated() { return fileDateCreated; } public void setFileDateCreated(LocalDateTime v) { this.fileDateCreated = v; }
        public LocalDateTime getFileDateModified() { return fileDateModified; } public void setFileDateModified(LocalDateTime v) { this.fileDateModified = v; }
        public LocalDateTime getEffectiveDate() { return effectiveDate; } public void setEffectiveDate(LocalDateTime v) { this.effectiveDate = v; }
        private EventDateDto event;
        public EventDateDto getEvent() { return event; } public void setEvent(EventDateDto v) { this.event = v; }
        public LocalDateTime getUploadedAt() { return uploadedAt; } public void setUploadedAt(LocalDateTime v) { this.uploadedAt = v; }
        public Double getLatitude() { return latitude; } public void setLatitude(Double v) { this.latitude = v; }
        public Double getLongitude() { return longitude; } public void setLongitude(Double v) { this.longitude = v; }
        public String getDisplayedAddress() { return displayedAddress; } public void setDisplayedAddress(String v) { this.displayedAddress = v; }
        public String getTimezone() { return timezone; } public void setTimezone(String v) { this.timezone = v; }
        public String getLocationSource() { return locationSource; } public void setLocationSource(String v) { this.locationSource = v; }
        public LocationDetailDto getLocationDetail() { return locationDetail; } public void setLocationDetail(LocationDetailDto v) { this.locationDetail = v; }
        public ImageDetailDto getImageDetail() { return imageDetail; } public void setImageDetail(ImageDetailDto v) { this.imageDetail = v; }
        public VideoDetailDto getVideoDetail() { return videoDetail; } public void setVideoDetail(VideoDetailDto v) { this.videoDetail = v; }
        public Set<PersonDto.Summary> getPersons() { return persons; } public void setPersons(Set<PersonDto.Summary> v) { this.persons = v; }
        public Set<TagDto.Response> getTags() { return tags; } public void setTags(Set<TagDto.Response> v) { this.tags = v; }
    }

    /** The place of a file. accuracyM, confidence and note belong to an estimated position. */
    public record LocationDetailDto(String placeName, String address, String street, String district, String city,
                                    Integer accuracyM, Integer confidence, String note) {}

    public static class ImageDetailDto {
        private String cameraMake; private String cameraModel; private String lensModel;
        private Integer iso; private Float focalLength; private Float aperture; private String shutterSpeed;
        private String colorSpace; private Boolean flashFired; private String whiteBalance;
        private String exposureMode; private String meteringMode; private String software;
        private Boolean isSelfie; private Boolean isScreenshot; private Boolean isPanorama; private Boolean isPortrait;

        public String getCameraMake() { return cameraMake; } public void setCameraMake(String v) { this.cameraMake = v; }
        public String getCameraModel() { return cameraModel; } public void setCameraModel(String v) { this.cameraModel = v; }
        public String getLensModel() { return lensModel; } public void setLensModel(String v) { this.lensModel = v; }
        public Integer getIso() { return iso; } public void setIso(Integer v) { this.iso = v; }
        public Float getFocalLength() { return focalLength; } public void setFocalLength(Float v) { this.focalLength = v; }
        public Float getAperture() { return aperture; } public void setAperture(Float v) { this.aperture = v; }
        public String getShutterSpeed() { return shutterSpeed; } public void setShutterSpeed(String v) { this.shutterSpeed = v; }
        public String getColorSpace() { return colorSpace; } public void setColorSpace(String v) { this.colorSpace = v; }
        public Boolean getFlashFired() { return flashFired; } public void setFlashFired(Boolean v) { this.flashFired = v; }
        public String getWhiteBalance() { return whiteBalance; } public void setWhiteBalance(String v) { this.whiteBalance = v; }
        public String getExposureMode() { return exposureMode; } public void setExposureMode(String v) { this.exposureMode = v; }
        public String getMeteringMode() { return meteringMode; } public void setMeteringMode(String v) { this.meteringMode = v; }
        public String getSoftware() { return software; } public void setSoftware(String v) { this.software = v; }
        public Boolean getIsSelfie() { return isSelfie; } public void setIsSelfie(Boolean v) { this.isSelfie = v; }
        public Boolean getIsScreenshot() { return isScreenshot; } public void setIsScreenshot(Boolean v) { this.isScreenshot = v; }
        public Boolean getIsPanorama() { return isPanorama; } public void setIsPanorama(Boolean v) { this.isPanorama = v; }
        public Boolean getIsPortrait() { return isPortrait; } public void setIsPortrait(Boolean v) { this.isPortrait = v; }
    }

    public static class VideoDetailDto {
        private String videoCodec; private String audioCodec; private Float fps; private Integer bitrate;

        public String getVideoCodec() { return videoCodec; } public void setVideoCodec(String v) { this.videoCodec = v; }
        public String getAudioCodec() { return audioCodec; } public void setAudioCodec(String v) { this.audioCodec = v; }
        public Float getFps() { return fps; } public void setFps(Float v) { this.fps = v; }
        public Integer getBitrate() { return bitrate; } public void setBitrate(Integer v) { this.bitrate = v; }
    }
}
