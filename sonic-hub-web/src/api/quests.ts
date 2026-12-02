/* /api/quests — the Nhiệm vụ tab. A quest holds steps, and a step steps of its own; only the top of a tree has a
   group and can be tracked. Times are UTC without a Z (lib/date vnClock reads them). */
import { get, send } from './client';

export type QuestStatus = 'OPEN' | 'DONE' | 'DROPPED';

export interface Quest {
  id: string; parentId: string | null; groupId: string | null; title: string;
  /** only on one quest (GET /quests/{id}); a list says hasNote */
  note: string | null; hasNote: boolean;
  status: QuestStatus; dueOn: string | null; doneAt: string | null; createdAt: string;
  tracked: boolean; sortOrder: number; steps: Quest[];
}
export interface QuestGroup { id: string; name: string; color: string | null; sortOrder: number }

/** A field left out keeps what is there; '' clears note, dueOn, groupId; parentId '' moves it to the top. */
export interface QuestRequest {
  title?: string; note?: string; status?: QuestStatus; dueOn?: string; groupId?: string; group?: string;
  parentId?: string; tracked?: boolean; sortOrder?: number; steps?: QuestRequest[];
}

export const questsApi = {
  list: (state: 'open' | 'closed') => get<Quest[]>('/quests', { state }),
  one: (id: string) => get<Quest>(`/quests/${id}`),
  groups: () => get<QuestGroup[]>('/quests/groups'),
  create: (body: QuestRequest) => send<Quest>('POST', '/quests', body),
  update: (id: string, body: QuestRequest) => send<Quest>('PUT', `/quests/${id}`, body),
  remove: (id: string) => send<void>('DELETE', `/quests/${id}`),
};
