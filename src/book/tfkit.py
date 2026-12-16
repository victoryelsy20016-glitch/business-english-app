"""True / false answer rows, same layout as Units 2–3: number + sentence on the left, T / F boxes on one right edge,
every row as tall as the tallest one (grid 1fr rows, so the boxes sit at exact intervals). Used by the T/F exercises of Units 4–12.
The few CSS rules travel with the rows (inline <style>), so no unit needs its own block."""
CSS = ('<style>.trows{display:grid;grid-auto-rows:minmax(11.6mm,1fr)}.trow{display:flex;align-items:center;gap:.8mm}.trow .tx{flex:1;padding-right:3mm;display:flex;gap:.8mm}'
       '.trow .tx>span:first-child{flex:0 0 5.6mm;text-align:left}'
       '.tf{flex:0 0 auto;display:flex;gap:1.4mm;align-items:center;font:700 10px Montserrat;color:#5d6b7e;padding-top:.5mm}'
       '.tf i{display:inline-block;width:3.6mm;height:3.6mm;border:1.2px solid #6b7686;background:#fff;border-radius:.6mm}</style>')
TF = '<span class="tf"><i></i>T <i></i>F</span>'

def lrows(items):
    return CSS + '<div class="trows" style="margin-top:2mm;font-size:12.9px;line-height:1.4">' + ''.join(
        f'<div class="trow"><span class="tx"><span>{i + 1}.</span><span>{t}</span></span>{TF}</div>' for i, t in enumerate(items)) + '</div>'
