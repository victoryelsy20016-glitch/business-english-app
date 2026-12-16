// Tiny Redis client for Upstash (Vercel Marketplace → Upstash Redis). Uses the REST API, so no packages are needed.
const URL_ = () => process.env.KV_REST_API_URL || process.env.UPSTASH_REDIS_REST_URL;
const TOKEN = () => process.env.KV_REST_API_TOKEN || process.env.UPSTASH_REDIS_REST_TOKEN;
const kvReady = () => !!(URL_() && TOKEN());
const ready = () => !!(URL_() && TOKEN() && process.env.VAPID_PUBLIC_KEY && process.env.VAPID_PRIVATE_KEY);

async function redis(...cmd){
  const r = await fetch(URL_(), { method: 'POST', headers: { Authorization: 'Bearer ' + TOKEN(), 'Content-Type': 'application/json' }, body: JSON.stringify(cmd) });
  const j = await r.json(); if (j.error) throw new Error(j.error); return j.result;
}
const KEY = 'bep:subs';
const idOf = endpoint => require('crypto').createHash('sha256').update(endpoint).digest('hex').slice(0, 32);
const getAll = async () => { const a = await redis('HGETALL', KEY) || []; const o = {}; for (let i = 0; i < a.length; i += 2) { try { o[a[i]] = JSON.parse(a[i + 1]); } catch {} } return o; };
const put = (id, v) => redis('HSET', KEY, id, JSON.stringify(v));
const del = id => redis('HDEL', KEY, id);

// reads a JSON body whether or not Vercel has already parsed it
async function body(req){
  if (req.body && typeof req.body === 'object') return req.body;
  if (typeof req.body === 'string') { try { return JSON.parse(req.body); } catch { return {}; } }
  let s = ''; for await (const c of req) s += c; try { return JSON.parse(s || '{}'); } catch { return {}; }
}

module.exports = { kvReady, ready, redis, getAll, put, del, idOf, body };
