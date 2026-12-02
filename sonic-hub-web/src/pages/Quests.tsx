/* Nhiệm vụ — what he has to get done, kept like a quest log in a game. A quest shows only its next step; opened, it
   shows every step and the notes on how to go about it. Ticking the last step finishes the quest: it says so for a
   moment and moves to Đã xong. Quests are written whole by Claude from what he asks for; here he ticks, jots a new
   one down in a line, and edits what he needs to. Only on the owner's browser, like Money. */
import { createContext, Fragment, useContext, useEffect, useMemo, useRef, useState, type FormEvent, type ReactNode } from 'react';
import { Link, useSearchParams } from 'react-router-dom';
import type { Quest, QuestGroup } from '../api/quests';
import { markOwner } from '../components/money/data';
import { QuestToasts } from '../components/quests/toast';
import { monthLabel, vnClock } from '../lib/date';
import {
  dueLabel, hasAnyNote, nextStep, notesOf, shortDay, useClosedQuests, useLeaving, useOpenQuests, useQuestGroups,
  useQuestNotes, useQuestWrites,
} from '../lib/quests';

type Groups = Map<string, QuestGroup>;
const useGroupMap = (): Groups => {
  const g = useQuestGroups();
  return useMemo(() => new Map((g.data ?? []).map(x => [x.id, x])), [g.data]);
};

export default function Quests() {
  const [sp] = useSearchParams();
  const done = sp.get('view') === 'done', g = sp.get('g');
  useEffect(() => { markOwner(); document.title = 'Nhiệm vụ · Sonic Hub'; return () => { document.title = 'Sonic Hub'; }; }, []);
  return (
    <div className="wrap page qs">
      {done ? <DoneView /> : <OpenView g={g} />}
      <QuestToasts />
    </div>
  );
}

// ── đang làm ─────────────────────────────────────────────────────────────────

/* Everything still to do: the tracked quests first, open; then each group with its quests as lines. A group picked in
   the sidebar shows only its own. */
function OpenView({ g }: { g: string | null }) {
  const open = useOpenQuests(), groups = useQuestGroups(), byId = useGroupMap(), leaving = useLeaving();
  const roots = (open.data ?? []).filter(r => r.status === 'OPEN' || leaving.has(r.id));
  const group = g && g !== 'none' ? byId.get(g) : undefined;
  const title = g === 'none' ? 'Chưa phân loại' : group ? group.name : 'Nhiệm vụ';

  let body: ReactNode;
  if (g) {
    const mine = roots.filter(r => (g === 'none' ? !r.groupId : r.groupId === g)).sort((a, b) => Number(b.tracked) - Number(a.tracked));
    body = mine.length ? <div className="qs-lines">{mine.map(q => <QuestLine key={q.id} q={q} />)}</div>
      : open.data && <p className="qs-empty">Nhóm này không còn việc nào đang làm.</p>;
  } else {
    const tracked = roots.filter(r => r.tracked), rest = roots.filter(r => !r.tracked);
    const sections: { key: string; name: string; color: string | null; list: Quest[] }[] = [];
    const loose = rest.filter(r => !r.groupId || (!!groups.data && !byId.has(r.groupId)));
    if (loose.length) sections.push({ key: 'none', name: 'Chưa phân loại', color: null, list: loose });
    (groups.data ?? []).forEach(x => {
      const list = rest.filter(r => r.groupId === x.id);
      if (list.length) sections.push({ key: x.id, name: x.name, color: x.color, list });
    });
    body = <>
      {tracked.length > 0 && <section className="qs-tracked">
        <h2 className="qs-h">Đang theo dõi</h2>
        {tracked.map(q => <QuestCard key={q.id} q={q} pinned />)}
      </section>}
      {sections.map(s => (
        <section key={s.key} className="qs-group">
          <h2 className="qs-h"><Link to={`/quests?g=${s.key}`}><i className="qs-gdot" style={{ ['--c' as string]: s.color ?? 'var(--ink3)' }} />{s.name}</Link></h2>
          <div className="qs-lines">{s.list.map(q => <QuestLine key={q.id} q={q} />)}</div>
        </section>
      ))}
      {open.data && roots.length === 0 && <p className="qs-empty">Không còn việc nào đang làm.</p>}
    </>;
  }
  return <>
    <header className="qs-head"><h1>{title}</h1></header>
    <AddQuest groupId={group?.id} />
    {open.isError && <p className="qs-empty">Không đọc được danh sách nhiệm vụ.</p>}
    {body}
  </>;
}

