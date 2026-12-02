/* The short line after a tick ("Hoàn thành: …", with Hoàn tác): one at a time, gone after a moment. */
import { useSyncExternalStore } from 'react';
import { createPortal } from 'react-dom';

interface Action { label: string; run: () => void }
let current: { id: number; text: string; action?: Action } | null = null;
let timer = 0;
const listeners = new Set<() => void>();
const emit = () => listeners.forEach(f => f());

export function toast(text: string, action?: Action) {
  current = { id: Date.now(), text, action };
  window.clearTimeout(timer);
  timer = window.setTimeout(() => { current = null; emit(); }, action ? 5000 : 2600);
  emit();
}

const subscribe = (f: () => void) => { listeners.add(f); return () => { listeners.delete(f); }; };

/** Rendered once by the page, into <body> (the page's entrance animation would trap a fixed element). */
export function QuestToasts() {
  const t = useSyncExternalStore(subscribe, () => current);
  return createPortal(
    <div role="status" aria-live="polite">
      {t && <div key={t.id} className="qs-toast">
        <span>{t.text}</span>
        {t.action && <button type="button" onClick={() => { const a = t.action!; current = null; emit(); a.run(); }}>{t.action.label}</button>}
      </div>}
    </div>,
    document.body,
  );
}
