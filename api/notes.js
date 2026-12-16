// /api/notes  – the notes you write on the book pages, synced so they can be reviewed and cleared from outside the phone
//   POST { dev, notes:[{id,u,p,x,y,text}] } → saves this device's notes; answers { done:[ids] } (notes already handled: the app removes them)
//   GET                       → pending notes as JSON
//   GET ?text=1               → pending notes as plain text, one block per note (easy to read)
//   GET ?done=id1,id2         → marks those notes as handled (the app deletes them from the page next time it syncs)
const S = require('./_store');
const KEY = 'bep:notes', DONE = 'bep:notes:done';
const okId = x => /^[A-Za-z0-9_-]{1,40}$/.test(x || '');
const doneSet = async () => new Set(await S.redis('SMEMBERS', DONE) || []);

module.exports = async (req, res) => {
  res.setHeader('Cache-Control', 'no-store');
  if (!S.kvReady()) return res.status(503).json({ error: 'not set up' });
  try {
    if (req.method === 'POST') {
      const b = await S.body(req), dev = String(b.dev || '').replace(/[^A-Za-z0-9_-]/g, '').slice(0, 20);
      if (!dev || !Array.isArray(b.notes)) return res.status(400).json({ error: 'bad request' });
      const done = await doneSet();
      const notes = b.notes.filter(n => n && okId(n.id) && !done.has(n.id) && String(n.text || '').trim()).slice(0, 300)
        .map(n => ({ id: n.id, u: +n.u || 0, p: +n.p || 0, x: Math.round(+n.x || 0), y: Math.round(+n.y || 0), text: String(n.text).slice(0, 2000) }));
      if (notes.length) await S.redis('HSET', KEY, dev, JSON.stringify(notes)); else await S.redis('HDEL', KEY, dev);
      return res.status(200).json({ ok: true, done: [...done] });
    }
    if (req.method !== 'GET') return res.status(405).end();
    const q = new URL(req.url, 'https://x').searchParams;
    if (q.get('done')) {
      const ids = q.get('done').split(',').filter(okId).slice(0, 200);
      if (ids.length) await S.redis('SADD', DONE, ...ids);
      return res.status(200).json({ ok: true, done: ids });
    }
    const done = await doneSet(), a = await S.redis('HGETALL', KEY) || [], all = [];
    for (let i = 0; i < a.length; i += 2) { try { JSON.parse(a[i + 1]).forEach(n => { if (!done.has(n.id)) all.push(n); }); } catch {} }
    all.sort((x, y) => x.u - y.u || x.p - y.p || x.y - y.y);
    if (q.get('text')) {
      res.setHeader('Content-Type', 'text/plain; charset=utf-8');
      return res.status(200).send(all.length ? all.map(n => `[id ${n.id}] Unit ${n.u} · p. ${n.p} · (x${n.x}, y${n.y})\n${n.text}`).join('\n\n') : 'No pending notes.');
    }
    return res.status(200).json({ notes: all });
  } catch (e) { return res.status(500).json({ error: String(e.message || e) }); }
};