/** one line to jot a quest down: only its name; it goes into the group being looked at, else into Chưa phân loại */
function AddQuest({ groupId }: { groupId?: string }) {
  const { create } = useQuestWrites();
  const [t, setT] = useState(''), [busy, setBusy] = useState(false);
  const submit = async (ev: FormEvent) => {
    ev.preventDefault();
    const title = t.trim(); if (!title || busy) return;
    setBusy(true);
    if (await create({ title, groupId })) setT('');
    setBusy(false);
  };
  return (
    <form className="qs-add" onSubmit={submit}>
      <span aria-hidden="true">+</span>
      <input value={t} onChange={e => setT(e.target.value)} placeholder="Thêm nhiệm vụ…" aria-label="Thêm nhiệm vụ" enterKeyHint="done" disabled={busy} />
    </form>
  );
}

/* A quest as a line: its mark, its name, the next step; opened, the whole card in its place. */
function QuestLine({ q }: { q: Quest }) {
  const [opened, setOpened] = useState(false), leaving = useLeaving().get(q.id);
  if (opened) return <QuestCard q={q} onClose={() => setOpened(false)} />;
  const next = nextStep(q);
  return (
    <div className={`qs-line ${leaving ? `leaving ${leaving.toLowerCase()}` : ''}`}>
      <Mark q={q} />
      <button type="button" className="qs-line-b" onClick={() => setOpened(true)} aria-expanded={false}>
        <b>{q.title}</b>
        {next && <span className="qs-next"><i>▸</i>{next.title}</span>}
      </button>
      <span className="qs-line-a">
        {q.steps.length > 0 && <Pips q={q} />}
        {q.dueOn && <Due on={q.dueOn} />}
        {q.tracked && <span className="qs-star on" aria-label="Đang theo dõi">★</span>}
      </span>
      {leaving && <span className="qs-stamp">{leaving === 'DONE' ? 'Hoàn thành' : 'Đã bỏ'}</span>}
    </div>
  );
}

/** a quest with steps: a diamond, filled when it is done; one without: a box to tick */
function Mark({ q, locked }: { q: Quest; locked?: boolean }) {
  const { setStatus } = useQuestWrites();
  if (q.steps.length || locked) return <span className={`qs-dia ${q.status.toLowerCase()}`} aria-hidden="true" />;
  return <Check on={q.status !== 'OPEN'} dropped={q.status === 'DROPPED'} label={q.title} onClick={() => setStatus(q.id, q.status === 'OPEN' ? 'DONE' : 'OPEN')} />;
}

function Check({ on, dropped, label, onClick, disabled }: { on: boolean; dropped?: boolean; label: string; onClick?: () => void; disabled?: boolean }) {
  return (
    <button type="button" role="checkbox" aria-checked={on} aria-label={label} className={`qs-check ${on ? 'on' : ''} ${dropped ? 'dropped' : ''}`} onClick={onClick} disabled={disabled}>
      <svg viewBox="0 0 20 20" aria-hidden="true">{dropped ? <path d="M5 10h10" /> : <path d="M4.5 10.5l3.5 3.5 7.5-8" />}</svg>
    </button>
  );
}

/** the steps of a quest as pips: done, given up, still to do */
function Pips({ q }: { q: Quest }) {
  const s = q.steps;
  if (s.length > 10) {
    const closed = s.filter(x => x.status !== 'OPEN').length;
    return <span className="qs-bar" aria-hidden="true"><b style={{ width: `${Math.round((closed / s.length) * 100)}%` }} /></span>;
  }
  return <span className="qs-pips" aria-hidden="true">{s.map(x => <i key={x.id} className={x.status.toLowerCase()} />)}</span>;
}

function Due({ on }: { on: string }) {
  const d = dueLabel(on);
  return <span className={`qs-due ${d.tone}`}>{d.text}</span>;
}

