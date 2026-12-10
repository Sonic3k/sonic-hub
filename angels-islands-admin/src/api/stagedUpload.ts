// Uploads that skip the API's network. Railway bills every byte the API sends out, and an upload used to come in and
// go straight back out to the bucket. Now each file goes from the browser into the bucket (under incoming/, with a URL
// from POST /api/uploads/stage), and then the same request as before goes to the same endpoint, each file replaced by
// a field "staged:<field>" that names it. The API takes the file from the bucket and does all it always did with an
// upload (angels-islands-api, package upload). If staging fails before that request is sent, the request goes the old
// way with the files in it, so nothing fails for being staged.
// Same as mushroom-hills-admin/src/api/stagedUpload.js.

/** B2 takes one PUT of up to 5 GB; a bigger file goes the old way (and meets the API's own limit there). */
export const MAX_STAGED = 5_000_000_000
const PARALLEL_PUTS = 3

export interface StageTicket { key: string; url: string; method?: string }
export interface UploadProgress { loaded: number; total: number; lengthComputable: boolean }
type Put = (url: string, file: Blob, type: string, onBytes: (n: number) => void) => Promise<void>

/** The content type a browser gives a file's part in multipart/form-data (the API stores it as the file's type). */
export const partType = (file: Blob): string => file.type || 'application/octet-stream'

const nameOf = (file: Blob): string => (file as File).name ?? 'blob'

/**
 * Sends a FormData as it was always sent, through send(body, onProgress), with its files staged first.
 * stage(list) asks the API for one upload URL per file; put PUTs one file (XHR by default).
 */
export async function postStaged<T>(
  form: FormData,
  send: (body: FormData, onProgress?: (e: UploadProgress) => void) => Promise<T>,
  opts: {
    stage?: (list: { name: string; size: number; type: string }[]) => Promise<StageTicket[]>
    onProgress?: (e: UploadProgress) => void
    put?: Put
  } = {},
): Promise<T> {
  const { stage, onProgress, put = xhrPut } = opts
  const entries = [...form.entries()]
  const files = entries.map(([, v]) => v).filter((v): v is File => v instanceof Blob)
  if (!files.length || !stage) return send(form, onProgress)
  let tickets: StageTicket[]
  try {
    tickets = await stageAll(files, stage, put, onProgress)
  } catch (err) {
    console.warn('Direct upload unavailable, sending the files through the API:', err)
    return send(form, onProgress)
  }
  const body = new FormData()
  let i = 0
  for (const [name, value] of entries) {
    if (value instanceof Blob) {
      const t = tickets[i++]
      body.append('staged:' + name, JSON.stringify({ key: t.key, name: nameOf(value), type: partType(value) }))
    } else {
      body.append(name, value)
    }
  }
  return send(body, undefined)
}

async function stageAll(
  files: Blob[],
  stage: (list: { name: string; size: number; type: string }[]) => Promise<StageTicket[]>,
  put: Put,
  onProgress?: (e: UploadProgress) => void,
): Promise<StageTicket[]> {
  if (files.some((f) => f.size > MAX_STAGED)) throw new Error('a file is over 5 GB')
  const tickets = await stage(files.map((f) => ({ name: nameOf(f), size: f.size, type: partType(f) })))
  if (!Array.isArray(tickets) || tickets.length !== files.length || tickets.some((t) => !t?.url || !t?.key)) {
    throw new Error('staging gave no URL for some files')
  }
  const total = files.reduce((s, f) => s + f.size, 0)
  const loaded = files.map(() => 0)
  const report = () => onProgress?.({ loaded: loaded.reduce((a, b) => a + b, 0), total, lengthComputable: true })
  let next = 0
  const worker = async () => {
    while (next < files.length) {
      const i = next++
      await put(tickets[i].url, files[i], partType(files[i]), (n) => { loaded[i] = n; report() })
      loaded[i] = files[i].size
      report()
    }
  }
  await Promise.all(Array.from({ length: Math.min(PARALLEL_PUTS, files.length) }, worker))
  return tickets
}

/** PUTs one file with XHR, which (unlike fetch) reports upload progress. Nothing but its type goes to the bucket. */
export function xhrPut(url: string, file: Blob, type: string, onBytes: (n: number) => void): Promise<void> {
  return new Promise((resolve, reject) => {
    const xhr = new XMLHttpRequest()
    xhr.open('PUT', url)
    xhr.setRequestHeader('Content-Type', type)
    xhr.upload.onprogress = (e) => { if (e.lengthComputable) onBytes(e.loaded) }
    xhr.onload = () => (xhr.status >= 200 && xhr.status < 300 ? resolve() : reject(new Error(`PUT ${xhr.status}`)))
    xhr.onerror = () => reject(new Error('PUT failed (network or CORS)'))
    xhr.onabort = () => reject(new Error('PUT aborted'))
    xhr.send(file)
  })
}
