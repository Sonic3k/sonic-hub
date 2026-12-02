/* The Nhiệm vụ tab's reads, and the rules a tick follows on the page before the API answers — the same rules the API
   keeps (QuestService): closing a quest closes its open steps; when the last open step of a quest closes and one of
   its steps is done, the quest is done, on up the tree; opening a step again opens every closed quest above it. */
import { useSyncExternalStore } from 'react';
import { useQuery, useQueryClient, type QueryClient } from '@tanstack/react-query';
import { questsApi, type Quest, type QuestRequest, type QuestStatus } from '../api/quests';
import { vnClock } from './date';
import { toast } from '../components/quests/toast';

const S = 30_000;
export const OPEN_KEY = ['quests', 'open'] as const;
export const useOpenQuests = () => useQuery({ queryKey: OPEN_KEY, queryFn: () => questsApi.list('open'), staleTime: S });
export const useClosedQuests = () => useQuery({ queryKey: ['quests', 'closed'], queryFn: () => questsApi.list('closed'), staleTime: S });
export const useQuestGroups = () => useQuery({ queryKey: ['quests', 'groups'], queryFn: questsApi.groups, staleTime: 5 * S });
/** one quest with every note: read only when something in it has one */
export const useQuestNotes = (id: string, enabled: boolean) =>
  useQuery({ queryKey: ['quests', 'one', id], queryFn: () => questsApi.one(id), enabled, staleTime: S });

// ── the tree ─────────────────────────────────────────────────────────────────

/** what to do next: the first open step, as deep as it goes; none when every step is closed (or there are none) */
export function nextStep(q: Quest): Quest | null {
  for (const s of q.steps) if (s.status === 'OPEN') return nextStep(s) ?? s;
  return null;
}

export const hasAnyNote = (q: Quest): boolean => q.hasNote || q.steps.some(hasAnyNote);

/** the notes of a quest read whole, by id */
export function notesOf(q: Quest | undefined, into: Record<string, string> = {}): Record<string, string> {
  if (!q) return into;
  if (q.note) into[q.id] = q.note;
  q.steps.forEach(s => notesOf(s, into));
  return into;
}

function pathTo(nodes: Quest[], id: string): Quest[] | null {
  for (const n of nodes) {
    if (n.id === id) return [n];
    const p = pathTo(n.steps, id);
    if (p) return [n, ...p];
  }
  return null;
}

/** the top of the tree holding this quest, among these tops */
export const rootOf = (roots: Quest[], id: string): Quest | null => pathTo(roots, id)?.[0] ?? null;

/** The tops with one quest's status changed and the tree moved as the API moves it. */
export function applyStatus(roots: Quest[], id: string, status: QuestStatus): Quest[] {
  const i = roots.findIndex(r => !!pathTo([r], id));
  if (i < 0) return roots;
  const root: Quest = structuredClone(roots[i]);
  const path = pathTo([root], id)!, target = path[path.length - 1], at = new Date().toISOString().slice(0, 19);
  if (status === 'OPEN') {
    for (const n of path) if (n.status !== 'OPEN') { n.status = 'OPEN'; n.doneAt = null; }
  } else {
    const close = (n: Quest, self: boolean) => {
      if (self || n.status === 'OPEN') { n.status = status; n.doneAt = at; }
      n.steps.forEach(s => close(s, false));
    };
    close(target, true);
    for (let k = path.length - 2; k >= 0; k--) {
      const up = path[k];
      if (up.status !== 'OPEN' || up.steps.some(s => s.status === 'OPEN') || !up.steps.some(s => s.status === 'DONE')) break;
      up.status = 'DONE'; up.doneAt = at;
    }
  }
  const out = roots.slice();
  out[i] = root;
  return out;
}

// ── dates ────────────────────────────────────────────────────────────────────

const today = () => vnClock(new Date().toISOString().slice(0, 19)).slice(0, 10);
const dayNo = (iso: string) => Date.UTC(+iso.slice(0, 4), +iso.slice(5, 7) - 1, +iso.slice(8, 10)) / 86_400_000;