// ── a quest opened ───────────────────────────────────────────────────────────

type Panel = { kind: 'edit' | 'due' | 'group' | 'add'; id: string } | null;
interface CardState { root: Quest; notes: Record<string, string>; current: string | null; closed: boolean; panel: Panel; setPanel: (p: Panel) => void }
const Ctx = createContext<CardState | null>(null);
const useCard = () => useContext(Ctx)!;

/* The quest with every step and note. pinned: one of the tracked, always open. closed: in Đã xong (only reopened or
   deleted there). */
function QuestCard({ q, pinned, closed, onClose }: { q: Quest; pinned?: boolean; closed?: boolean; onClose?: () => void }) {
  const full = useQuestNotes(q.id, hasAnyNote(q)), byId = useGroupMap(), leaving = useLeaving().get(q.id);
  const { setTracked } = useQuestWrites();
  const [panel, setPanel] = useState<Panel>(null);
  const notes = useMemo(() => notesOf(full.data), [full.data]);
  const current = closed ? null : nextStep(q)?.id ?? null;
  const group = q.groupId ? byId.get(q.groupId) : undefined;
  const ctx: CardState = { root: q, notes, current, closed: !!closed, panel, setPanel };
  return (
    <Ctx.Provider value={ctx}>
      <article className={`qs-card ${pinned ? 'pinned' : ''} ${leaving ? `leaving ${leaving.toLowerCase()}` : ''}`}>
        <div className="qs-card-top">
          <Mark q={q} locked={closed} />
          {onClose
            ? <button type="button" className="qs-card-t" onClick={onClose} aria-expanded={true}><h3>{q.title}</h3></button>
            : <h3 className="qs-card-t">{q.title}</h3>}
          {!closed && <button type="button" className={`qs-star ${q.tracked ? 'on' : ''}`} onClick={() => setTracked(q.id, !q.tracked)}
            aria-pressed={q.tracked} title={q.tracked ? 'Bỏ theo dõi' : 'Theo dõi'}>{q.tracked ? '★' : '☆'}</button>}
          <NodeMenu n={q} />
        </div>
        {(pinned && group || q.dueOn || closed && q.doneAt) && <div className="qs-meta">
          {pinned && group && <span><i className="qs-gdot" style={{ ['--c' as string]: group.color ?? 'var(--ink3)' }} />{group.name}</span>}
          {q.dueOn && !closed && <Due on={q.dueOn} />}
          {closed && q.doneAt && <span>{q.status === 'DONE' ? 'Xong' : 'Bỏ'} ngày {shortDay(q.doneAt)}</span>}
        </div>}
        <NodePanel n={q} />
        {notes[q.id] && <Note text={notes[q.id]} />}
        {q.steps.length > 0 && <Steps list={q.steps} />}
        {!closed && <AddStep parent={q} first={q.steps.length === 0} />}
        {leaving && <span className="qs-stamp">{leaving === 'DONE' ? 'Hoàn thành' : 'Đã bỏ'}</span>}
      </article>
    </Ctx.Provider>
  );
}

function Steps({ list }: { list: Quest[] }) {
  return <ul className="qs-steps">{list.map(s => <Step key={s.id} s={s} />)}</ul>;
}

function Step({ s }: { s: Quest }) {
  const { notes, current, closed } = useCard(), { setStatus } = useQuestWrites();
  const state = s.status.toLowerCase(), here = s.id === current;
  return (
    <li className={`qs-step ${state} ${here ? 'here' : ''}`}>
      <div className="qs-step-row">
        {s.steps.length
          ? <span className={`qs-dia sm ${state}`} aria-hidden="true" />
          : <Check on={s.status !== 'OPEN'} dropped={s.status === 'DROPPED'} label={s.title} disabled={closed}
              onClick={() => setStatus(s.id, s.status === 'OPEN' ? 'DONE' : 'OPEN')} />}
        <span className="qs-step-t">{here && <i>▸</i>}{s.title}{s.status === 'DROPPED' && <em>bỏ</em>}</span>
        {!closed && <NodeMenu n={s} />}
      </div>
      <NodePanel n={s} />
      {notes[s.id] && <Note text={notes[s.id]} small />}
      {s.steps.length > 0 && <Steps list={s.steps} />}
      {!closed && <AddStep parent={s} hidden />}
    </li>
  );
}

