// npm test (node --test; Node 22 runs the .ts module as it is) — the staged sender against a fake API and bucket.
import { test } from 'node:test'
import assert from 'node:assert/strict'
import { postStaged } from './stagedUpload.ts'

const form = () => {
  const f = new FormData()
  f.append('files', new File([new Uint8Array(10)], 'Ảnh 1.jpg', { type: 'image/jpeg', lastModified: 1 }))
  f.append('files', new File([new Uint8Array(20)], 'clip.heic', { type: '' }))
  f.append('lastModified', '1')
  f.append('lastModified', '2')
  f.append('galleryId', '42')
  return f
}
const tickets = (list) => list.map((_, i) => ({ key: `incoming/k${i}`, url: `https://bucket/put/${i}`, method: 'PUT' }))

test('files go to the bucket and the same request names them in their places', async () => {
  const puts = []
  let sent
  await postStaged(form(), async (body) => { sent = [...body.entries()] }, {
    stage: async (list) => { assert.deepEqual(list, [{ name: 'Ảnh 1.jpg', size: 10, type: 'image/jpeg' }, { name: 'clip.heic', size: 20, type: 'application/octet-stream' }]); return tickets(list) },
    put: async (url, file, type) => { puts.push([url, file.name, type]) },
  })
  assert.deepEqual(puts.sort(), [['https://bucket/put/0', 'Ảnh 1.jpg', 'image/jpeg'], ['https://bucket/put/1', 'clip.heic', 'application/octet-stream']])
  assert.deepEqual(sent, [
    ['staged:files', JSON.stringify({ key: 'incoming/k0', name: 'Ảnh 1.jpg', type: 'image/jpeg' })],
    ['staged:files', JSON.stringify({ key: 'incoming/k1', name: 'clip.heic', type: 'application/octet-stream' })],
    ['lastModified', '1'], ['lastModified', '2'], ['galleryId', '42'],
  ])
})

test('progress counts the bytes of every file, as axios reports an upload', async () => {
  const seen = []
  await postStaged(form(), async () => {}, {
    stage: async (list) => tickets(list),
    put: async (url, file, type, onBytes) => { onBytes(file.size / 2) },
    onProgress: (e) => seen.push([e.loaded, e.total]),
  })
  assert.deepEqual(seen.at(-1), [30, 30])
  assert.ok(seen.every(([l, t]) => t === 30 && l <= 30))
})

for (const [what, opts] of [
  ['staging is refused', { stage: async () => { throw new Error('400') } }],
  ['a PUT fails', { stage: async (list) => tickets(list), put: async () => { throw new Error('PUT failed (network or CORS)') } }],
  ['staging answers oddly', { stage: async () => [{ key: 'x' }] }],
]) {
  test(`when ${what}, the request goes the old way with its files`, async () => {
    const original = form()
    let sentBody, sentProgress
    const onProgress = () => {}
    await postStaged(original, async (body, p) => { sentBody = body; sentProgress = p }, { ...opts, onProgress })
    assert.equal(sentBody, original)
    assert.equal(sentProgress, onProgress)
  })
}

test('a request with no files is sent as it is', async () => {
  const f = new FormData(); f.append('name', 'x')
  let sentBody
  await postStaged(f, async (body) => { sentBody = body }, { stage: async () => { throw new Error('should not stage') } })
  assert.equal(sentBody, f)
})
