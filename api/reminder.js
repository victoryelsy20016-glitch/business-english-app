// /api/reminder?t=19:30 → a daily calendar event (.ics) with an alert, for Apple Calendar, Outlook and others.
module.exports = (req, res) => {
  const q = new URL(req.url, 'https://x').searchParams;
  const t = /^\d{2}:\d{2}$/.test(q.get('t') || '') ? q.get('t') : '19:00';
  const [h, m] = t.split(':');
  const d = new Date(), day = `${d.getFullYear()}${String(d.getMonth() + 1).padStart(2, '0')}${String(d.getDate()).padStart(2, '0')}`;
  const stamp = new Date().toISOString().replace(/[-:]/g, '').replace(/\.\d+/, '');
  const url = 'https://' + (req.headers.host || 'business-english-app-movil.vercel.app') + '/#words';
  const ics = ['BEGIN:VCALENDAR', 'VERSION:2.0', 'PRODID:-//Business English in Practice//Reminder//EN', 'CALSCALE:GREGORIAN', 'METHOD:PUBLISH',
    'BEGIN:VEVENT', `UID:bep-reminder-${h}${m}@business-english-app`, `DTSTAMP:${stamp}`,
    `DTSTART:${day}T${h}${m}00`, 'DURATION:PT10M', 'RRULE:FREQ=DAILY',
    'SUMMARY:📚 Business English – 5 minutes', `DESCRIPTION:Review your words and keep your streak going: ${url}`, `URL:${url}`,
    'BEGIN:VALARM', 'ACTION:DISPLAY', 'DESCRIPTION:Time for your English!', 'TRIGGER:PT0M', 'END:VALARM',
    'END:VEVENT', 'END:VCALENDAR'].join('\r\n') + '\r\n';
  res.setHeader('Content-Type', 'text/calendar; charset=utf-8');
  res.setHeader('Content-Disposition', 'inline; filename="english-reminder.ics"');
  res.status(200).send(ics);
};
