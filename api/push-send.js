// /api/push-send — called every 15 minutes (GitHub Actions, .github/workflows/reminders.yml).
// Sends today's reminder to every device whose study time has come, if the student has not studied yet today.
// Safe to call any number of times: each device gets at most one reminder a day.
const S = require('./_store');
const { sendPush } = require('./_webpush');

// date "YYYY-MM-DD" and minutes since midnight in the student's own time zone
function localNow(tz){
  const p = Object.fromEntries(new Intl.DateTimeFormat('en-CA', { timeZone: tz, year: 'numeric', month: '2-digit', day: '2-digit', hour: '2-digit', minute: '2-digit', hourCycle: 'h23' })
    .formatToParts(new Date()).map(x => [x.type, x.value]));
  return { day: `${p.year}-${p.month}-${p.day}`, min: +p.hour * 60 + +p.minute };
}

function message(v){
  const due = (v.dues || []).filter(t => t <= Date.now()).length;
  const s = v.streak || 0;
  const title = s >= 2 ? `🔥 Keep your ${s}-day streak going!` : 'Time for your English! 📚';
  const body = due ? `You have ${due} word${due === 1 ? '' : 's'} to review. It only takes 5 minutes.`
    : s >= 2 ? 'Do one exercise or a few new words to keep your streak.' : 'A few minutes a day makes a big difference. Learn some new words today.';
  return { title, body, url: './#words', badge: due };
}

module.exports = async (req, res) => {
  res.setHeader('Cache-Control', 'no-store');
  if (!S.ready()) return res.status(503).json({ error: 'not set up' });
  const all = await S.getAll(); let sent = 0, gone = 0, skipped = 0;
  for (const [id, v] of Object.entries(all)) {
    try {
      const now = localNow(v.tz || 'UTC'); const [h, m] = (v.time || '19:00').split(':').map(Number);
      const late = now.min - (h * 60 + m);
      // only in the 3 hours after the chosen time, once a day, and not if the student already studied today
      if (late < 0 || late > 180 || v.lastSent === now.day || v.lastStudy === now.day) { skipped++; continue; }
      if (Date.now() - (v.seen || 0) > 60 * 864e5) { await S.del(id); gone++; continue; }   // app not opened for 60 days
      const st = await sendPush(v.sub, message(v));
      if (st === 404 || st === 410) { await S.del(id); gone++; continue; }
      if (st < 300) { v.lastSent = now.day; await S.put(id, v); sent++; }
    } catch (e) { skipped++; }
  }
  return res.status(200).json({ sent, gone, skipped, devices: Object.keys(all).length });
};