/** what can be done to a quest or a step, behind ⋯ */
function NodeMenu({ n }: { n: Quest }) {
  const { root, closed, setPanel } = useCard(), w = useQuestWrites();
  const [open, setOpen] = useState(false), [armed, setArmed] = useState(false);
  const top = n.id === root.id;
  useEffect(() => { if (!open) setArmed(false); }, [open]);
  const pick = (f: () => void) => () => { setOpen(false); f(); };
  const items: [string, () => void][] = [];
  if (closed) items.push(['Mở lại', pick(() => void w.reopen(n.id))]);
  else {
    if (!top) items.push(['Thêm bước con', pick(() => setPanel({ kind: 'add', id: n.id }))]);
    items.push(['Sửa', pick(() => setPanel({ kind: 'edit', id: n.id }))]);
    if (top) {
      items.push([n.dueOn ? 'Đổi hạn' : 'Đặt hạn', pick(() => setPanel({ kind: 'due', id: n.id }))]);
      items.push(['Chuyển nhóm', pick(() => setPanel({ kind: 'group', id: n.id }))]);
      if (n.steps.length && n.status === 'OPEN') items.push(['Xong cả nhiệm vụ', pick(() => w.setStatus(n.id, 'DONE'))]);
    }
    if (n.status === 'OPEN') items.push([top ? 'Bỏ nhiệm vụ' : 'Bỏ bước này', pick(() => w.setStatus(n.id, 'DROPPED'))]);
    else items.push([top ? 'Mở lại' : 'Làm lại bước này', pick(() => w.setStatus(n.id, 'OPEN'))]);
  }
  return (
    <span className="qs-menu">
      <button type="button" className="qs-more" aria-label="Thêm thao tác" aria-expanded={open} onClick={() => setOpen(v => !v)}>
        <svg viewBox="0 0 20 20" aria-hidden="true"><circle cx="4" cy="10" r="1.6" /><circle cx="10" cy="10" r="1.6" /><circle cx="16" cy="10" r="1.6" /></svg>
      </button>
      {open && <>
        <span className="qs-menu-back" onClick={() => setOpen(false)} />
        <span className="qs-menu-list" role="menu">
          {items.map(([label, run]) => <button key={label} type="button" role="menuitem" onClick={run}>{label}</button>)}
          <button type="button" role="menuitem" className="bad" onClick={() => (armed ? (setOpen(false), void w.remove(n.id, n.title)) : setArmed(true))}>
            {armed ? 'Xóa hẳn?' : 'Xóa'}
          </button>
        </span>
      </>}
    </span>
  );
}

/** the small form a menu item opens, in the quest's own place */
function NodePanel({ n }: { n: Quest }) {
  const { panel, setPanel, notes } = useCard();
  if (!panel || panel.id !== n.id || panel.kind === 'add') return null;
  const close = () => setPanel(null);
  if (panel.kind === 'edit') {
    if (n.hasNote && notes[n.id] === undefined) return <p className="qs-panel wait">Đang đọc ghi chú…</p>;
    return <EditPanel n={n} note={notes[n.id] ?? ''} onDone={close} />;
  }
  if (panel.kind === 'due') return <DuePanel n={n} onDone={close} />;
  return <GroupPanel n={n} onDone={close} />;
}

function EditPanel({ n, note, onDone }: { n: Quest; note: string; onDone: () => void }) {
  const { update } = useQuestWrites();
  const [title, setTitle] = useState(n.title), [text, setText] = useState(note), [busy, setBusy] = useState(false);
  const area = useRef<HTMLTextAreaElement>(null);
  useEffect(() => { const a = area.current; if (a) { a.style.height = 'auto'; a.style.height = `${a.scrollHeight + 2}px`; } }, [text]);
  const save = async (ev: FormEvent) => {
    ev.preventDefault();
    if (!title.trim() || busy) return;
    setBusy(true);
    if (await update(n.id, { title: title.trim(), note: text === note ? undefined : text })) onDone(); else setBusy(false);
  };
  return (
    <form className="qs-panel" onSubmit={save} onKeyDown={e => { if (e.key === 'Escape') onDone(); }}>
      <input value={title} onChange={e => setTitle(e.target.value)} aria-label="Tên" autoFocus />
      <textarea ref={area} value={text} onChange={e => setText(e.target.value)} placeholder="Ghi chú" aria-label="Ghi chú" rows={2} />
      <div className="qs-panel-b"><button type="submit" className="go" disabled={busy}>Lưu</button><button type="button" onClick={onDone}>Hủy</button></div>
    </form>
  );
}

