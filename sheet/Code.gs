/* Exam Raid: treasure ledger. Paste this whole file into Extensions > Apps Script of your Google Sheet,
   then Deploy > New deployment > Web app (Execute as: Me, Who has access: Anyone). */
var HEAD = ['id', 'time', 'hero id', 'student', 'type', 'treasure', 'points', 'note', 'raw'];
var VAL = [1, 1, 3, 8, 25], SET_BONUS = 15;

function sheet_(name, head) {
  var ss = SpreadsheetApp.getActiveSpreadsheet(), s = ss.getSheetByName(name);
  if (!s) { s = ss.insertSheet(name); s.appendRow(head); s.setFrozenRows(1); }
  return s;
}
/* student names must never run as formulas */
function safe_(v) { v = String(v == null ? '' : v); return /^[=+\-@']/.test(v) ? "'" + v : v; }

function doGet() { return out_({ ok: true, app: 'exam-raid' }); }

function doPost(e) {
  var lock = LockService.getScriptLock();
  try {
    lock.waitLock(20000);
    var body = JSON.parse(e.postData.contents), log = sheet_('Log', HEAD), last = log.getLastRow();
    var all = last > 1 ? log.getRange(2, 9, last - 1, 1).getValues().map(function (r) { try { return JSON.parse(r[0]); } catch (x) { return null; } }).filter(Boolean) : [];
    var seen = {}; all.forEach(function (v) { seen[v.i] = 1; });
    var fresh = (body.ev || []).slice(0, 5000).filter(function (v) { if (!v || !v.i || seen[v.i]) return false; seen[v.i] = 1; return true; });
    if (fresh.length) {
      log.getRange(last + 1, 1, fresh.length, 9).setValues(fresh.map(function (v) {
        var type = { d: 'treasure', r: 'redeem', v: 'undo', z: 'prize list' }[v.k] || v.k;
        return [safe_(v.i), new Date(v.s), safe_(v.h), safe_(v.n), type, v.k === 'd' ? safe_(v.x) : '', v.k === 'd' ? VAL[v.t % 5] : v.k === 'r' ? -v.p : '', v.k === 'd' ? '' : safe_(v.x), JSON.stringify(v)];
      }));
      all = all.concat(fresh);
      summary_(all);
    }
    return out_({ ok: true, ev: all });
  } catch (err) {
    return out_({ ok: false, error: String(err) });
  } finally { try { lock.releaseLock(); } catch (x) {} }
}

/* one row per student: treasures, complete sets, points earned, used and left */
function summary_(all) {
  var undone = {}, st = {};
  all.forEach(function (v) { if (v.k === 'v') undone[v.t] = 1; });
  all.slice().sort(function (a, b) { return a.s - b.s; }).forEach(function (v) {
    if ((v.k !== 'd' && v.k !== 'r') || undone[v.i]) return;
    var a = st[v.h] = st[v.h] || { n: '', c: {}, items: 0, pts: 0, used: 0 };
    if (v.n) a.n = v.n;
    if (v.k === 'd') { a.c[v.t] = (a.c[v.t] || 0) + 1; a.items++; a.pts += VAL[v.t % 5]; } else a.used += v.p;
  });
  var rows = Object.keys(st).map(function (h) {
    var a = st[h], sets = 0;
    for (var r = 0; r < 4; r++) if (a.c[r * 5] && a.c[r * 5 + 1] && a.c[r * 5 + 2] && a.c[r * 5 + 3]) sets++;
    var got = a.pts + sets * SET_BONUS;
    return [safe_(a.n), h, a.items, sets, got, a.used, got - a.used];
  }).sort(function (a, b) { return b[6] - a[6]; });
  var head = ['student', 'hero id', 'treasures', 'complete sets', 'points earned', 'points used', 'points left'], s = sheet_('Students', head);
  if (s.getLastRow() > 1) s.getRange(2, 1, s.getLastRow() - 1, 7).clearContent();
  if (rows.length) s.getRange(2, 1, rows.length, 7).setValues(rows);
}

function out_(o) { return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON); }
