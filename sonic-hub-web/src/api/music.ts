/* Music: the lists he kept (checkpoints of his folders, his Spotify playlists) and his Spotify listening — every stream
   of his extended streaming history, counted by the API under any filter. */
import { get } from './client';

export interface ArtistRef { key: string; name: string; country?: string | null }
/** coverUrl = its own picture, else its album's (none: the pages draw the default one); spotifyUrl = its page on Spotify;
 *  spotifySongId = the song of his Spotify listening it is (its page here). These three come with a list, a song, not
 *  with the list of every recording. rotation = it is in his rotation: in a list marked so, now or before it left. */
export interface Track {
  key: string; title: string; version?: string | null; featuring?: string | null; artist?: ArtistRef | null;
  album?: { key: string; title: string; releaseYear?: number | null } | null;
  favorite?: number | null; durationSec?: number | null; firstHeard?: string | null; firstHeardEvidence?: string | null;
  hasAudio: boolean; audioUrl?: string | null; playlists?: string[]; rotation?: boolean;
  coverUrl?: string | null; spotifyUrl?: string | null; spotifySongId?: string | null;
}
/** A memory a song is in: role = BACKGROUND | TIED | MENTIONED (the memory only names it). */
export interface MemoryLink { id: string; title?: string | null; summary?: string | null; when?: string | null; kind?: string | null; role: string; note?: string | null; occurredAt?: string | null }
/** One recording whole: summary = what is known of him and the song (how he came to it, what he said of it), the memories
 *  it is in, the lists that hold it now, its other versions. */
export interface TrackDetail extends Track {
  summary?: string | null; memories: MemoryLink[]; inPlaylists: { key: string; title: string; kind: string; when?: string | null }[]; versions: Track[];
}
/** A recording as a memory shows it. */
export interface MemoryTrack extends Track { role: string; note?: string | null }
export interface Playlist {
  key: string; title: string; kind: 'WINDOW' | 'FULL' | 'CURATED'; when?: string | null; takenAt?: string | null; windowFrom?: string | null;
  deviceKey?: string | null; deviceName?: string | null; eventId?: string | null; eventTitle?: string | null; sourceFolder?: string | null; spotifyId?: string | null;
  summary?: string | null; note?: string | null; tracks: number; withAudio: number;
  /** one of the lists he plays over and over: its songs are the ones in his rotation */
  rotation?: boolean;
}
/** addedAt → removedAt = the stretch the song was in the list (no removedAt = still in it); *Approx = that date was worked
 *  out from what the playlist played then, not recorded by Spotify. */
export interface Entry {
  position?: number | null; fileName?: string | null; note?: string | null; addedAt?: string | null; removedAt?: string | null;
  addedApprox?: boolean | null; removedApprox?: boolean | null; track?: Track | null;
}
/** entries = the songs in the list; removed = the songs that were in it and left */
export interface PlaylistDetail extends Playlist { entries: Entry[]; removed?: Entry[] | null }

/** starts = every stream; plays = the ones of 30 seconds or more; ms = time played; songs, artists, days, first, last = counted on plays */
export interface Totals { starts: number; plays: number; ms: number; songs: number; artists: number; days: number; first: string | null; last: string | null }
/** rotation: on a song's line, when the recording it is stands in his rotation */
export interface Row { key: string; label: string | null; sub: string | null; version: string | null; trackKey: string | null; rotation?: boolean; starts: number; plays: number; ms: number; songs: number; days: number; first: string | null; last: string | null }
export interface Point { bucket: string; key: string | null; plays: number; ms: number }
export interface Report { total: Totals; rows: Row[]; series: Point[] | null }
export interface YearRow { year: string; total: Totals; topSong: Row | null; topArtist: Row | null; topPlaylist: Row | null }
export interface Overview { total: Totals; years: YearRow[] }
export interface Song {
  id: string; key: string; title: string; version: string | null; artist: string; assessment: string | null; total: Totals;
  picked: number; passed: number; finished: number; recording: Track | null;
  tracks: { spotifyId: string; name: string; album: string | null; plays: number }[];
  lists: { key: string; title: string; addedAt: string | null; removedAt?: string | null; addedApprox?: boolean | null; removedApprox?: boolean | null }[];
}
export interface DayPlay {
  at: string; ms: number; songId: string; title: string; version: string | null; artist: string; album: string | null; device: string | null; place: string | null;
  context: string | null; playlistKey: string | null; playlistTitle: string | null; start: string | null; end: string | null; shuffle: boolean | null;
  coverUrl?: string | null;
}
/** What a report is cut down to: a stretch of time (from, to not included) and any side of a stream. */
export interface Filters { from?: string; to?: string; song?: string; artist?: string; album?: string; playlist?: string; context?: string; device?: string; place?: string; q?: string }
export type Group = 'year' | 'month' | 'day' | 'hour' | 'weekday' | 'punch' | 'song' | 'artist' | 'album' | 'playlist' | 'context' | 'device' | 'place' | 'start' | 'end' | 'shuffle' | 'session';

export const musicApi = {
  lists: () => get<Playlist[]>('/music/playlists'),
  list: (key: string) => get<PlaylistDetail>(`/music/playlists/${encodeURIComponent(key)}`),
  track: (key: string) => get<TrackDetail>(`/music/tracks/${encodeURIComponent(key)}`),
  ofMemory: (id: string) => get<MemoryTrack[]>(`/music/memories/${id}/tracks`),
  overview: () => get<Overview>('/music/spotify/overview'),
  report: (group: Group, f: Filters = {}, o: { by?: 'year' | 'month' | 'day' | 'hour' | 'weekday'; sort?: string; limit?: number } = {}) =>
    get<Report>('/music/spotify/report', { group, ...f, ...o }),
  song: (id: string) => get<Song>(`/music/spotify/songs/${id}`),
  day: (date: string) => get<DayPlay[]>('/music/spotify/day', { date }),
};
