import { useMemo, useState } from 'react'
import { useInfiniteQuery, useQuery, useQueryClient } from '@tanstack/react-query'
import { MapContainer, TileLayer, CircleMarker, Popup, useMap } from 'react-leaflet'
import { MapPin } from 'lucide-react'
import 'leaflet/dist/leaflet.css'
import { Lightbox } from '../components/media'
import CollectionPicker from '../components/CollectionPicker'
import { mediaApi } from '../api/collections'
import type { MapPoint, MediaFileResponse } from '../types'

/** Half of the photos lie on each side of this value. */
function middle(points: MapPoint[], of: (p: MapPoint) => number) {
  const sorted = [...points].sort((a, b) => of(a) - of(b)), half = sorted.reduce((n, p) => n + p.count, 0) / 2
  let n = 0
  return of(sorted.find(p => (n += p.count) >= half) ?? sorted[0])
}

/** Opens on the city that holds most of the photos (one zoom out shows the rest); on all of them where no city does. */
function FitBounds({ points }: { points: MapPoint[] }) {
  const map = useMap()
  useMemo(() => {
    if (points.length === 0) return
    if (points.length === 1) { map.setView([points[0].lat, points[0].lon], 13); return }
    const count = (ps: MapPoint[]) => ps.reduce((n, p) => n + p.count, 0), lat = middle(points, p => p.lat), lon = middle(points, p => p.lon)
    const city = points.filter(p => Math.abs(p.lat - lat) < 0.06 && Math.abs(p.lon - lon) < 0.06)
    map.fitBounds((count(city) > count(points) / 2 ? city : points).map(p => [p.lat, p.lon] as [number, number]), { padding: [10, 10] })
  }, [points, map])
  return null
}

/** When a point's photos were taken: the day, the month, or the years they span. */
function span(p: MapPoint) {
  const a = (p.from ?? '').slice(0, 10), b = (p.to ?? '').slice(0, 10)
  if (a < '1900' || b < '1900') return b >= '1900' ? b.slice(0, 4) : ''
  if (a === b) return `${a.slice(8)}/${a.slice(5, 7)}/${a.slice(0, 4)}`
  return a.slice(0, 4) !== b.slice(0, 4) ? `${a.slice(0, 4)}–${b.slice(0, 4)}` : a.slice(5, 7) === b.slice(5, 7) ? `${a.slice(5, 7)}/${a.slice(0, 4)}` : a.slice(0, 4)
}

/** The photos of one point, read when its popup opens. */
function PointPhotos({ point, onOpen }: { point: MapPoint; onOpen: (m: MediaFileResponse, all: MediaFileResponse[]) => void }) {
  const q = useInfiniteQuery({
    queryKey: ['media', 'at-point', point.lat, point.lon],
    queryFn: ({ pageParam }) => mediaApi.atPoint(point.lat, point.lon, pageParam),
    initialPageParam: 0,
    getNextPageParam: last => (last.last ? undefined : last.number + 1),
  })
  const items = q.data?.pages.flatMap(p => p.content) ?? []
  const when = span(point), rows = Math.min(3, Math.ceil(point.count / 3))   // room kept from the start, so the map shifts to show all of the popup
  return (
    <div className="w-56">
      {point.name && <p className="text-[12px] font-medium text-slate-700 leading-snug">{point.name}</p>}
      <p className="text-[10px] text-slate-400 leading-snug mb-1.5">
        {point.count} {point.count === 1 ? 'photo' : 'photos'}{when && ` · ${when}`}
        {point.estimated > 0 && ` · ${point.estimated === point.count ? 'estimated position' : `${point.estimated} estimated`}`}
      </p>
      <div className="grid grid-cols-3 gap-1 overflow-y-auto content-start" style={{ height: rows * 76 - 4 }}>
        {items.map(m => (
          <button key={m.id} type="button" onClick={() => onOpen(m, items)} className="h-[72px] rounded-md overflow-hidden bg-slate-100">
            {m.fileType === 'VIDEO' && !m.thumbnailUrl && m.cdnUrl
              ? <video src={`${m.cdnUrl}#t=0.5`} preload="metadata" muted playsInline className="w-full h-full object-cover" />
              : (m.thumbnailUrl || m.cdnUrl) && <img src={m.thumbnailUrl || m.cdnUrl} alt={m.fileName} loading="lazy" className="w-full h-full object-cover" />}
          </button>
        ))}
      </div>
      {(q.hasNextPage || (q.isLoading && point.count > 60)) && (
        <button type="button" onClick={() => q.fetchNextPage()} disabled={q.isFetchingNextPage}
          className="mt-1.5 w-full text-[11px] text-pink-500 hover:bg-pink-50 rounded-md py-1">
          {q.isFetching ? 'Loading...' : 'Show more'}
        </button>
      )}
    </div>
  )
}

