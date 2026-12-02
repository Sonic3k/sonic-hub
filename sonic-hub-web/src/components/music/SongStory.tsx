/* What is kept about one recording beyond its plays: how he came to the song and what he said of it — in a chat, a
   journal note, a forum post or a Facebook post — each line with its day and where it was said, and the memories the
   song is in. The same block on both pages of a song. */
import { Link } from 'react-router-dom';
import type { TrackDetail } from '../../api/music';
import { whenText } from '../../lib/music';

const short = (s?: string | null, n = 190) => { const t = (s ?? '').replace(/\s+/g, ' ').trim(); return t.length > n ? `${t.slice(0, t.lastIndexOf(' ', n))}…` : t; };

export default function SongStory({ t }: { t: TrackDetail }) {
  const about = (t.summary ?? '').split(/\n+/).map(p => p.trim()).filter(Boolean);
  if (!about.length && !t.memories.length) return null;
  return (
    <div className={about.length && t.memories.length ? 'mu-two mu-story' : 'mu-story'}>
      {about.length > 0 && <section className="card mu-block mu-about">
        <div className="hd"><h2>Về bài hát</h2><span>anh và bài này, kể lại từ những cuộc trò chuyện và những gì anh từng viết</span></div>
        {about.map((p, i) => <p key={i}>{p}</p>)}
      </section>}
      {t.memories.length > 0 && <section className="card mu-block mu-mems">
        <div className="hd"><h2>Ký ức</h2></div>
        <ul>{t.memories.map(m => (
          <li key={m.id}><Link to={`/memories/${m.id}`}>
            <b>{m.title || short(m.summary, 70)}</b>
            <small>{whenText(m.when)}{m.role === 'MENTIONED' ? ' · có nhắc tới bài này' : ''}</small>
            {m.title && m.summary && <span>{short(m.summary)}</span>}
          </Link></li>))}</ul>
      </section>}
    </div>
  );
}
