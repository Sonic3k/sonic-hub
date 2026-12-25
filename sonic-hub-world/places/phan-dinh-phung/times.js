/* What stands in each of the school's times (meta.js: phases): its sets of shapes, the posters by the stage, what is on the board. Data only. */
export const TIMES = {
  k05: ['chung', 'cay', 'trong', 'xua', 'xe', 'cu'],
  k07: ['chung', 'cay', 'trong', 'xua', 'xe', 'cu'],
  k08: ['chung', 'cay', 'trong', 'xua', 'xe', 'dang'],
  k10: ['chung', 'cay', 'trong', 'moi'],
};
/** the open books on green and on red (19/3/2005, 5/9/2006), then the sunflowers (5/9/2007, 12/5/2008); what hung there after 2009 no picture shows: the sunflowers stay */
export const POSTERS = { k05: { posterA: 'poster05a', posterB: 'poster05b' }, k07: {}, k08: {}, k10: {} };
/** the last morning's chalk stands on the board in the spring of 2008 only (19/5/2008) */
export const BOARD = { k05: '', k07: '', k08: 'board', k10: '' };