export default function MapPage() {
  const [open, setOpen] = useState<{ media: MediaFileResponse; all: MediaFileResponse[] } | null>(null)
  const [picker, setPicker] = useState<string[] | null>(null)
  const qc = useQueryClient()

  const { data: points = [], isLoading } = useQuery<MapPoint[]>({ queryKey: ['media', 'map-points'], queryFn: mediaApi.mapPoints })
  const total = useMemo(() => points.reduce((n, p) => n + p.count, 0), [points])
  const estimated = useMemo(() => points.reduce((n, p) => n + p.estimated, 0), [points])

  const invalidate = () => { qc.invalidateQueries({ queryKey: ['media'] }); qc.invalidateQueries({ queryKey: ['library'] }) }

  const handleAddTo = async (targetId: string) => {
    if (!picker) return
    await mediaApi.addToCollectionBatch(targetId, picker)
    setPicker(null)
  }

  return (
    <div className="p-3 md:p-6 lg:p-8 flex flex-col h-[calc(100dvh-56px)] md:h-dvh">
      <div className="flex flex-wrap items-center gap-x-3 gap-y-1 mb-4">
        <h1 className="text-lg md:text-xl font-semibold text-slate-800">Map</h1>
        <span className="text-[11px] text-slate-400">{total} photos at {points.length} points</span>
        {estimated > 0 && (
          <span className="text-[11px] text-slate-400 inline-flex items-center gap-1.5">
            <span className="inline-block w-2.5 h-2.5 rounded-full bg-pink-500" /> from the camera
            <span className="inline-block w-2.5 h-2.5 rounded-full border-[1.5px] border-dashed border-violet-500 bg-violet-500/20 ml-1.5" /> estimated from the picture
          </span>
        )}
      </div>

      {isLoading ? (
        <p className="text-sm text-slate-400">Loading...</p>
      ) : points.length === 0 ? (
        <div className="text-center py-16">
          <MapPin size={36} className="mx-auto text-slate-200 mb-2" strokeWidth={1} />
          <p className="text-sm text-slate-400">No geotagged photos yet</p>
        </div>
      ) : (
        <div className="flex-1 rounded-2xl overflow-hidden border border-slate-200 min-h-[300px] isolate">{/* the map's own layers stay under the lightbox */}
          <MapContainer center={[16.0, 106.0]} zoom={6} className="w-full h-full" scrollWheelZoom preferCanvas>
            <TileLayer url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png"
              attribution='&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a>' />
            <FitBounds points={points} />
            {points.map(p => {
              const guess = p.estimated === p.count, color = guess ? '#8b5cf6' : '#ec4899'
              return (
                <CircleMarker key={`${p.lat},${p.lon}`} center={[p.lat, p.lon]} radius={Math.min(18, 5 + Math.log2(p.count) * 1.4)}
                  pathOptions={{ color, fillColor: color, fillOpacity: guess ? 0.2 : 0.75, weight: 1.5, dashArray: guess ? '3 3' : undefined }}>
                  <Popup minWidth={224}><PointPhotos point={p} onOpen={(media, all) => setOpen({ media, all })} /></Popup>
                </CircleMarker>
              )
            })}
          </MapContainer>
        </div>
      )}

      {picker && (
        <CollectionPicker title="Add to..." confirmLabel="Add"
          onSelect={handleAddTo} onClose={() => setPicker(null)} />
      )}

      {open && (
        <Lightbox media={open.media} allMedia={open.all} collectionId={null}
          onClose={() => setOpen(null)}
          onNavigate={m => setOpen({ ...open, media: m })}
          onChanged={m => { setOpen({ ...open, media: m }); invalidate() }}
          onAddTo={id => setPicker([id])} />
      )}
    </div>
  )
}
