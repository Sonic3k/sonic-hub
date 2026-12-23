import api, { stageUploads } from './client'
import { postStaged } from './stagedUpload'
import type { CollectionResponse, CollectionRequest, EventDateInput, MapPoint, MediaFileResponse } from '../types'

/** What "Delete collection + photos" would do (nothing is changed by asking). */
export interface DeletePreview {
  id: string
  name: string
  path: string
  albums: number
  photos: number
  toDelete: number
  toDeleteBytes: number
  keptInOtherAlbums: number
  keptInUse: number
  inUse: { mediaId: string; fileName: string; usedAs: string }[]
}

export interface DeleteResult {
  albumsDeleted: number
  photosDeleted: number
  keptInOtherAlbums: number
  keptInUse: number
  storageDeleted: number
  storageFailed: number
}

export const collectionsApi = {
  getAll: () => api.get<CollectionResponse[]>('/api/collections').then(r => r.data),
  create: (data: CollectionRequest) => api.post<CollectionResponse>('/api/collections', data).then(r => r.data),
  update: (id: string, data: CollectionRequest) => api.put<CollectionResponse>(`/api/collections/${id}`, data).then(r => r.data),
  /** The album and its sub-albums only — their photos stay in the library. */
  delete: (id: string) => api.delete(`/api/collections/${id}`),
  deletePreview: (id: string) => api.get<DeletePreview>(`/api/collections/${id}/delete-preview`).then(r => r.data),
  /** The album, its sub-albums and their photos (database, then B2). */
  deleteWithMedia: (id: string) =>
    api.delete<DeleteResult>(`/api/collections/${id}`, { params: { withMedia: true } }).then(r => r.data),
}

export interface TreeRequest {
  rootName: string
  parentId?: string
  personIds?: string[]
  folders: string[]
}

export interface TreeResponse {
  rootId: string
  pathToId: Record<string, string>
}

export const uploadApi = {
  createTree: (data: TreeRequest) => api.post<TreeResponse>('/api/collections/create-tree', data).then(r => r.data),
  /** Upload one file. collectionId → real B2 path following the collection tree + auto-link. */
  checkExisting: (collectionId: string, files: { fileName: string; fileSize: number }[]) =>
    api.post<{ existing: string[] }>('/api/media-files/check-existing', { collectionId, files })
      .then(r => r.data.existing),
  uploadFile: (file: File, personId?: string, collectionId?: string, allowDuplicate?: boolean, takenByPersonId?: string) => {
    const form = new FormData()
    form.append('file', file)
    if (personId) form.append('personId', personId)
    if (collectionId) form.append('collectionId', collectionId)
    if (file.lastModified) form.append('lastModified', String(file.lastModified))
    if (allowDuplicate) form.append('allowDuplicate', 'true')
    if (takenByPersonId) form.append('takenByPersonId', takenByPersonId)
    return postStaged(form, (body) => api.post<{ duplicate: boolean; media?: MediaFileResponse; existing?: MediaFileResponse }>(
      '/api/media-files/upload', body, { headers: { 'Content-Type': 'multipart/form-data' } }).then(r => r.data), { stage: stageUploads })
  },
  deleteMedia: (ids: string[]) =>
    api.post('/api/media-files/delete-batch', ids).then(r => r.data),
}

