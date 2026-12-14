// Runs apps_script/Code.gs in Node with simulated Google services and a mocked Anthropic API.
// Usage: node tests/apps_script_test.js   (no network, nothing billed)
const fs = require('fs'), path = require('path'), vm = require('vm'), crypto = require('crypto'), assert = require('assert');
const ROOT = path.resolve(__dirname, '..');
const content = n => fs.readFileSync(path.join(ROOT, 'content', n), 'utf8');

function makeEnv(opts = {}) {
  const props = {}, cache = {}, sheets = {}, api = { calls: [], reply: null };
  const mkSheet = () => { const rows = [[]]; return {
    rows, getRange(r, c, nr = 1, nc = 1) { return {
      setValues(v) { for (let i = 0; i < v.length; i++) { rows[r - 1 + i] = rows[r - 1 + i] || []; for (let j = 0; j < v[i].length; j++) rows[r - 1 + i][c - 1 + j] = v[i][j]; } return this; },
      setValue(x) { rows[r - 1] = rows[r - 1] || []; rows[r - 1][c - 1] = x; return this; }, setFontWeight() { return this; },
      getValues() { const out = []; for (let i = 0; i < nr; i++) { const row = rows[r - 1 + i] || []; out.push(Array.from({ length: nc }, (_, j) => row[c - 1 + j] ?? '')); } return out; } }; },
    setFrozenRows() {}, setName(n) { sheets[n] = this; }, getDataRange() { return { getValues: () => rows.map(x => x.slice()) }; },
    getLastRow() { return rows.length; }, getLastColumn() { return Math.max(...rows.map(r => r.length)); },
    insertColumnAfter(c) { rows.forEach(r => r.splice(c, 0, '')); },
    appendRow(x) { rows.push(x); } }; };
  // getRange(...).getValues() for reads of a block
  const _mk = mkSheet; 
  const ss = { getId: () => 'sheet1', getUrl: () => 'https://sheet', getSheets: () => [sheets._first || (sheets._first = mkSheet())],
    getSheetByName: n => sheets[n], insertSheet: n => (sheets[n] = mkSheet()) };
  const ctx = {
    console, JSON, Math, Date, String, Number, Object, Array, RegExp, Error,
    PropertiesService: { getScriptProperties: () => ({ getProperty: k => props[k] ?? null, setProperty: (k, v) => { props[k] = String(v); }, setProperties: o => Object.assign(props, o) }) },
    CacheService: { getScriptCache: () => ({ get: k => cache[k] ?? null, put: (k, v) => { cache[k] = v; } }) },
    LockService: { getScriptLock: () => ({ waitLock() {}, releaseLock() {} }) },
    SpreadsheetApp: { create: () => ss, openById: () => ss },
    ScriptApp: { getProjectTriggers: () => [], newTrigger: () => ({ timeBased: () => ({ everyHours: () => ({ create() {} }) }) }) },
    Logger: { log() {} },
    Utilities: {
      getUuid: () => crypto.randomUUID(),
      DigestAlgorithm: { SHA_256: 'sha256' }, Charset: { UTF_8: 'utf8' },
      computeDigest: (_, s) => [...crypto.createHash('sha256').update(s).digest()].map(b => b > 127 ? b - 256 : b),
      computeHmacSha256Signature: (s, key) => [...crypto.createHmac('sha256', key).update(s).digest()].map(b => b > 127 ? b - 256 : b) },
    ContentService: { MimeType: { JSON: 'json' }, createTextOutput: t => ({ setMimeType: () => ({ text: t }) }) },
    UrlFetchApp: { fetch(url, opts) {
      if (url.startsWith('https://site.test/content/')) return { getResponseCode: () => 200, getContentText: () => content(url.split('/').pop()) };
      if (url === 'https://api.anthropic.com/v1/messages') {
        const req = JSON.parse(opts.payload); api.calls.push({ req, headers: opts.headers });
        const r = api.reply || {};
        const body = { stop_reason: r.stop || 'end_turn', usage: { input_tokens: 3000, output_tokens: 1500 },
          content: [{ type: 'text', text: r.text ?? JSON.stringify({ mark: r.mark ?? 4, band: '3–4', position: 'top', summary: 'Clear.', strengths: ['Quotes A.'], improve: ['Use B.'], off_task: false, wellbeing_flag: !!r.flag }) }] };
        return { getResponseCode: () => r.status || 200, getContentText: () => JSON.stringify(body) };
      }
      throw new Error('unexpected fetch ' + url);
    } } };
  vm.createContext(ctx);
  vm.runInContext(fs.readFileSync(path.join(ROOT, 'apps_script', 'Code.gs'), 'utf8'), ctx);
  ctx.setup();
  // Settings: site URL; Students: two students with PINs, then hash them
  const set = sheets.Settings.rows; set.forEach(r => { if (r[0] === 'feedback.siteUrl') r[1] = 'https://site.test/'; });
  if (opts.oldLayout) sheets.Students.rows[0] = ['studentId', 'initials', 'pinHash', 'active', 'newPin (typed here, replaced by a hash)'];
  if (opts.oldLayout) sheets.Students.rows.push(['s01', 'A.B.', '', true, '1234'], ['S02', 'C.D.', '', 'FALSE', '5678']);
  else sheets.Students.rows.push(['s01', 'A.B.', 'HL', '', true, '1234'], ['S02', 'C.D.', 'HL', '', 'FALSE', '5678']);
  ctx.hashNewPins();
  props.ANTHROPIC_API_KEY = 'sk-test';
  const post = body => JSON.parse(ctx.doPost({ postData: { contents: JSON.stringify(body) } }).text);
  return { ctx, props, sheets, api, post, setSetting(k, v) { set.forEach(r => { if (r[0] === k) r[1] = v; }); } };
}

