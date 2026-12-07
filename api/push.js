// /api/push
//   GET                      → { ready, key }   (is the server set up? the public VAPID key)
//   POST { sub, time, tz, lastStudy, dues, streak }  → saves or updates this device's reminder
//   POST { test: true, sub } → sends a test notification now
//   DELETE { endpoint }      → turns the reminder off for this device
const S = require('./_store');
const { sendPush } = require('./_webpush');

module.exports = async (req, res) => {
  res.setHeader('Cache-Control', 'no-store');
  if (req.method === 'GET') return res.status(200).json({ ready: S.ready(), key: process.env.VAPID_PUBLIC_KEY || null });
  if (!S.ready()) return res.status(503).json({ error: 'not set up' });
  const b = await S.body(req);
  try {
    if (req.method === 'DELETE') { if (b.endpoint) await S.del(S.idOf(b.endpoint)); return res.status(200).json({ ok: true }); }
    if (req.method !== 'POST') return res.status(405).end();
    const sub = b.sub;
    if (!sub || !/^https:\/\//.test(sub.endpoint || '') || !sub.keys || !sub.keys.p256dh || !sub.keys.auth) return res.status(400).json({ error: 'bad subscription' });
    if (b.test) {
      const st = await sendPush(sub, { title: 'Business English in Practice', body: 'Reminders are on! See you at your study time. 🔥', url: './#words' });
      return res.status(st < 300 ? 200 : 502).json({ status: st });
    }
    const id = S.idOf(sub.endpoint);
    const time = /^\d{2}:\d{2}$/.test(b.time || '') ? b.time : '19:00';
    let tz = 'UTC'; try { new Intl.DateTimeFormat('en', { timeZone: b.tz }); tz = b.tz; } catch {}
    const old = (await S.getAll())[id] || {};
    await S.put(id, { sub: { endpoint: sub.endpoint, keys: { p256dh: sub.keys.p256dh, auth: sub.keys.auth } }, time, tz,
      lastStudy: String(b.lastStudy || ''), streak: +b.streak || 0,
      dues: Array.isArray(b.dues) ? b.dues.filter(Number.isFinite).slice(0, 400) : [],
      lastSent: old.lastSent || '', seen: Date.now() });
    return res.status(200).json({ ok: true });
  } catch (e) { return res.status(500).json({ error: String(e.message || e) }); }
};
