/** ANGEL / FRIEND / FAMILY / OTHER are the types to pick; the older ones stay until every person has moved off them. */
export type RelationshipType = 'ANGEL' | 'FRIEND' | 'FAMILY' | 'OTHER'
export type Platform = 'YAHOO' | 'FACEBOOK' | 'SMS' | 'ZALO' | 'TELEGRAM' | 'BLOG' | 'OTHER'
export type ContactPlatform = 'YAHOO' | 'FACEBOOK' | 'ZALO' | 'TELEGRAM' | 'SMS' | 'PHONE' | 'BLOG' | 'INSTAGRAM' | 'TIKTOK' | 'OTHER'
export type ExtractionStatus = 'PENDING' | 'EXTRACTING' | 'DONE' | 'ERROR'

// List response (Summary DTO)
export interface PersonSummary {
  id: string; name: string; displayName?: string; nickname?: string
  relationshipType?: RelationshipType; period?: string
  isSelf?: boolean; isFavorite?: boolean; isFeatured?: boolean; avatarUrl?: string; song?: string
}

// Detail response (DetailResponse DTO)
export interface PersonDetail extends PersonSummary {
  alternativeName?: string; dateOfBirth?: string; bio?: string
  birthDay?: number | null; birthMonth?: number | null; birthYear?: number | null
  gender?: 'MALE' | 'FEMALE' | null
  /** what Huyền học reads a chart from: the clock time ("HH:mm"), its zone and offset, and the birthplace */
  birthTime?: string | null; birthTimeApprox?: boolean | null; birthTimeZone?: string | null; birthUtcOffsetMinutes?: number | null
  birthPlace?: string | null; birthLatitude?: number | null; birthLongitude?: number | null
  firstMet?: string; howWeMet?: string; coverUrl?: string; bannerUrl?: string
  tags?: TagResponse[]; contacts?: ContactResponse[]
  totalCollections?: number; totalMediaFiles?: number
  totalChatArchives?: number; totalFacts?: number; totalEpisodes?: number
  createdAt?: string; updatedAt?: string
}

// Request DTO
export interface PersonRequest {
  name?: string; displayName?: string; alternativeName?: string; nickname?: string
  dateOfBirth?: string; bio?: string; relationshipType?: RelationshipType
  birthDay?: number; birthMonth?: number; birthYear?: number
  /** "" clears; clearing birthTime clears its zone, offset and approx flag, clearing birthPlace its coordinates */
  gender?: string; birthTime?: string; birthTimeApprox?: boolean; birthTimeZone?: string; birthUtcOffsetMinutes?: number
  birthPlace?: string; birthLatitude?: number; birthLongitude?: number
  period?: string; firstMet?: string; howWeMet?: string; song?: string
  isSelf?: boolean; isFavorite?: boolean; isFeatured?: boolean; tagIds?: number[]
}

export interface ContactResponse { id: string; platform: ContactPlatform; identifier: string; displayName?: string; notes?: string; createdAt?: string }
export interface ContactRequest { platform: string; identifier: string; displayName?: string; notes?: string }

export interface TagResponse { id: string; name: string; color?: string; description?: string }
export interface TagRequest { name: string; color?: string; description?: string }
export interface TagStats { id: string; name: string; color?: string; mediaCount: number; albumCount: number; noteCount: number }

/** One point of the map: the photos taken there, how many of them by estimate, first and last date. */
export interface MapPoint { lat: number; lon: number; count: number; estimated: number; name?: string | null; from?: string | null; to?: string | null }

export interface MediaFileResponse {
  id: string; fileName: string; fileType: 'IMAGE' | 'VIDEO' | 'FLASH' | 'AUDIO' | 'DOCUMENT'; mediaCategory?: string
  fileSize?: number; width?: number; height?: number; orientation?: string; aspectRatio?: number
  mimeType?: string; caption?: string; cdnUrl?: string; thumbnailUrl?: string
  /** FLASH / AUDIO / VIDEO: the still shown for the file (also its thumbnailUrl); FLASH: the music played with it */
  posterUrl?: string; soundtrackUrl?: string
  dateTaken?: string; fileDateCreated?: string; fileDateModified?: string
  effectiveDate?: string; uploadedAt?: string
  event?: EventDate | null
  latitude?: number; longitude?: number; displayedAddress?: string; timezone?: string
  /** null = the camera's own position; ESTIMATE = worked out from the picture: locationDetail says how near and how sure, mediaApi.locationNote why */
  locationSource?: 'ESTIMATE' | null
  locationDetail?: { placeName?: string; address?: string; accuracyM?: number; confidence?: number } | null
  duration?: number; isAnimated?: boolean; isFavorite?: boolean; isFeatured?: boolean
  persons?: { id: string; name: string; displayName?: string; avatarUrl?: string }[]
  takenBy?: { id: string; name: string; displayName?: string; avatarUrl?: string }
  mediaSource?: string
  fileExtension?: string
  tags?: TagResponse[]
  // Image EXIF
  imageDetail?: {
    cameraMake?: string; cameraModel?: string; lensModel?: string
    iso?: number; focalLength?: number; aperture?: number; shutterSpeed?: string
    colorSpace?: string; flashFired?: boolean; whiteBalance?: string
    exposureMode?: string; meteringMode?: string; software?: string
    isSelfie?: boolean; isScreenshot?: boolean; isPanorama?: boolean; isPortrait?: boolean
  }
  // Video
  videoDetail?: {
    videoCodec?: string; audioCodec?: string; fps?: number; bitrate?: number
  }
}