const ANSWER = Array(6).fill('Source A shows that refugees reached the camps in poor health after weeks of walking.').join(' ');
let n = 0; const test = (name, fn) => { fn(); n++; console.log('ok', name); };

test('login and token', () => {
  const e = makeEnv();
  assert.equal(e.post({ action: 'login', studentId: 'S01', pin: '9999' }).error, 'bad_credentials');
  assert.equal(e.post({ action: 'login', studentId: 'S02', pin: '5678' }).error, 'bad_credentials'); // inactive
  const j = e.post({ action: 'login', studentId: 's01', pin: '1234' });
  assert.ok(j.ok && j.token.startsWith('S01.')); assert.deepEqual(j.left, { today: 3, week: 10 });
  assert.equal(e.post({ action: 'feedback', studentId: 'S01', token: j.token + 'x', payload: {} }).error, 'bad_credentials');
  assert.ok(!e.sheets.Students.rows[1][5] && e.sheets.Students.rows[1][3].length === 64); // PIN replaced by hash
});

test('feedback happy path; no name or PIN sent; answer not stored', () => {
  const e = makeEnv(); const t = e.post({ action: 'login', studentId: 'S01', pin: '1234' }).token;
  const r = e.post({ action: 'feedback', studentId: 'S01', token: t, payload: { k: 'w17|0|q1', text: ANSWER } });
  assert.ok(r.ok, JSON.stringify(r)); assert.equal(r.feedback.mark, 4); assert.equal(r.feedback.band, '3–4'); assert.deepEqual(r.left, { today: 2, week: 9 });
  const c = e.api.calls[0];
  assert.equal(c.req.model, 'claude-sonnet-5-5'); assert.equal(c.req.output_config.effort, 'medium'); assert.equal(c.req.fallbacks, 'default');
  assert.equal(c.headers['anthropic-beta'], 'server-side-fallback-2026-07-01');
  const sent = JSON.stringify(c.req); assert.ok(!sent.includes('A.B.') && !sent.includes('1234') && sent.includes('<student_answer>') && sent.includes('Source A:'));
  const log = e.sheets.Log.rows.at(-1); assert.equal(log[1], 'S01'); assert.equal(log[10], 'ok');
  assert.ok(!JSON.stringify(e.sheets.Log.rows).includes('weeks of walking')); // answer text is not logged
  assert.ok(Math.abs(log[9] - 0.021) < 1e-9); // 3000*2/1e6 + 1500*10/1e6
  const st = Object.fromEntries(e.sheets.Status.rows.slice(1)); assert.ok(Math.abs(st['spent this month (USD)'] - 0.021) < 1e-9);
});