function DuePanel({ n, onDone }: { n: Quest; onDone: () => void }) {
  const { update } = useQuestWrites();
  const [day, setDay] = useState(n.dueOn ?? '');
  const set = async (v: string) => { if (await update(n.id, { dueOn: v })) onDone(); };
  return (
    <form className="qs-panel row" onSubmit={e => { e.preventDefault(); if (day) void set(day); }} onKeyDown={e => { if (e.key === 'Escape') onDone(); }}>
      <label>Hạn <input type="date" value={day} onChange={e => setDay(e.target.value)} autoFocus /></label>
      <div className="qs-panel-b">
        <button type="submit" className="go" disabled={!day}>Lưu</button>
        {n.dueOn && <button type="button" onClick={() => void set('')}>Bỏ hạn</button>}
        <button type="button" onClick={onDone}>Hủy</button>
      </div>
    </form>
  );
}

function GroupPanel({ n, onDone }: { n: Quest; onDone: () => void }) {
  const { update } = useQuestWrites(), groups = useQuestGroups();
  const [name, setName] = useState('');
  const to = async (body: { groupId?: string; group?: string }) => { if (await update(n.id, body)) onDone(); };
  return (
    <div className="qs-panel" onKeyDown={e => { if (e.key === 'Escape') onDone(); }}>
      <div className="qs-chips">
        {(groups.data ?? []).map(g => (
          <button key={g.id} type="button" className={g.id === n.groupId ? 'on' : ''} onClick={() => void to({ groupId: g.id })}>
            <i className="qs-gdot" style={{ ['--c' as string]: g.color ?? 'var(--ink3)' }} />{g.name}
          </button>))}
        <button type="button" className={!n.groupId ? 'on' : ''} onClick={() => void to({ groupId: '' })}>Chưa phân loại</button>
      </div>
      <form className="qs-panel-b" onSubmit={e => { e.preventDefault(); if (name.trim()) void to({ group: name.trim() }); }}>
        <input value={name} onChange={e => setName(e.target.value)} placeholder="Nhóm mới…" aria-label="Nhóm mới" />
        <button type="submit" className="go" disabled={!name.trim()}>Chuyển</button>
        <button type="button" onClick={onDone}>Hủy</button>
      </form>
    </div>
  );
}

/** + Thêm bước under a quest (always there) or under a step (opened from its menu) */
function AddStep({ parent, first, hidden }: { parent: Quest; first?: boolean; hidden?: boolean }) {
  const { panel, setPanel } = useCard(), { create } = useQuestWrites();
  const asked = panel?.kind === 'add' && panel.id === parent.id;
  const [open, setOpen] = useState(false), [t, setT] = useState(''), [busy, setBusy] = useState(false);
  const shown = open || asked;
  if (hidden && !shown) return null;
  const close = () => { setOpen(false); setT(''); if (asked) setPanel(null); };
  if (!shown) return <button type="button" className="qs-addstep" onClick={() => setOpen(true)}>+ {first ? 'Chia thành các bước' : 'Thêm bước'}</button>;
  const submit = async (ev: FormEvent) => {
    ev.preventDefault();
    const title = t.trim(); if (!title || busy) return;
    setBusy(true);
    if (await create({ title, parentId: parent.id })) setT('');
    setBusy(false);
  };
  return (
    <form className={`qs-addstep-f ${hidden ? 'sub' : ''}`} onSubmit={submit}>
      <input value={t} onChange={e => setT(e.target.value)} placeholder={hidden ? 'Bước con…' : 'Bước…'} aria-label="Thêm bước" autoFocus enterKeyHint="done" disabled={busy}
        onKeyDown={e => { if (e.key === 'Escape') close(); }} onBlur={() => { if (!t.trim()) close(); }} />
    </form>
  );
}