/** When the moment really happened, as far as it is known (start of the known span). */
export type DatePrecision = 'DECADE' | 'YEAR' | 'SEASON' | 'MONTH' | 'DAY' | 'HOUR' | 'MINUTE' | 'SECOND'
export interface EventDate { date: string; precision: DatePrecision; approx?: boolean; fromAlbumId?: string | null }
export interface EventDateInput { date: string; precision?: DatePrecision; approx?: boolean }

export interface CollectionResponse {
  id: string; name: string; description?: string; parentId?: string; parentName?: string
  childrenCount?: number; mediaCount?: number; thumbnailUrl?: string; createdAt?: string
  tags?: TagResponse[]; persons?: { id: string; name: string; displayName?: string; avatarUrl?: string }[]
  event?: EventDate | null
}
export interface CollectionRequest { name?: string; description?: string; parentId?: string; personIds?: string[]; tagIds?: string[]; event?: EventDateInput }

export interface ChatArchiveResponse {
  id: string; platform: Platform; title?: string; messageCount?: number
  dateFrom?: string; dateTo?: string; extractionStatus: ExtractionStatus; createdAt: string
  externalKey?: string; sources?: string
  // other chats (not linked to anyone in Persons)
  counterpart?: string; counterpartKey?: string; personId?: string; personName?: string
}

/** DRAFT = written by an import or the AI and not checked yet; CONFIRMED = checked (or typed in) by you. Older rows have none. */
export type MemoryStatus = 'DRAFT' | 'CONFIRMED'

export interface FactResponse { id: string; category: string; key: string; value: string; period?: string; confidence?: number; source?: string; status?: MemoryStatus | null; createdAt?: string }
export interface FactRequest { category: string; key: string; value: string; period?: string; confidence?: number; status?: MemoryStatus }

/** A photo of a memory, as the memory list returns it */
export interface MemoryMediaRef { id: string; fileName: string; url?: string; caption?: string; width?: number; height?: number }
export interface MemoryCollectionRef { id: string; name: string }

export interface EpisodeResponse {
  id: string; summary: string; emotion?: string; importance?: number; occurredAt?: string; createdAt?: string; source?: string
  title?: string; kind?: string; status?: MemoryStatus | null
  /** how far occurredAt is known; occurredAt is then the start of that span */
  precision?: DatePrecision; approx?: boolean; endAt?: string
  /** occurredAt written as far as it is known: "1995", "Hè 1998", "2005-07-15" */
  when?: string
  place?: string; latitude?: number; longitude?: number; externalKey?: string
  media?: MemoryMediaRef[]; collections?: MemoryCollectionRef[]; tags?: TagResponse[]
  persons?: { id: string; name: string; displayName?: string; nickname?: string }[]
  /** where it is told, with the words as written */
  sourceViews?: MemorySourceView[]
}
export interface MemorySourceRef {
  kind: 'FORUM' | 'CHAT' | 'NOTE' | 'LINK'; threadId?: string; archiveId?: string; noteId?: string; position?: number
  excerpt?: string; author?: string; saidAt?: string; url?: string
}
export interface MemorySourceView extends MemorySourceRef {
  threadTitle?: string; forumKey?: string; forumName?: string; archivePlatform?: string; archiveTitle?: string
  archivePersonId?: string; archivePersonName?: string; noteTitle?: string; noteSlug?: string
}
/** In an update a field left out keeps its value, '' clears it; a link list left out keeps the links, [] clears them. */
export interface EpisodeRequest {
  summary?: string; emotion?: string; importance?: number; occurredAt?: string; source?: string
  title?: string; kind?: string; status?: MemoryStatus; precision?: DatePrecision | ''; approx?: boolean; endAt?: string
  place?: string; latitude?: number; longitude?: number
  mediaIds?: string[]; collectionIds?: string[]; tagIds?: string[]; personIds?: string[]
  sources?: MemorySourceRef[]
}
export interface EpisodeQuery {
  q?: string; kind?: string; status?: string; source?: string; tagId?: string; withPersonId?: string
  mediaId?: string; collectionId?: string; from?: string; to?: string; minImportance?: number; oldestFirst?: boolean
  /** the links each memory of the list comes with; the API sends none unless asked (a single memory has them all) */
  inclMedia?: boolean; inclCollections?: boolean; inclTags?: boolean; inclPersons?: boolean; inclSources?: boolean
}

export interface ChapterResponse { id: string; period: string; title?: string; summary?: string; sentiment?: string; sortOrder?: number; source?: string; status?: MemoryStatus | null; createdAt?: string }
export interface ChapterRequest { period: string; title?: string; summary?: string; sentiment?: string; sortOrder?: number; status?: MemoryStatus }

