// Comet Dash shared high scores
// Paste this into your Google Sheet: Extensions > Apps Script, then deploy it as a web app.

const SHEET_NAME = 'Scores';
const MAX_SCORE = 100000;      // ignore anything bigger than this

function getSheet_() {
  const ss = SpreadsheetApp.getActiveSpreadsheet();
  let sh = ss.getSheetByName(SHEET_NAME);
  if (!sh) {
    sh = ss.insertSheet(SHEET_NAME);
    sh.appendRow(['Time', 'Mode', 'Initials', 'Score']);
    sh.setFrozenRows(1);
  }
  return sh;
}

function topScores_() {
  const rows = getSheet_().getDataRange().getValues().slice(1);
  const out = { easy: [], normal: [] };
  rows.forEach(function (r) {
    const mode = String(r[1]);
    if (out[mode]) out[mode].push({ n: String(r[2]).slice(0, 3), s: Number(r[3]) || 0 });
  });
  Object.keys(out).forEach(function (m) {
    out[m].sort(function (a, b) { return b.s - a.s; });
    out[m] = out[m].slice(0, 5);
  });
  return out;
}

function doGet(e) {
  const p = (e && e.parameter) || {};
  if (p.action === 'add') {
    const mode = String(p.mode || '');
    const initials = String(p.n || '').toUpperCase();
    const score = Math.floor(Number(p.s));
    const valid = (mode === 'easy' || mode === 'normal') &&
                  /^[A-Z0-9?]{1,3}$/.test(initials) &&
                  score > 0 && score <= MAX_SCORE;
    if (valid) {
      const lock = LockService.getScriptLock();
      lock.waitLock(5000);
      try {
        getSheet_().appendRow([new Date(), mode, initials, score]);
      } finally {
        lock.releaseLock();
      }
    }
  }
  return ContentService
    .createTextOutput(JSON.stringify(topScores_()))
    .setMimeType(ContentService.MimeType.JSON);
}