/** how a deadline reads today: late, close, or just the day */
export function dueLabel(dueOn: string): { text: string; tone: 'late' | 'soon' | '' } {
  const days = dayNo(dueOn) - dayNo(today());
  if (days < 0) return { text: `Quá hạn ${-days} ngày`, tone: 'late' };
  if (days === 0) return { text: 'Hạn hôm nay', tone: 'soon' };
  if (days === 1) return { text: 'Hạn ngày mai', tone: 'soon' };
  if (days <= 7) return { text: `Còn ${days} ngày`, tone: 'soon' };
  return { text: `Hạn ${+dueOn.slice(8, 10)}/${+dueOn.slice(5, 7)}`, tone: '' };
}

/** "3/12", with the year when it is not this year's */
export function shortDay(utcIso: string): string {
  const d = vnClock(utcIso), y = d.slice(0, 4);
  return `${+d.slice(8, 10)}/${+d.slice(5, 7)}${y === today().slice(0, 4) ? '' : `/${y}`}`;
}

// ── a quest leaving the list: shown done for a moment, then gone ─────────────

let leaving = new Map<string, QuestStatus>();
const listeners = new Set<() => void>();
const emit = () => listeners.forEach(f => f());
const subscribe = (f: () => void) => { listeners.add(f); return () => { listeners.delete(f); }; };
export const useLeaving = () => useSyncExternalStore(subscribe, () => leaving);
function leave(id: string, status: QuestStatus) {
  leaving = new Map(leaving).set(id, status); emit();
  window.setTimeout(() => { leaving = new Map(leaving); leaving.delete(id); emit(); }, 1700);
}

/** one read again of everything a little after the last write: ticks in a row do not refetch between them */
let syncTimer = 0;
function sync(qc: QueryClient, wait = 1900) {
  window.clearTimeout(syncTimer);
  syncTimer = window.setTimeout(() => { void qc.invalidateQueries({ queryKey: ['quests'] }); }, wait);
}

// ── writes ───────────────────────────────────────────────────────────────────

export function useQuestWrites() {
  const qc = useQueryClient();
  const failed = (e: unknown) => { toast(`Không lưu được: ${e instanceof Error ? e.message : String(e)}`); sync(qc, 0); };

  /** a status, at once on the page; when it closes the whole quest, the quest says so and leaves */
  const setStatus = (id: string, status: QuestStatus) => {
    const roots = qc.getQueryData<Quest[]>(OPEN_KEY) ?? [];
    const before = rootOf(roots, id);
    const after = applyStatus(roots, id, status);
    qc.setQueryData(OPEN_KEY, after);
    const root = before && rootOf(after, id);
    if (before && root && before.status === 'OPEN' && root.status !== 'OPEN') {
      leave(root.id, root.status);
      toast(`${root.status === 'DONE' ? 'Hoàn thành' : 'Đã bỏ'}: ${root.title}`, { label: 'Hoàn tác', run: () => setStatus(id, 'OPEN') });
    }
    questsApi.update(id, { status }).then(() => sync(qc), failed);
  };

  const setTracked = (id: string, tracked: boolean) => {
    qc.setQueryData<Quest[]>(OPEN_KEY, roots => roots?.map(r => (r.id === id ? { ...r, tracked } : r)));
    questsApi.update(id, { tracked }).then(() => sync(qc, 400), failed);
  };

  /** any other change: saved, then read again */
  const update = async (id: string, body: QuestRequest) => {
    try { await questsApi.update(id, body); await qc.invalidateQueries({ queryKey: ['quests'] }); return true; }
    catch (e) { failed(e); return false; }
  };
  const create = async (body: QuestRequest) => {
    try { await questsApi.create(body); await qc.invalidateQueries({ queryKey: ['quests'] }); return true; }
    catch (e) { failed(e); return false; }
  };
  const remove = async (id: string, title: string) => {
    try { await questsApi.remove(id); toast(`Đã xóa: ${title}`); await qc.invalidateQueries({ queryKey: ['quests'] }); }
    catch (e) { failed(e); }
  };
  /** from Đã xong back to the list */
  const reopen = async (id: string) => {
    if (await update(id, { status: 'OPEN' })) toast('Đã mở lại');
  };
  return { setStatus, setTracked, update, create, remove, reopen };
}