export interface TraitResponse { id: string; trait: string; description?: string; evidence?: string; period?: string; source?: string; status?: MemoryStatus | null; createdAt?: string }
export interface TraitRequest { trait: string; description?: string; evidence?: string; period?: string; status?: MemoryStatus }

/** A long write-up about a person (Markdown), one per source — e.g. "deep" = Claude's deep research */
export interface PersonReport { id: string; source: string; title: string; content: string; updatedAt?: string }

export interface ProblemResponse {
  id: string; title: string; description?: string; status: string
  resolvedAt?: string; createdAt?: string; noteCount?: number
}
export interface ProblemRequest { title?: string; description?: string; status?: string }
export type NoteKind = 'JOURNAL' | 'ARTICLE'
export type NoteStatus = 'DRAFT' | 'PUBLISHED'
export interface JournalNoteResponse {
  id: string; title?: string; content: string; mood?: string
  createdAt?: string; updatedAt?: string
  tags?: TagResponse[]; problems?: ProblemResponse[]
  // article face
  kind?: NoteKind; slug?: string; excerpt?: string; coverMedia?: MediaFileResponse
  category?: string; status?: NoteStatus; publishedAt?: string
  // written by someone else (both author fields empty = my own note)
  authorPersonId?: string; authorPersonName?: string; authorName?: string
  writtenAt?: string; source?: string; externalKey?: string
}
export interface JournalNoteRequest {
  title?: string; content?: string; mood?: string; problemIds?: string[]; tagIds?: string[]
  kind?: NoteKind; slug?: string; excerpt?: string; coverMediaId?: string; clearCover?: boolean
  category?: string; status?: NoteStatus; publishedAt?: string
  authorPersonId?: string; authorName?: string; clearAuthor?: boolean
  writtenAt?: string; clearWrittenAt?: boolean; source?: string
}
export interface JournalAuthor { personId?: string; name?: string; notes: number }

export interface Paged<T> { content: T[]; totalElements: number; totalPages: number; number: number; last: boolean }

// ── Events (sự kiện) ────────────────────────────────────────────────────────
export interface EventMoney { currency: string; out: number; in: number; count: number }
export interface LifeEventSummary {
  id: string; personId: string; parentId?: string | null; coverMediaId?: string | null
  title: string; kind?: string | null; summary?: string | null; place?: string | null; when: string; precision?: string | null
  source?: string | null; externalKey?: string | null; coverUrl?: string | null
  startAt: string; endAt?: string | null; endExclusive: string; approx?: boolean; importance?: number | null
  latitude?: number | null; longitude?: number | null
  albums: number; memories: number; transactions: number; people: number; children: number; money: EventMoney[]
}
export interface LifeEventDetail extends LifeEventSummary {
  parent?: LifeEventSummary | null; childEvents: LifeEventSummary[]
  persons: { id: string; name: string; nickname?: string | null; avatarUrl?: string | null }[]
  albumList: { id: string; name: string; mediaCount?: number | null; thumbnailUrl?: string | null; parentId?: string | null }[]
  memoryList: { id: string; title?: string | null; summary?: string | null; when?: string | null; occurredAt?: string | null; kind?: string | null }[]
  transactionList: { id: string; occurredAt: string; amount: number; currency: string; originalAmount?: number | null; originalCurrency?: string | null
    kind: string; description?: string | null; payeeName?: string | null; category?: string | null; account?: string | null }[]
  /** the dreams that call it up */
  dreamList?: { id: string; title?: string | null; lead?: string | null; dreamtOn: string }[]
}
/** start: yyyy | yyyy-MM | yyyy-MM-dd | yyyy-MM-ddTHH:mm; end: last day ('' clears); lists replace the links */
export interface LifeEventRequest {
  personId?: string; title?: string; kind?: string; summary?: string; start?: string; precision?: string; end?: string; approx?: boolean
  place?: string; importance?: number; parentId?: string; coverMediaId?: string
  personIds?: string[]; collectionIds?: string[]; episodeIds?: string[]; transactionIds?: string[]
}
export interface LifeEventAt { moment: string; current: LifeEventSummary[]; previous?: LifeEventSummary | null; next?: LifeEventSummary | null }

// ── Dreams (giấc mơ) ────────────────────────────────────────────────────────
/** One dream. content = the dream as he told it (did not happen); associations = what it calls up in his waking life
 *  (real). A list sends title and lead, and people / events / texts only when asked; one dream comes whole. */
export interface Dream {
  id: string; personId: string; dreamtOn: string; sortOrder?: number | null
  title?: string | null; lead?: string | null; content?: string | null; associations?: string | null
  persons?: { id: string; name: string; displayName?: string | null; nickname?: string | null; avatarUrl?: string | null }[] | null
  events?: { id: string; title: string; kind?: string | null; when?: string | null }[] | null
  createdAt?: string; updatedAt?: string
}
/** dreamtOn: yyyy-MM-dd. Left out = kept; '' clears title / associations; lists replace the links. */
export interface DreamRequest {
  personId?: string; dreamtOn?: string; sortOrder?: number; title?: string; content?: string; associations?: string
  personIds?: string[]; eventIds?: string[]
}
