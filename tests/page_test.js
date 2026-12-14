// Page test in jsdom (npm install jsdom fake-indexeddb first). Loads site/index.html with the Apps Script mocked.
// Usage: node tests/page_test.js <teacherPIN>
const { JSDOM } = require('jsdom'), fs = require('fs'), path = require('path'), assert = require('assert'), crypto = require('crypto');
const SITE = path.resolve(__dirname, '..', 'site');
const sleep = ms => new Promise(r => setTimeout(r, ms));
const PIN = process.argv[2];
const FDB = require('fake-indexeddb');

async function open(cfgPatch, store = {}, now = '2026-12-12T10:00:00+05:00') {
  const html = fs.readFileSync(path.join(SITE, 'index.html'), 'utf8');
  const cfg = { ...JSON.parse(fs.readFileSync(path.join(SITE, 'config.json'), 'utf8')), ...cfgPatch };
  const calls = [];
  const dom = new JSDOM(html, { url: 'https://k1ona.github.io/dp28-history-practice/', runScripts: 'dangerously', pretendToBeVisual: true,
    beforeParse(w) {
      w.CSS = { escape: s => String(s).replace(/["\\|]/g, '\\$&') };
      const T = Date.parse(now); w.Date.now = () => T;
      Object.defineProperty(w, 'crypto', { value: { subtle: crypto.webcrypto.subtle } });
      w.TextEncoder = TextEncoder; w.indexedDB = new FDB.IDBFactory();
      for (const [k, v] of Object.entries(store)) w.localStorage.setItem('dp28:' + k, JSON.stringify(v));
      w.fetch = async (url, opts = {}) => {
        if (url === 'config.json') return { json: async () => cfg };
        const body = JSON.parse(opts.body); calls.push(body);
        if (body.action === 'login') return { json: async () => body.pin === '1234' ? { ok: true, studentId: 'S01', token: 'S01.1.abc', left: { today: 3, week: 10 } } : { ok: false, error: 'bad_credentials' } };
        if (body.action === 'activity') return { json: async () => ({ ok: true, saved: body.events.length }) };
        if (body.action === 'feedback') return { json: async () => ({ ok: true, feedback: { mark: 5, max: 6, band: '5–6', position: 'middle', summary: 'Good.', strengths: ['A'], improve: ['B'] }, left: { today: 2, week: 9 } }) };
      };
    } });
  await sleep(300);
  return { w: dom.window, doc: dom.window.document, calls };
}
const ANSWER = 'Source A shows that the refugees crossed the border in large numbers and lived in camps with little food, and Source B shows how the governments reacted to them over time.';
(async () => {
  // 1. No endpoint yet: offline self-marking only, sections follow the device date
  let { w, doc } = await open({ feedbackEndpoint: '' });
  assert.equal(doc.querySelectorAll('.timeline li').length, 35);
  w.location.hash = '#s-w17'; await sleep(100);
  assert.ok(doc.querySelector('[data-go="w17|0|q1"]').hidden, 'Get feedback hidden without endpoint');
  w.location.hash = '#s-w19'; await sleep(100);
  assert.match(doc.querySelector('#main p').textContent, /opens Fri 8 Jan 2027, 15:00/);
  console.log('ok offline: 35 sections, self-marking only, W19 locked until Fri 8 Jan 15:00');

  // 2. After the Friday unlock time, W19 opens on its own (device clock)
  ({ w, doc } = await open({ feedbackEndpoint: '' }, {}, '2027-01-08T15:01:00+05:00'));
  w.location.hash = '#s-w19'; await sleep(100);
  assert.ok(doc.querySelector('textarea'), 'W19 open after 15:00 Friday');
  console.log('ok W19 opens Fri 8 Jan 2027 15:00 Astana on the device clock');

  // 3. Endpoint set: sign in, get feedback, see what is left
  let c; ({ w, doc, calls: c } = await open({ feedbackEndpoint: 'https://script.google.com/macros/s/TEST/exec' }));
  assert.match(doc.querySelector('#main h2').textContent, /Welcome/, 'sign-in screen on first open');
  w.location.hash = '#s-w17'; await sleep(100);
  assert.ok(doc.getElementById('wf'), 'sections stay behind sign-in');
  doc.getElementById('wsid').value = 's01'; doc.getElementById('wpin').value = '9999';
  doc.getElementById('wf').dispatchEvent(new w.Event('submit', { cancelable: true })); await sleep(100);
  assert.match(doc.getElementById('werr').textContent, /not recognised/);
  doc.getElementById('wpin').value = '1234';
  doc.getElementById('wf').dispatchEvent(new w.Event('submit', { cancelable: true })); await sleep(150);
  assert.equal(doc.querySelectorAll('.timeline li').length, 35, 'home after sign-in');
  console.log('ok sign-in on first open (wrong PIN refused, then signed in)');
  w.location.hash = '#s-w17'; await sleep(100);
  doc.querySelector('textarea[data-k="w17|0|q1"]').value = ANSWER;
  assert.equal(doc.querySelector('[data-left]').textContent, 'Instant feedback left: 3 today, 10 this week');
  doc.querySelector('[data-go="w17|0|q1"]').click(); await sleep(150);
  const fb = doc.querySelector('[data-fb="w17|0|q1"]').textContent.replace(/\s+/g, ' ');
  assert.match(fb, /5\/6/); assert.match(fb, /Expected grade 6/); assert.match(fb, /AI marking system/);
  assert.equal(doc.querySelector('[data-left]').textContent, 'Instant feedback left: 2 today, 9 this week');
  const req = c.at(-1); assert.deepEqual(Object.keys(req.payload), ['k', 'text']); assert.equal(req.studentId, 'S01'); assert.equal(req.token, 'S01.1.abc');
  console.log('ok sign-in, instant feedback 5/6 grade 6, counter 2 today / 9 week, request carries only ID, token, key and text');

  // 4. Self-marking stays on the device
  doc.querySelector('[data-self="w17|0|q2"]').click(); await sleep(50);
  doc.querySelector('select[data-sm="w17|0|q2"]').value = '4'; doc.querySelector('[data-smsave="w17|0|q2"]').click(); await sleep(50);
  assert.match(doc.querySelector('.total').textContent.replace(/\s+/g, ' '), /9\/12/);
  console.log('ok self-marking and Paper 1 running total (9/12)');
  await sleep(5600);
  const sent = c.filter(x => x.action === 'activity').flatMap(x => x.events);
  const types = sent.map(e => e.type).sort().join(',');
  assert.equal(types, 'open,written,written');
  const wr = sent.filter(e => e.type === 'written');
  assert.deepEqual(wr.map(e => [e.sectionId, e.itemId, e.kind, e.score, e.draft]), [['w17', 'w17:0:q1', 'p1q1', 0.83, 1], ['w17', 'w17:0:q2', 'self-p1q2', 0.67, 1]]);
  assert.ok(wr.every(e => e.words > 20 || e.itemId.endsWith('q2')) && !JSON.stringify(sent).includes('refugees'), 'no answer text in the log');
  assert.ok(sent.every(e => e.eid && e.t) && c.filter(x => x.action === 'activity').every(x => x.app === 'dp28-history' && x.token === 'S01.1.abc'));
  console.log('ok practice log sent: open + 2 written events, scores and drafts, no answer text');

  // 5. Teacher preview by PIN
  ({ w, doc } = await open({ feedbackEndpoint: '' }));
  w.location.hash = '#account'; await sleep(100);
  doc.getElementById('tpin').value = '000000'; doc.getElementById('tf').dispatchEvent(new w.Event('submit', { cancelable: true })); await sleep(100);
  assert.equal(doc.getElementById('terr').textContent, 'Wrong PIN.');
  doc.getElementById('tpin').value = PIN; doc.getElementById('tf').dispatchEvent(new w.Event('submit', { cancelable: true })); await sleep(150);
  w.location.hash = '#s-w30'; await sleep(100);
  assert.ok(doc.querySelector('textarea'), 'teacher preview opens W30');
  console.log('ok teacher preview PIN opens locked sections');
  let c2; ({ w, doc, calls: c2 } = await open({ feedbackEndpoint: 'https://script.google.com/macros/s/TEST/exec' }, { preview: true }));
  assert.ok(!doc.getElementById('wf'), 'teacher preview skips the sign-in screen');
  w.location.hash = '#ia'; await sleep(100); doc.querySelector('[data-qz="0"]').click(); await sleep(5600);
  assert.equal(c2.filter(x => x.action === 'activity').length, 0, 'teacher preview is not logged');
  console.log('ok teacher preview: no sign-in screen, nothing logged');
  process.exit(0);
})().catch(e => { console.error('FAIL', e); process.exit(1); });