test('daily and weekly limits, cooldown', () => {
  const e = makeEnv(); e.setSetting('limit.cooldownSeconds', 0); const t = e.post({ action: 'login', studentId: 'S01', pin: '1234' }).token;
  const ask = () => e.post({ action: 'feedback', studentId: 'S01', token: t, payload: { k: 'w17|0|q1', text: ANSWER } });
  for (let i = 0; i < 3; i++) assert.ok(ask().ok);
  assert.equal(ask().error, 'day_limit'); assert.equal(e.api.calls.length, 3);
  e.setSetting('limit.perStudentPerDay', 50);
  for (let i = 0; i < 7; i++) assert.ok(ask().ok);
  assert.equal(ask().error, 'week_limit');
  const e2 = makeEnv(); const t2 = e2.post({ action: 'login', studentId: 'S01', pin: '1234' }).token;
  assert.ok(e2.post({ action: 'feedback', studentId: 'S01', token: t2, payload: { k: 'w17|0|q1', text: ANSWER } }).ok);
  assert.equal(e2.post({ action: 'feedback', studentId: 'S01', token: t2, payload: { k: 'w17|0|q1', text: ANSWER } }).error, 'cooldown');
});

test('monthly budget cap stops spending', () => {
  const e = makeEnv(); ['limit.cooldownSeconds'].forEach(k => e.setSetting(k, 0));
  e.setSetting('limit.perStudentPerDay', 500); e.setSetting('limit.perStudentPerWeek', 500); e.setSetting('limit.perDay', 500); e.setSetting('budget.monthlyUSD', 1);
  const t = e.post({ action: 'login', studentId: 'S01', pin: '1234' }).token; let ok = 0, last;
  for (let i = 0; i < 100; i++) { last = e.post({ action: 'feedback', studentId: 'S01', token: t, payload: { k: 'w17|0|q1', text: ANSWER } }); if (!last.ok) break; ok++; }
  assert.equal(last.error, 'budget'); const u = JSON.parse(e.props.USAGE);
  assert.ok(u.spent <= 1 && ok > 30 && ok < 48, `${ok} ${u.spent}`);
  e.setSetting('budget.monthlyUSD', 1000); // above the hard ceiling: capped at 50
  assert.ok(e.post({ action: 'feedback', studentId: 'S01', token: t, payload: { k: 'w17|0|q1', text: ANSWER } }).ok);
});

test('switch off, lengths, locked and unknown questions never reach the API', () => {
  const e = makeEnv(); const t = e.post({ action: 'login', studentId: 'S01', pin: '1234' }).token;
  const ask = (k, text) => e.post({ action: 'feedback', studentId: 'S01', token: t, payload: { k, text } }).error;
  assert.equal(ask('w17|0|q1', 'too short'), 'too_short');
  assert.equal(ask('w17|0|q1', 'word '.repeat(700)), 'too_long');
  assert.equal(ask('w20|0|a', ANSWER), 'not_open');
  assert.equal(ask('nope|0|q1', ANSWER), 'bad_question');
  e.setSetting('feedback.enabled', false); assert.equal(ask('w17|0|q1', ANSWER), 'feedback_off');
  assert.equal(e.api.calls.length, 0);
});

test('refusal, bad output, busy; cost still counted; mark clamped; flags logged', () => {
  const e = makeEnv(); e.setSetting('limit.cooldownSeconds', 0); e.setSetting('limit.perStudentPerDay', 20);
  const t = e.post({ action: 'login', studentId: 'S01', pin: '1234' }).token;
  const ask = () => e.post({ action: 'feedback', studentId: 'S01', token: t, payload: { k: 'ia|0|iaA', text: ANSWER } });
  e.api.reply = { stop: 'refusal', text: '' }; assert.equal(ask().error, 'declined');
  e.api.reply = { text: 'not json' }; assert.equal(ask().error, 'feedback_failed');
  e.api.reply = { status: 529 }; assert.equal(ask().error, 'busy');
  e.api.reply = { mark: 99, flag: true }; const r = ask(); assert.equal(r.feedback.mark, 6);
  assert.equal(e.sheets.Log.rows.at(-1)[11], 'check in');
  assert.ok(JSON.parse(e.props.USAGE).spent > 0.08);
});

