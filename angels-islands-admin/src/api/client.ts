import axios from 'axios'

const api = axios.create({
  baseURL: import.meta.env.VITE_API_URL || 'http://localhost:8080',
  // X-Admin-Client: which admin this is, so the API can refuse a save from a page loaded before a form changed
  // (it would write back parts its list no longer carries). 2 = the memory editor reads the whole memory before it
  // opens; 3 = the journal lists ask for the text, tags and problems that the journal's editor writes back.
  headers: { 'Content-Type': 'application/json', 'X-Admin-Client': '3' },
})

/** Upload URLs for files that go straight to the bucket before their request is sent (stagedUpload.ts). */
export const stageUploads = (list: { name: string; size: number; type: string }[]) =>
  api.post<{ key: string; url: string; method?: string }[]>('/api/uploads/stage', list).then(r => r.data)

export default api