export const mediaApi = {
  mapPoints: () => api.get<MapPoint[]>('/api/media-files/map-points').then(r => r.data),
  /** The photos of one map point (points are rounded to 5 decimals, about a metre). */
  atPoint: (lat: number, lon: number, page = 0) =>
    api.get<{ content: MediaFileResponse[]; last: boolean; number: number }>('/api/media-files/search', {
      params: { box: [lat - 5.1e-6, lon - 5.1e-6, lat + 5.1e-6, lon + 5.1e-6].map(x => x.toFixed(7)).join(','), size: 60, page, sortDir: 'asc', inclDetails: true, inclPersons: true, inclTags: true },
    }).then(r => r.data),
  /** What an estimated position rests on (it often quotes messages, so files do not carry it). */
  locationNote: (id: string) => api.get<{ note: string }>(`/api/media-files/${id}/location-note`).then(r => r.data.note),
  patch: (id: string, data: { caption?: string; isFavorite?: boolean; dateTaken?: string; takenByPersonId?: string; mediaSource?: string; event?: EventDateInput }) =>
    api.patch<MediaFileResponse>(`/api/media-files/${id}`, data).then(r => r.data),
  favoriteBatch: (ids: string[], value: boolean) =>
    api.post('/api/media-files/batch/favorite', { ids, value }).then(r => r.data),
  moveBatch: (fromCollectionId: string, toCollectionId: string, ids: string[]) =>
    api.post('/api/media-files/batch/move', { fromCollectionId, toCollectionId, ids }).then(r => r.data),
  addPerson: (id: string, personId: string) =>
    api.post<MediaFileResponse>(`/api/media-files/${id}/persons/${personId}`).then(r => r.data),
  removePerson: (id: string, personId: string) =>
    api.delete<MediaFileResponse>(`/api/media-files/${id}/persons/${personId}`).then(r => r.data),
  addTag: (id: string, tagId: string) =>
    api.post<MediaFileResponse>(`/api/media-files/${id}/tags/${tagId}`).then(r => r.data),
  removeTag: (id: string, tagId: string) =>
    api.delete<MediaFileResponse>(`/api/media-files/${id}/tags/${tagId}`).then(r => r.data),
  tagBatch: (ids: string[], tagId: string) =>
    api.post('/api/media-files/batch/tags', { ids, tagId }).then(r => r.data),
  untagBatch: (ids: string[], tagId: string) =>
    api.delete('/api/media-files/batch/tags', { data: { ids, tagId } }).then(r => r.data),
  takenByBatch: (ids: string[], personId: string) =>
    api.post('/api/media-files/batch/taken-by', { ids, personId }).then(r => r.data),
  addPersonBatch: (ids: string[], personId: string) =>
    api.post('/api/media-files/batch/persons', { ids, personId }).then(r => r.data),
  removePersonBatch: (ids: string[], personId: string) =>
    api.delete('/api/media-files/batch/persons', { data: { ids, personId } }).then(r => r.data),
  addToCollectionBatch: (collectionId: string, ids: string[]) =>
    api.post(`/api/collections/${collectionId}/media/batch`, ids).then(r => r.data),
  removeFromCollectionBatch: (collectionId: string, ids: string[]) =>
    api.delete(`/api/collections/${collectionId}/media/batch`, { data: ids }).then(r => r.data),
  setAsCover: (collectionId: string, mediaId: string) =>
    api.post(`/api/collections/${collectionId}/set-thumbnail/${mediaId}`).then(r => r.data),
}

export const collectionBrowseApi = {
  getByPerson: (personId: string) =>
    api.get<CollectionResponse[]>(`/api/collections/person/${personId}`, { params: { inclChildrenCount: true, inclMediaCount: true } }).then(r => r.data),
  getRoot: () => api.get<CollectionResponse>('/api/collections/root').then(r => r.data),
  /** inclSocial: also the Social Media album (left out of pickers, so its pictures never land in memories or albums) */
  getTopLevel: (inclSocial = false) => api.get<CollectionResponse[]>('/api/collections', { params: { inclChildrenCount: true, inclMediaCount: true, inclPersons: true, inclTags: true, inclSocial } }).then(r => r.data),
  getById: (id: string) => api.get<CollectionResponse>(`/api/collections/${id}`).then(r => r.data),
  getChildren: (id: string, inclSocial = false) => api.get<CollectionResponse[]>(`/api/collections/${id}/children`, { params: { inclChildrenCount: true, inclMediaCount: true, inclPersons: true, inclTags: true, inclSocial } }).then(r => r.data),
  getBreadcrumb: (id: string) => api.get<CollectionResponse[]>(`/api/collections/${id}/breadcrumb`).then(r => r.data),
  getCollectionMedia: (id: string, sort?: string, sortDir?: string) => api.get(`/api/collections/${id}/media`, { params: { sort, sortDir, inclDetails: true, inclPersons: true, inclTags: true } }).then(r => r.data),
}

/** Whole-album tagging: every photo in the album (and its sub-albums when deep). */
export const albumTagsApi = {
  stats: (id: string, deep: boolean) => api.get<{ total: number; tags: { tagId: string; count: number }[] }>(`/api/collections/${id}/tag-stats`, { params: { deep } }).then(r => r.data),
  tagAll: (id: string, tagId: string, deep: boolean) => api.post<{ affected: number }>(`/api/collections/${id}/media-tags/${tagId}`, null, { params: { deep } }).then(r => r.data),
  untagAll: (id: string, tagId: string, deep: boolean) => api.delete<{ affected: number }>(`/api/collections/${id}/media-tags/${tagId}`, { params: { deep } }).then(r => r.data),
}
