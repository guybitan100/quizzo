const test = require('node:test'), assert = require('node:assert/strict'), M = require('../public/memory.js');
test('זיכרון: בכל נושא 36 קלפים שונים לפחות, ולכל קלף תמונה משלו', () => {
  const fs = require('node:fs'), path = require('node:path'), dir = path.join(__dirname, '../public/memory'), crypto = require('node:crypto'); assert.equal(Object.keys(M.TOPICS).length, 6);
  for (const [k, t] of Object.entries(M.TOPICS)) {
    assert.ok(t.items.length >= 36, k); for (const f of ['id', 'name']) assert.equal(new Set(t.items.map(x => x[f])).size, t.items.length, k + f); assert.ok(t.items.every(x => /^[a-z-]+$/.test(x.id) && /^[א-ת' ]{2,17}$/.test(x.name)), k);
    const files = fs.readdirSync(path.join(dir, k)); assert.deepEqual(files.sort(), t.items.map(x => x.id + '.webp').sort(), k); assert.equal(new Set(files.map(f => crypto.createHash('sha1').update(fs.readFileSync(path.join(dir, k, f))).digest('hex'))).size, files.length, k);
    for (const x of t.items) assert.equal(M.art(`${t.icon} ${x.name}`), `memory/${k}/${x.id}.webp`);
  }
});
test('זיכרון: ניחוש נכון, טעות, פסילה ודילוג על מי שנפסל', () => {
  const s = M.start({ topic: 'animals', size: 6, max: 2, peek: 0, names: ['א', 'ב', 'ג'] }); assert.equal(s.cards.length, 6); assert.equal(s.phase, 'play');
  const right = () => s.cards.findIndex(c => c.id === s.target), wrong = () => s.cards.findIndex(c => !c.open && c.id !== s.target);
  const old = s.target; assert.equal(M.guess(s, right()).ok, true); assert.equal(M.guess(s, wrong()), null, 'באמצע היפוך לא סופרים'); M.settle(s); assert.equal(s.players[0].score, 1); assert.equal(s.turn, 1); assert.notEqual(s.target, old);
  assert.equal(M.guess(s, s.cards.findIndex(c => c.open)), null);
  const t = s.target; M.guess(s, wrong()); M.settle(s); assert.equal(s.target, t, 'אחרי טעות מחפשים אותה תמונה'); assert.equal(s.turn, 2); assert.equal(s.players[1].miss, 1);
  M.guess(s, right()); M.settle(s); M.guess(s, right()); M.settle(s); assert.equal(s.turn, 1); assert.equal(M.guess(s, wrong()).out, true); M.settle(s); assert.equal(s.turn, 2);
  M.guess(s, right()); M.settle(s); assert.equal(s.turn, 0, 'מדלגים על מי שנפסל');
});
test('זיכרון: סוף בניצחון, סוף כשכולם נפסלו, ודירוג', () => {
  const s = M.start({ topic: 'fruits', size: 12, peek: 0, extra: true, names: ['א', 'ב'] }); while (s.phase !== 'over') { M.guess(s, s.cards.findIndex(c => c.id === s.target)); M.settle(s); assert.equal(s.turn, 0, 'תור נוסף'); } assert.equal(s.won, true); assert.equal(M.rank(s)[0].name, 'א');
  const l = M.start({ size: 6, max: 1, peek: 5, names: ['א', 'ב'] }); assert.equal(l.phase, 'peek'); assert.equal(M.guess(l, 0), null); l.phase = 'play'; for (let i = 0; i < 2; i++) { M.guess(l, l.cards.findIndex(c => c.id !== l.target)); M.settle(l); } assert.equal(l.phase, 'over'); assert.equal(l.won, false);
  const r = M.rank({ players: [{ name: 'א', score: 2, miss: 3 }, { name: 'ב', score: 2, miss: 1 }, { name: 'ג', score: 2, miss: 1 }] }); assert.deepEqual(r.map(p => p.name + p.place), ['ב1', 'ג1', 'א3']);
});
test('זיכרון: הגדרות פגומות מהדפדפן, ורמה שאין לה מספיק תמונות', () => {
  for (const bad of [null, 5, 'x', { topic: '__proto__', size: 7, max: 99, peek: 3, names: 'x' }]) { const c = M.clean(bad); assert.equal(c.topic, 'animals'); assert.equal(c.size, 12); assert.equal(c.max, 3); assert.equal(c.peek, 10); assert.equal(c.names.length, 2); }
  for (const k of Object.keys(M.TOPICS)) assert.ok(M.fits(k, M.clean({ topic: k, size: 36 }).size)); assert.equal(M.clean({ names: Array(20).fill('א') }).names.length, 8);
  const s = M.start({ size: 6, peek: 0 }); for (let i = 0; i < 20; i++) { const t = s.target; M.draw(s); assert.notEqual(s.target, t); }
});
test('מה שונה, כיתות א עד ג: מאה חידות מאוירות לכל כיתה, וארבעה איורים שונים בכל חידה', () => {
  const art = require('../bank.json').filter(q => q.text.includes('🔎')), { leadMs } = require('../public/engine.js');
  for (const g of [1, 2, 3]) assert.equal(art.filter(q => q.grade === g).length, 100); assert.equal(art.length, 300);
  for (const q of art) { assert.equal(q.subject, 'odd'); const l = q.options.map(M.art); assert.ok(l.every(Boolean) && new Set(l).size === 4, q.text); assert.ok(q.explain.startsWith(q.options[q.correct].replace(/^\S+ /, '') + ': '), q.text); }
  for (const o of ['🐾 אין כזה', '🐶 כלב', 'כלב', '', '🐾']) assert.equal(M.art(o), ''); assert.equal(leadMs('איזה?', []), leadMs('איזה? 🔎 ' + Array(4).fill('א'.repeat(20)).join(', '), []), 'השמות לא מאריכים את ההמתנה');
});