/** a note in the hand of the margin; its links read as their site */
function Note({ text, small }: { text: string; small?: boolean }) {
  const host = (u: string) => { try { return new URL(u).hostname.replace(/^www\./, ''); } catch { return u; } };
  const parts = text.split(/(https?:\/\/[^\s)]+)/g);
  return (
    <p className={`qs-note ${small ? 'sm' : ''}`}>
      {parts.map((p, i) => (/^https?:\/\//.test(p)
        ? <a key={i} href={p} target="_blank" rel="noreferrer">{host(p)}</a>
        : <Fragment key={i}>{p}</Fragment>))}
    </p>
  );
}

// ── đã xong ──────────────────────────────────────────────────────────────────

/* What got done (or given up), the latest first, month by month. Opened, a quest shows how it went. */
function DoneView() {
  const closed = useClosedQuests(), byId = useGroupMap();
  const months = useMemo(() => {
    const m: { key: string; list: Quest[] }[] = [];
    (closed.data ?? []).forEach(q => {
      const key = q.doneAt ? vnClock(q.doneAt).slice(0, 7) : '';
      const last = m[m.length - 1];
      if (last && last.key === key) last.list.push(q); else m.push({ key, list: [q] });
    });
    return m;
  }, [closed.data]);
  return <>
    <header className="qs-head"><h1>Đã xong</h1></header>
    {closed.data && !months.length && <p className="qs-empty">Chưa có việc nào xong.</p>}
    {months.map(m => (
      <section key={m.key} className="qs-group">
        <h2 className="qs-h">{m.key ? monthLabel(`${m.key}-01`) : 'Không rõ ngày'}</h2>
        <div className="qs-lines">{m.list.map(q => <DoneLine key={q.id} q={q} group={q.groupId ? byId.get(q.groupId) : undefined} />)}</div>
      </section>
    ))}
  </>;
}

function DoneLine({ q, group }: { q: Quest; group?: QuestGroup }) {
  const [opened, setOpened] = useState(false);
  if (opened) return <QuestCard q={q} closed onClose={() => setOpened(false)} />;
  return (
    <div className={`qs-line closed ${q.status.toLowerCase()}`}>
      <span className={`qs-dia ${q.status.toLowerCase()}`} aria-hidden="true" />
      <button type="button" className="qs-line-b" onClick={() => setOpened(true)} aria-expanded={false}>
        <b>{q.title}</b>
        {group && <span className="qs-next"><i className="qs-gdot" style={{ ['--c' as string]: group.color ?? 'var(--ink3)' }} />{group.name}</span>}
      </button>
      <span className="qs-line-a"><span className="qs-when">{q.status === 'DROPPED' ? 'Bỏ · ' : ''}{q.doneAt ? shortDay(q.doneAt) : ''}</span></span>
    </div>
  );
}

// ── the sidebar ──────────────────────────────────────────────────────────────

export function QuestsSide() {
  const groups = useQuestGroups(), open = useOpenQuests(), [sp] = useSearchParams();
  const done = sp.get('view') === 'done', g = sp.get('g');
  const loose = (open.data ?? []).some(r => r.status === 'OPEN' && !r.groupId);
  return (
    <>
      <h4>Nhiệm vụ</h4>
      <Link to="/quests" className={!done && !g ? 'on' : ''}>Đang làm</Link>
      <Link to="/quests?view=done" className={done ? 'on' : ''}>Đã xong</Link>
      {(!!groups.data?.length || loose) && <h4>Nhóm</h4>}
      {groups.data?.map(x => (
        <Link key={x.id} to={`/quests?g=${x.id}`} className={g === x.id ? 'on' : ''}>
          <i className="qs-gdot" style={{ ['--c' as string]: x.color ?? 'var(--ink3)' }} />{x.name}
        </Link>))}
      {loose && <Link to="/quests?g=none" className={g === 'none' ? 'on' : ''}>Chưa phân loại</Link>}
    </>
  );
}