test('PIN lockout after 10 failures', () => {
  const e = makeEnv();
  for (let i = 0; i < 10; i++) e.post({ action: 'login', studentId: 'S01', pin: '0000' });
  assert.equal(e.post({ action: 'login', studentId: 'S01', pin: '1234' }).error, 'locked');
});

test('periods use Astana time and Monday weeks', () => {
  const e = makeEnv();
  const p = e.ctx.periods_(Date.parse('2026-12-13T20:00:00Z')); // Mon 14 Dec 01:00 in Astana
  assert.equal(p.day, '2026-12-14'); assert.equal(p.week, '2026-12-14'); assert.equal(p.month, '2026-12');
  assert.equal(e.ctx.periods_(Date.parse('2026-12-13T18:00:00Z')).week, '2026-12-07'); // Sun 23:00 in Astana
});
test('old sheet layout still signs in, and upgradeForDashboard migrates it without new PINs', () => {
  const e = makeEnv({ oldLayout: true });
  const t = e.post({ action: 'login', studentId: 'S01', pin: '1234' }).token; assert.ok(t);
  e.ctx.upgradeForDashboard();
  assert.deepEqual(e.sheets.Students.rows[0].slice(0, 6).map(x => String(x).split(' ')[0]), ['studentId', 'initials', 'level', 'pinHash', 'active', 'newPin']);
  assert.equal(e.sheets.Students.rows[1][2], 'HL'); assert.equal(e.sheets.Students.rows[1][3].length, 64);
  assert.deepEqual(e.sheets.Activity.rows[0], ['received', 'time', 'studentId', 'app', 'type', 'sectionId', 'itemId', 'score', 'minutes', 'words', 'kind', 'draft', 'eid']);
  assert.ok(e.post({ action: 'login', studentId: 'S01', pin: '1234' }).ok);
  assert.ok(e.post({ action: 'activity', studentId: 'S01', token: t, app: 'dp28-history', events: [{ eid: 'x1', t: new Date().toISOString(), type: 'open' }] }).ok); // old token still valid
  e.ctx.upgradeForDashboard(); assert.equal(e.sheets.Students.rows[0].length, 6); // running twice changes nothing
});

test('activity: token checked, unknown types dropped, text cleaned, numbers clamped, 200 max', () => {
  const e = makeEnv(); const t = e.post({ action: 'login', studentId: 'S01', pin: '1234' }).token;
  assert.equal(e.post({ action: 'activity', studentId: 'S01', token: 'bad', events: [] }).error, 'bad_credentials');
  const evs = [{ eid: 'e1', t: '2026-12-14T07:00:00Z', type: 'written', sectionId: 'w17', itemId: 'w17:0:q1', score: 1.7, words: 120, kind: 'p1q1', draft: 2 },
    { eid: 'e2', t: 'nonsense', type: 'hack' }, { eid: '=cmd', t: '2099-01-01', type: 'time', sectionId: '-1+1', itemId: '=HYPERLINK("x")', minutes: 9999 }];
  const r = e.post({ action: 'activity', studentId: 'S01', token: t, app: 'dp28-history', events: evs });
  assert.equal(r.saved, 2);
  const rows = e.sheets.Activity.rows.slice(1);
  assert.equal(rows[0][2], 'S01'); assert.equal(rows[0][3], 'dp28-history'); assert.equal(rows[0][4], 'written'); assert.equal(rows[0][7], 1); assert.equal(rows[0][9], 120); assert.equal(rows[0][11], 2);
  assert.equal(rows[1][5], "'-11"); assert.equal(rows[1][6], 'HYPERLINK(x)'); assert.equal(rows[1][8], 600); assert.equal(rows[1][12], 'cmd');
  assert.ok(rows.every(r => r.every(c => !/^[=+\-@]/.test(String(c)))));
  const many = Array.from({ length: 250 }, (_, i) => ({ eid: 'm' + i, t: new Date().toISOString(), type: 'open' }));
  assert.equal(e.post({ action: 'activity', studentId: 'S01', token: t, events: many }).saved, 200);
  e.setSetting('activity.enabled', false); assert.equal(e.post({ action: 'activity', studentId: 'S01', token: t, events: many }).saved, 0);
  assert.equal(e.api.calls.length, 0); // logging never calls the model
});
console.log(`${n} tests passed`);
