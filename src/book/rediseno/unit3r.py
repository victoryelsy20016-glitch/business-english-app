"""REDISEÑO (prueba, sin publicar; pp. 28-37) · copia de unit3.py con el aspecto de r1kit.py.
Unit 3 · Company & Roles (pp. 28–37), rebuilt in HTML so the pages stay sharp at any zoom.
Photos: src/book/img/u3-*.jpg (cut from the original pages with crops13.py)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ukit import *
import r1kit
from r1kit import box, RUnit, SI
r1kit.SECOF.update({28: 'open', 29: 'open', 30: 'voc', 31: 'gra', 32: 'rea', 33: 'spk', 34: 'con', 35: 'wri', 36: 'tsk', 37: 'nut'})

UN = RUnit(3, 'Company & Roles', 28)
import re
# same page rules as Unit 2: audio chip inline (every number on one left edge), equal answer rows, writing tables in the "wr" style
RKX = ' style="text-align:center;font-weight:700;line-height:5.6mm;background:#fff7dc"'
LOCAL_CSS = """<style>
.ex.au{margin-left:0}
.ex .q .ach{display:inline-flex;align-items:center;gap:.8mm;vertical-align:.2mm;margin-right:1.8mm;padding:.1mm 1.6mm .1mm 1mm;border-radius:1.2mm;background:#fdf1dc;color:#c0812a;font:800 9.4px/1.5 Montserrat}
.ex .q .ach svg{width:3.6mm;height:3.6mm;display:inline-block;margin:0}
.meta{margin-left:0}.sp{word-spacing:1.2mm}
.rk{display:inline-block;width:9mm;height:6mm;border:1px solid #6b7686;border-radius:1mm;vertical-align:middle;margin-right:1.6mm;background:#fff}.rk.s{width:7mm}
.abc{display:grid;gap:.8mm 5mm;margin-top:2mm;font-size:12.9px;line-height:1.4}
.abc>div{display:flex;gap:1.4mm}.abc .ol{flex:0 0 5mm;text-align:right}
.arow{display:flex;align-items:flex-start;gap:.8mm;margin-bottom:2.4mm}
.arow.u3{min-height:14.6mm}.arow.u{min-height:11.6mm;align-items:center;margin-bottom:0}.arow .no{flex:0 0 5.6mm;text-align:right}.arow .tx{flex:1;padding-right:3mm}
.lbox{flex:0 0 7mm;height:6mm;border:1.2px solid #6b7686;border-radius:1mm;background:#fff;display:inline-flex;align-items:center;justify-content:center;font:700 12px Montserrat;color:#16202e}
.lbox.x{background:#e4f3ef}
.tf{flex:0 0 auto;display:flex;gap:1.4mm;align-items:center;font:700 10px Montserrat;color:#5d6b7e;padding-top:.5mm}
.tf i{display:inline-block;width:3.6mm;height:3.6mm;border:1.2px solid #6b7686;background:#fff;border-radius:.6mm}
.errs .x::before{content:"✗ ";display:inline-block;text-decoration:none}
.errs .ok::before{content:"✓ ";display:inline-block}
.model small{font:700 9.4px/1 Montserrat;letter-spacing:.18em;color:#7b8796;text-transform:uppercase;font-style:normal;margin-right:1.8mm}
.ckey{display:grid;grid-template-columns:repeat(3,1fr);gap:1.8mm 2mm;margin-top:2.6mm;font-size:11.4px}
.ckey div{display:grid;grid-template-columns:4.4mm 7mm 4mm auto;column-gap:1.3mm;align-items:center;justify-content:start}.ckey .rk{margin:0}.ckey .sw{display:inline-block;width:4mm;height:4mm;border-radius:.8mm;border:1px solid rgba(0,0,0,.08)}
.pg{display:flex;gap:2mm;margin-bottom:1.6mm}.pg b{flex:0 0 17mm}
.otile{min-height:12.4mm;display:flex;gap:2mm;align-items:center;border:1.2px solid #dde3ea;border-radius:1.6mm;padding:1.6mm 2.2mm;line-height:1.35}
.ord{display:grid;gap:2mm 5mm;margin-top:2.4mm;font-size:12.6px}.ord>div{display:flex;gap:2mm;align-items:center;min-height:9mm}
table.t.wr.free td:first-child,table.t.wr.free tr:nth-child(even) td:first-child{background:#fff;font-weight:400}
table.t.wr td.exc{background:#e4f3ef!important;font-weight:600}
.blank.f{text-align:center;font-weight:700;color:#16202e;height:auto;line-height:1.2;vertical-align:baseline}
.wbox s{text-decoration:line-through;text-decoration-thickness:.35mm;color:#8a96a6}
table.t:not(.wr) td+td,table.t:not(.wr) th+th{border-left:1px solid #d5dde6}
table.t:not(.wr) th+th{border-left-color:rgba(255,255,255,.55)}
.tf i.on{background:#e4f3ef;position:relative}.tf i.on::after{content:"✓";position:absolute;left:.3mm;top:-1.2mm;font:800 10px Inter;color:#16202e}
.exl{font:700 9.4px/1 Montserrat;letter-spacing:.18em;color:#7b8796;text-transform:uppercase;font-style:normal}
</style>"""

def fx(h):
    """Typography: an ellipsis or a middle dot never starts a line."""
    return h.replace(' …', '&nbsp;…').replace(' ·', '&nbsp;·')

_ex = ex
def ex(*a, **k):
    h = _ex(*a, **k)
    m = re.search(r'<div class="hp">(.*?)</div>', h)
    if m:   # audio chip goes inline, so every number sits on the same left edge
        h = h.replace(m.group(0), '', 1).replace('<div class="q">', '<div class="q"><span class="ach">' + m.group(1) + '</span>', 1)
    return h.replace('<span class="meta">', '<span class="sp"> </span><span class="meta">')

def gl(t, mm=20):
    a, b = t.rsplit(' ', 1)
    return f'{a} <span style="white-space:nowrap">{b}&nbsp;{bl(mm)}</span>'
def fb(t, mm=24): return f'<span class="blank f" style="width:{mm}mm">{t}</span>'
def bl(mm): return f'<span class="blank" style="width:{mm}mm"></span>'
def gn(n, mm=24): return f'<span style="white-space:nowrap">({n})&nbsp;{bl(mm)}</span>'
def abc(items, cols=1, labels=None):
    lab = labels or [f'{chr(97 + i)})' for i in range(len(items))]
    return f'<div class="abc" style="grid-template-columns:repeat({cols},1fr)">' + ''.join(f'<div><span class="ol">{l}</span><span>{t}</span></div>' for l, t in zip(lab, items)) + '</div>'
TF = '<span class="tf"><i></i>T <i></i>F</span>'
def lrows(items, box, cls='u u3'):
    return '<div style="margin-top:2mm;font-size:12.9px;line-height:1.4">' + ''.join(
        f'<div class="arow {cls}"><span class="tx" style="display:flex;gap:.8mm"><span style="flex:0 0 5.6mm;text-align:left">{i + 1}.</span><span>{t}</span></span>{box}</div>' for i, t in enumerate(items)) + '</div>'
EX = '<span class="exl">EX</span>'
from tfkit import CSS as TFCSS
def lrows_ex(first, items):
    """True / false rows with a worked example first (EX, T or F ticked); the rest numbered from 1."""
    t, ok = first
    tf_ex = '<span class="tf"><i class="on"></i>T <i></i>F</span>' if ok else '<span class="tf"><i></i>T <i class="on"></i>F</span>'
    rows = f'<div class="trow"><span class="tx"><span class="exl" style="padding-top:.6mm">EX</span><span>{t}</span></span>{tf_ex}</div>'
    rows += ''.join(f'<div class="trow"><span class="tx"><span>{i + 1}.</span><span>{x}</span></span><span class="tf"><i></i>T <i></i>F</span></div>' for i, x in enumerate(items))
    return TFCSS + '<div class="trows" style="margin-top:2mm;font-size:12.9px;line-height:1.4">' + rows + '</div>'
EXL = EX
def model(t): return f'<div class="model"><small>EX</small>{t}</div>'
def pg(fn):
    return lambda: LOCAL_CSS + fx(fn())

FOTO = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'foto')
def hero(name, y=0, h=138):
    return f'<div class="hero" style="height:{h}mm!important"><img src="file://{FOTO}/{name}.jpg" style="top:{y}mm"><i></i></div>'
OC = """<style>.glance{position:absolute;left:15mm;top:147mm;width:180mm;box-sizing:border-box;border:1px solid #c3cedc;border-radius:2mm;background:#fff;overflow:hidden}
.glance .gh{background:#eef3fa;border-bottom:1px solid #d5dde7;padding:1.9mm 4.4mm;font:700 11.4px Inter;color:#14233b}
.glance .gg{display:grid;grid-template-columns:.8fr 1.35fr 1.15fr;gap:2mm 5mm;padding:2.8mm 4.4mm 3mm;font-size:12.6px;line-height:1.4}.glance .gg b{display:block;font-size:10.8px;color:#5d6b7e;font-weight:600}
.pers{position:absolute;width:42mm;height:44mm;border:1px solid #c3cedc;border-radius:2mm;background:#fff}.pers .im{height:36mm;border-radius:1.7mm 1.7mm 0 0;overflow:hidden}.pers .im img{width:100%;height:100%;object-fit:cover;display:block}
.pers .nm{font:700 12.4px/7.6mm Inter;text-align:center;color:#14233b}.pers .tg{position:absolute;left:-2mm;top:-2.4mm;width:6.6mm;height:6.6mm;border-radius:1.4mm;background:#14233b;color:#fff;font:700 12.4px/6.6mm Inter;text-align:center}</style>"""

def p28():
    fact = ''.join(f'<div><b>{a}</b>{b}</div>' for a, b in [('Founded', '2018'), ('Head office', 'São Paulo, Brazil'), ('Employees', '240'),
        ('Sold in', '3,000 shops in Brazil'), ('Products', 'plant-based snack bars and crackers'), ('Next step', 'launch in South Korea')])
    body = f"""{OC}{hero('u3-patio', -29)}
<div class="opu">UNIT</div><div class="opn">3</div><div class="opv"></div>
<div class="opk2">Company &amp; Roles</div>
<div class="opt2">Who does what?</div>
<div class="glance"><div class="gh">Verdeo Snacks · at a glance</div><div class="gg">{fact}</div></div>
<div class="lower l18" style="top:190mm">
{ex(1, 'Look at the photo. Would you like to work here? Explain why / why not.', 'p', 3, sub='a')}
{ex(1, 'Read the fact box above. Then answer the questions.', 'i', 3, sub='b', hs='u3a1b', body=abc(['When was the company founded? <b>In 2018.</b>', 'How many people work there?', 'What does it make?', 'What is the company planning?'], 1, [EX, '1.', '2.', '3.']))}
{ex(1, 'Tell your partner about a company you know: where it is based, what it does and how many people work there.', 'p', 4, sub='c')}
</div>"""
    return UN.P(28, '', body, dark=True)

def p29():
    def ph(tag, l, slot, name):
        return f'<div class="pers" style="left:{l}mm;top:147mm"><div class="im">{photo(slot, name, "", style="width:100%;height:100%")}</div><div class="nm">{name}</div><span class="tg">{tag}</span></div>'
    body = f"""{OC}{hero('u3-mercado', -12)}
<div class="goals"><div class="gk">In this unit</div><ul>
<li><i style="background:#1f86c9"></i>describing a company</li><li><i style="background:#2b4c7e"></i>explaining departments and roles</li>
<li><i style="background:#1e5cab"></i>talking about current projects</li><li><i style="background:#dd6a2a"></i>giving a company tour</li>
<li><i style="background:#e0a019"></i>describing processes</li></ul></div>
{ph('A', 15, 'u3-ana', 'Ana Ribeiro')}{ph('B', 61, 'u3-rafael', 'Rafael Costa')}{ph('C', 107, 'u3-helena', 'Helena Duarte')}{ph('D', 153, 'u3-diego', 'Diego Alves')}
<div class="lower" style="top:199mm">
{lex(ex(2, 'Four Verdeo employees talk about their jobs. Listen and complete the table below.', 'i', 6, sub='a', audio='3.1', body=table(['', 'Usual responsibilities', 'Current project'], [
    [EXL + '&nbsp; A Ana', 'checks the production lines', 'testing a new line for protein bars'], ['B Rafael', '', ''], ['C Helena', '', ''], ['D Diego', '', '']], 't mt wr', ['16%', '42%', '42%']).replace('<tr><td>' + EXL, '<tr class="exr"><td>' + EXL, 1)), 'u3L2a')}
{ex(2, 'Which job would you like to do? Which wouldn\'t you like to do? And why?', 'p', 3, sub='b')}
</div>"""
    return UN.P(29, '', body, dark=True)

ORG = '''<div style="font:700 10.4px Montserrat;letter-spacing:.24em;color:#2b4c7e;margin:1mm 0 2mm">VERDEO SNACKS · ORGANISATION CHART</div>
<div style="position:relative;height:52mm;font-size:10.4px;line-height:1.3">
<div style="position:absolute;left:31mm;top:0;width:24mm;background:#13223a;color:#fff;border-radius:1.4mm;padding:1.2mm;text-align:center"><b style="font-family:Montserrat">Marina Lopes</b><br>CEO</div>
<div style="position:absolute;left:43mm;top:9.4mm;width:0;height:2.6mm;border-left:1px solid #9aa6b4"></div>
<div style="position:absolute;left:10.5mm;right:10.5mm;top:12mm;border-top:1px solid #9aa6b4"></div>
{cols}</div>'''

def org():
    depts = [('Operations', 'Director', '#2b4c7e', ['Production', 'Logistics', 'Quality']), ('Commercial', 'Director', '#1f86c9', ['Sales', 'Marketing<br><i>Leo Martins</i>', 'Customer Service']),
             ('Finance', 'Director', '#c98a1b', ['Accounts', 'IT']), ('HR', 'Manager', '#5d7390', ['Recruitment', 'Training'])]
    cols = ''
    for i, (n, r, c, subs) in enumerate(depts):
        x = i * 21.6
        cols += (f'<div style="position:absolute;left:{x + 10.5}mm;top:12mm;height:2mm;border-left:1px solid #9aa6b4"></div>'
                 f'<div style="position:absolute;left:{x}mm;top:14mm;width:20.4mm;background:{c};color:#fff;border-radius:1.4mm;padding:1mm;text-align:center"><b style="font-family:Montserrat">{n}</b><br>{r}</div>'
                 + ''.join(f'<div style="position:absolute;left:{x}mm;top:{23.6 + j * 7.6 + (1.8 if len(subs) == 3 and n == "Commercial" and j == 2 else 0)}mm;width:20.4mm;min-height:6.2mm;border:1px solid #cfd6df;border-radius:1.2mm;padding:.8mm;text-align:center;background:#fff">{s}</div>' for j, s in enumerate(subs)))
    return ORG.replace('{cols}', cols)

def p30():
    rows = [('Finance', 'deals with budgets, invoices and payments'), ('Human Resources (HR)', 'is responsible for recruitment, training and pay'), ('Sales', 'sells products to customers and shops'),
            ('Marketing', 'promotes the brand and plans campaigns'), ('Production', 'makes the products'), ('Logistics', 'organises storage, transport and deliveries'),
            ('Research &amp; Development (R&amp;D)', 'creates and tests new products'), ('IT', 'looks after computers, networks and software'),
            ('Customer Service', 'answers questions and deals with complaints'), ('Quality', 'checks that products meet the standards')]
    tr = ''.join(f'<tr><td class="k">{a}</td><td>{b}</td></tr>' for a, b in rows)
    left = [f'<table class="t vt" style="margin-bottom:4mm"><colgroup><col style="width:42%"><col></colgroup><tr><th>Department</th><th>What it does</th></tr>{tr}</table>',
            ex(3, 'Look at the table above. Which department would you contact if …', 'i', 4, hs='u3a3', body=abc(['a customer says a product tastes strange? ' + fb('Quality', 22)] + [gl(t, 22) for t in ["your laptop doesn't work?", 'you want to apply for a job?',
                "you haven't been paid for an invoice?", "a delivery hasn't arrived?"]], 1, [EX, '1.', '2.', '3.', '4.'])),
            box('cul', 'Business culture · Hierarchy and titles', '<p>In some companies, everyone uses first names and the CEO sits in the open-plan office. In others, titles like <i>Director</i> or <i>Dr</i> are important, and you wait to be invited to use a first name. Is your workplace (or university) flat or hierarchical? How do you show respect to a senior manager?</p>')]
    right = [org(),
             ex(4, 'Complete the sentences with the correct form of the verbs in the box below. Use the organisation chart above.', 'i', 5, hs='u3a4', body='<div class="wbox">look&nbsp;after · be&nbsp;based&nbsp;in · <s>report&nbsp;to</s> · be&nbsp;responsible&nbsp;for · work&nbsp;closely&nbsp;with · be&nbsp;in&nbsp;charge&nbsp;of</div>' + abc([
                 'Leo ' + fb('reports to', 19) + ' the Commercial Director.', f'The Operations Director {bl(28)} production, logistics and quality.', f"The IT team {bl(19)} the company's computers and software.",
                 f'Marketing {bl(19)} Sales on new campaigns.', f'The head office {bl(19)} São Paulo.', f'The HR Manager {bl(28)} recruitment and training.'], 1, [EX, '1.', '2.', '3.', '4.', '5.'])),
             box('str', 'Strategy · Using an organisation chart', "<p>Before a meeting or a visit, look at the company's organisation chart (or org chart). It shows who reports to whom and who makes decisions. Then you know who to ask, who to copy in – and how formal to be.</p>"),
             ex(5, 'Draw a simple organisation chart of your company, school or university. Explain it to a partner.', 'ip', 6, body=model('I work in the … department. I report to … We work closely with …'))]
    body = f'''<style>table.t.pt th{{padding:1.4mm .8mm;text-align:center;white-space:nowrap}}table.t.vt td{{padding:1.05mm 2mm}}table.t.vt th{{padding:1.4mm 2mm}}.p-voc .ex{{margin-bottom:3.2mm}}.p-voc .ex:last-child{{margin-bottom:0}}.p-voc .fly{{margin-bottom:3mm!important}}.p-voc .col:last-child .abc{{font-size:12.4px;line-height:1.36}}.p-voc .wbox{{font-size:11.6px!important;padding:2mm 3mm!important}}</style>
<div class="kick">Vocabulary</div><h1>Departments and roles</h1>
<div class="cols"><div class="col" style="flex:0 0 48%">{''.join(left)}</div><div class="col">{''.join(right)}</div></div>'''
    return UN.P(30, 'departments and roles', body)

def p31():
    left = [ex(6, 'Read the sentences from track 3.1 (page&nbsp;29, exercise&nbsp;2a). Then answer the questions.', 'ip', 6, hs='u3a6', body=table(['Present Simple', 'Present Continuous'], [
                ['I <b>manage</b> a team of twelve.', "We<b>'re testing</b> a new line for protein bars."], ['I <b>prepare</b> invoices.', "This month I<b>'m helping</b> with the budget."],
                ['I usually <b>interview</b> candidates.', "Right now we<b>'re hiring</b> twenty people."], ['I <b>deal with</b> the shipping companies.', "Currently, I<b>'m planning</b> our first exports."]], 't mt vt', ['46%', '54%'])
                + ol(['Which column describes routines and permanent situations?', 'Which column describes temporary situations and current projects?', 'Find the time expressions. Which tense do they go with?'], 'li tight')),
            ex(7, 'Underline the correct option in each sentence.', 'i', 5, hs='u3a7', body=abc(['Diego (<b><u>organises</u></b> / is&nbsp;organising) deliveries to supermarkets every day.', 'This week he (meets / is&nbsp;meeting) Tom Clarke from Nordhaven Shipping.',
                'Verdeo (is&nbsp;making / makes) plant-based snacks.', 'At the moment, the company (is&nbsp;growing / grows) very fast.', "Leo (doesn't&nbsp;usually&nbsp;travel / isn't&nbsp;usually&nbsp;travelling) to Asia.",
                'I (know / am&nbsp;knowing) the Finance Director quite well.', "Sorry, Helena can't talk now. She (interviews / is&nbsp;interviewing) a candidate."], 1, [EX, '1.', '2.', '3.', '4.', '5.', '6.']) + f'<div class="app">{ICONS["phone"]}Interactive version in the app</div>'),
            ex(8, 'Tell your partner about your job or studies: two things you usually do and two things you are doing at the moment.', 'p', 5,
               body=model("I usually work from home on Fridays, but this month I'm going to the office every day because …"))]
    right = [box('gr', 'Check the rules', '<p><b>Present Simple</b> for routines, facts and permanent situations.<br><i>She <b>works</b> in HR. We <b>make</b> snacks.</i><br><span class="sm">usually · always · every day · normally · often</span></p><hr>'
                 "<p><b>Present Continuous</b> (<i>am/is/are + -ing</i>) for things happening now, temporary situations and current projects.<br><i>I<b>'m working</b> on the Asia launch this month.</i><br><span class=\"sm\">now · at the moment · currently · this week/month/year · right now</span></p><hr>"
                 "<p><b>State verbs</b> are not usually used in the continuous: <i>know, need, want, like, belong, own, depend, mean</i>.<br><i>I <b>need</b> the report.</i> ✗ <i>I'm needing …</i></p>"),
             box('tip', 'Trends', '<p>Use the Present Continuous to talk about changes that are happening now:<br><i>More and more companies <b>are offering</b> hybrid work.<br>Our sales <b>are growing</b> in the north.</i></p>'),
             box('tip', 'Common errors at B1+', '<div class="errs"><span class="x">I\'m working here since 2020.</span><span class="ok">I\'ve worked here since 2020.</span>'
                 '<span class="x">She is work in Finance.</span><span class="ok">She works in Finance.</span><span class="x">We are needing more staff.</span><span class="ok">We need more staff.</span>'
                 '<span class="x">Currently I work on a new project.</span><span class="ok">… I\'m working on …</span></div>')]
    return '<style>table.t.vt td{padding:1.2mm 2mm}</style>' + UN.two(31, 'talking about current projects', 'Language focus · Grammar', 'Usually or at the moment?', left, right)

def p32():
    text = UN.reading_text('Text 3.1 · From the Verdeo website', 'From farm to lunchbox: how a Verdeo bar is made', [
        'Every Verdeo bar starts its life on a small family farm. Our oats, nuts and dried fruit are bought directly from forty farmers in Minas Gerais and Paraná, who are paid a fair price every season.',
        'When the ingredients arrive at our factory in São Paulo, they are cleaned and checked in our quality lab. Nothing is used until it has passed the tests. Next, the ingredients are weighed and mixed with natural sweeteners such as dates and agave syrup. We never add sugar or artificial colours.',
        "The mixture is pressed into bars and baked for twelve minutes at a low temperature. After the bars have cooled, they are cut, packed and labelled by machines – but every batch is tasted by a member of our team before it leaves the factory. 'It's the best part of the job,' says production supervisor Ana Ribeiro.",
        'Finally, the boxes are stored in our warehouse and delivered to more than 3,000 shops across Brazil. Later this year, some of them will travel even further – to Korea.'], letters=False)
    steps = ['bars are baked', 'ingredients are bought', 'boxes are delivered', 'bars are packed', 'ingredients are checked', 'mixture is pressed']
    left = ['<style>.p-rea .text{margin-bottom:4.4mm!important}</style>' + text.replace('<div class="text">', '<div class="text" style="margin-bottom:4mm">'),
            ex(9, 'Read the text. Put the steps in the correct order (1–6).', 'i', 4, hs='u3a9', body='<div class="ord" style="grid-template-columns:repeat(2,1fr)">'
               + ''.join(f'<div class="otile">{EXL if s == "ingredients are bought" else ""}<span class="lbox{" x" if s == "ingredients are bought" else ""}">{"1" if s == "ingredients are bought" else ""}</span><span>{s}</span></div>' for s in steps) + '</div>')]
    right = [ex(10, 'Answer the questions.', 'i', 4, hs='u3a10', body=abc(['Where do the ingredients come from? <b>From forty farmers in Minas Gerais and Paraná.</b>', 'What happens in the quality lab?', 'What does Verdeo never add?', 'Who tastes the bars?'], 1, [EX, '1.', '2.', '3.'])),
             box('gr', 'The passive (present)', '<p><b>am / is / are + past participle</b><br><i>The bars <b>are packed</b> by machines.<br>Nothing <b>is used</b> until it has passed the tests.</i></p><p class="sm">Use the passive when the action or process is more important than who does it. Use <i>by</i> to say who does it.</p>'),
             ex(11, 'Underline all the passive verbs in the text. Then make sentences about a process you know (e.g. how coffee is made, how a new employee is hired, how an order is processed).', 'ip', 7,
                body=model('First, the job is advertised online. Then the CVs are checked by HR …'))]
    return UN.two(32, 'describing processes', 'Reading · Grammar', "How it's made", left, right)

def stress(p):
    return ''.join(f'<span style="display:inline-block;width:{2.6 if c == "O" else 1.6}mm;height:{2.6 if c == "O" else 1.6}mm;border-radius:50%;background:#fff;margin:0 .35mm;vertical-align:middle"></span>' for c in p)

def p33():
    ul = table(['', 'Useful expressions'], [
        ['Welcoming', 'Welcome to … · Let me show you around. · Is this your first visit?'], ['Showing the way', 'This way, please. · Follow me. · On your left / right you can see … · Mind the step!'],
        ['Explaining', 'This is where we … · This team is responsible for … · The bars are tested here.'], ['Introducing people', "I'd like you to meet … · This is Ana. She's in charge of … · Ana, this is Tom."],
        ['Asking questions', 'How many people work here? · What exactly does this team do? · Is it always this busy?'], ['Finishing', "That's the end of the tour. · Do you have any questions? · I hope you enjoyed it."]], 't keycol vt', ['24%', '76%'])
    tour = (f'<div style="font-size:12.6px;line-height:1.75;margin-top:1mm">Welcome to Verdeo! Let me show you <span style="white-space:nowrap">{EXL}&nbsp;{fb('around', 24)}</span>. This {gn(1)}, please. On your {gn(2)} you can see our marketing team. '
            f'This is {gn(3)} we plan all our campaigns. And I\'d like you to {gn(4)} Helena. She\'s {gn(5)} recruitment. … That\'s the end of the tour. Do you have any {gn(6)}?</div>')
    left = [ex(12, 'Complete the tour with words from the box below.', 'i', 5, hs='u3a12', body='<div class="wbox">questions · where · <s>around</s> · in charge of · left · meet · way</div>' + tour),
            ex(13, 'Act out the tour with a partner. Student A is the guide, Student B is the visitor and asks two questions.', 'p', 4)]
    jobs = ['manager', 'director', 'accountant', 'engineer', 'analyst', 'assistant', 'supervisor', 'receptionist']
    right = [lex(ex(14, 'Word stress in job titles. Listen and mark the stressed syllable.', 'i', 4, audio='3.2', body='<div style="margin-top:2mm">' + ''.join(f'<span class="chip" style="font-size:11.8px;padding:1.2mm 2.6mm">{("<b style=\"color:#16202e\"><u style=\"text-decoration-thickness:.35mm;text-underline-offset:.6mm\">man</u></b>ager" if j == "manager" else j)}</span>' for j in jobs) + '</div>'), 'u3L14'),
             lex(ex(15, 'Write the job titles in the correct column. Then listen again and repeat.', 'i', 4, audio='3.2b',
                    body=table([stress(p) for p in ['Ooo', 'oOo', 'ooO', 'Oooo', 'oOoo']], [['manager', '', '', '', ''], [''] * 5, [''] * 5], 't mt pt wr free', ['20%'] * 5).replace('<td>manager</td>', '<td class="exc">manager</td>')), 'u3L15'),
             box('tip', 'Tip', '<p>Words ending in <b>-ee</b> and <b>-eer</b> are stressed on the end: <i>employEE, engiNEER</i>. Words ending in <b>-ion</b> are stressed just before it, and the stress stays there when we add <b>-ist</b>: <i>reCEPtion → reCEPtionist</i>.</p>')]
    body = f'''<style>table.t.vt td{{padding:1mm 2mm;font-size:11.3px}}table.t.vt th{{padding:1.4mm 2mm}}table.t.pt th{{padding:1.4mm .8mm;text-align:center;white-space:nowrap}}</style>
<div class="kick">Functional language · Pronunciation</div><h1>Showing visitors around</h1>
{box('ul', 'Useful language · A company tour', ul, style='padding-bottom:2mm')}
<div class="cols"><div class="col">{''.join(left)}</div><div class="col">{''.join(right)}</div></div>'''
    return UN.P(33, 'giving a company tour', body)

def p34():
    left = [ex(16, 'Look at the photo. What do you think Hana and Tom want to see at Verdeo? What questions will they ask?', 'p', 3),
            ex(17, 'Listen to the episode and number the places in the order they visit them (1&nbsp;=&nbsp;first, 4&nbsp;=&nbsp;last).', 'i', 4, audio='3.3', hs='u3a20',
               body='<div class="ord" style="grid-template-columns:1fr;gap:1.4mm">' + ''.join(f'<div><span class="{"exl" if i == 0 else ""}" style="flex:0 0 5mm;text-align:right">{"EX" if i == 0 else f"{i}."}</span><span class="lbox{" x" if i == 0 else ""}">{"3" if i == 0 else ""}</span><span>{p}</span></div>'
                   for i, p in enumerate(['the canteen', 'the lab', 'the warehouse', 'the marketing area'])) + '</div>'),
            ex(18, 'Listen again. True or false? Then do activity 19.', 'i', 5, audio='3.3b', hs='u3a21', body=lrows_ex(('Verdeo moved into this building two years ago.', True), ['New flavours are tested by customers in the lab.',
                'The marketing team is designing the packaging for Korea.', 'Hana wants to know about the company culture.', 'Helena is waiting for them in the canteen.']))]
    right = [ex(19, 'Complete what Leo says. Then check your answers in the audioscript on page 158.', 'i', 4, hs='u3a22', body=abc(['Let me <b>show</b> you around.', f'This is {B()} the magic happens.',
                f"The team is {B()} on the campaign for Korea at the moment.", f'All our new flavours {B()} here first.', f"I'd like you to {B()} Diego. He's in {B()} of logistics."], 1, [EX, '1.', '2.', '3.', '4.'])),
             ex(20, 'Discuss. If a visitor came to your workplace or school, where would you take them first? What would you not show them?', 'g', 5),
             box('tip', 'Next in Connected', '<p>Episode 4: <i>Any other business?</i> – Leo has his first meeting with the CEO about the Asia launch.</p>')]
    body = f'''<div class="kick">Connected · Episode 3</div><h1>Welcome to Verdeo</h1>
<div class="intro">Two months later. Hana is in São Paulo to learn about Verdeo before she interviews candidates in Seoul. Tom is there too – he's meeting the logistics team about the first shipment to Busan.</div>
<div class="cols"><div class="col">{''.join(left)}</div><div class="col">{''.join(right)}</div></div>'''
    return UN.P(34, 'Connected · Episode 3', body)

def p35():
    prof = ('<div class="doc"><div class="dh"><b>About us</b> · nordhaven.example</div><div class="db">'
            '<p class="m"><span class="hl1">Nordhaven Shipping is a family-owned logistics company based in Rotterdam, the Netherlands.</span></p>'
            '<p class="m"><span class="hl2">The company was founded in 1962 by Pieter Visser with just two ships.</span></p>'
            '<p class="m"><span class="hl3">Today, we transport food, machinery and consumer goods to more than 60 countries. Over 200,000 containers are handled by our teams every year.</span></p>'
            '<p class="m"><span class="hl4">We have 850 employees in 12 offices across Europe, Asia and South America. Our people are organised into five divisions: Sales, Ocean Freight, Customs, Warehousing and Finance.</span></p>'
            '<p class="m"><span class="hl5">At the moment, we are expanding our services in South Korea and we are investing in electric trucks for our deliveries.</span></p>'
            '<p class="m" style="margin:0"><span class="hl6">Our values are simple: reliability, transparency and sustainability. Want to know more? Contact us at info@nordhaven.example.</span></p></div></div>')
    left = [prof, '<div style="height:4mm"></div>',
            ex(21, 'Match each part of the profile (1–6) to its content.', 'i', 4, hs='u3a16', body=abc(['products and services', 'history', 'current projects', 'values and contact', 'overview: what and where', 'people and structure'], 2, ['a)', 'd)', 'b)', 'e)', 'c)', 'f)'])
                + '<div class="ckey">' + ''.join(f'<div>{EXL if c == "hl1" else "<span></span>"}<span class="rk s"{RKX if c == "hl1" else ""}>{"c" if c == "hl1" else ""}</span><span class="sw {c}">{c[2]}</span><span>{n}</span></div>' for c, n in [('hl1', 'blue'), ('hl2', 'teal'), ('hl3', 'amber'), ('hl4', 'brown'), ('hl5', 'red'), ('hl6', 'grey')]) + '</div>'),
            ex(22, 'Find examples of the Present Simple, the Present Continuous and the passive in the profile. What is each one used for?', 'p', 4)]
    right = [box('ul', 'Useful phrases', ''.join(f'<div class="pg"><b>{a}</b><span>{b}</span></div>' for a, b in [('Overview', '… is a (family-owned / international / leading) … company based in …'), ('History', 'The company was founded in … by …'),
                 ('Products', 'We make / provide / offer … · Our products are sold in …'), ('People', 'We have … employees in … offices. · Our team is organised into …'),
                 ('Now', 'At the moment, we are … · We are currently expanding into …'), ('Values', 'Our values are … · We believe in …')])),
             box('str', 'Strategy · Write for your reader', '<p>Customers want to know what you offer. Future employees want to know about your people and values. Partners want facts and figures. Decide who your main reader is before you start.</p>'),
             ex(23, 'Write a company profile (100–130 words) for your company, a company you know or an invented start-up. Use the six parts of the model. Write in your notebook.', 'i', 15, body='<div class="lines">' + '<div></div>' * 6 + '</div>')]
    return '<style>.hl2{background:#bfe6e6!important}.hl3{background:#fdeb9c!important}.hl4{background:#d9bfa3!important}.hl5{background:#f0a9a6!important}.p-wri .bx{margin-bottom:3mm!important}.p-wri .fly{margin-bottom:3mm!important}.p-wri .pg{margin-bottom:1mm;font-size:12px;line-height:1.4}.p-wri .doc .db{font-size:12.2px;line-height:1.46}.p-wri .doc p.m{margin-bottom:1.5mm}.p-wri .ex{margin-bottom:3mm}.p-wri .lines>div{height:6.6mm!important}</style>' + UN.two(35, 'writing a company profile', 'Writing', 'A company profile', left, right,
                  intro="An 'About us' page or a LinkedIn company profile tells customers, partners and future employees who you are – in a few clear sentences.", lw='49.5%')

def stars3(criteria):
    return stars(criteria).replace('class="t mt"', 'class="t mt wr"', 1).replace('<col style="width:52%">', '<col style="width:61%">', 1)

def p36():
    st = ''.join(f'<div>{i + 1}. {a}<small>{b}</small></div>' for i, (a, b) in enumerate([('Plan', '8 min'), ('Prepare', '7 min'), ('Give the tour', '10 min'), ('Feedback', '5 min')]))
    left = [ex(24, 'Plan. In small groups, decide on your company: name, products, size, location. Draw an organisation chart with four departments.', 'g', 8),
            ex(25, 'Prepare. Choose four stops for your tour. For each stop, note what the team does, one current project and – for one stop – a process.', 'g', 7,
               body=table(['Stop', 'What the team does', 'Current project'], [[EXL, 'Marketing: plans our campaigns', 'the launch in Korea']] + [[str(i), '', ''] for i in range(1, 5)], 't mt wr', ['14%', '43%', '43%']).replace('<tr><td>' + EXL, '<tr class="exr"><td>' + EXL, 1))]
    right = [ex(26, 'Give the tour. Walk around the classroom with another group. They are the visitors and must ask at least three questions.', 'g', 10),
             ex(27, 'Feedback. Visitors give each guide stars for each point.', 'g', 5, body=stars3(['Clear route and structure (welcome → stops → questions)', 'Departments and roles explained clearly',
                                                                                                  'Present Simple and Continuous used correctly', 'At least one process described with the passive', 'Friendly, confident and easy to follow']))]
    body = f'''<div class="kick amber">Real-world task</div><h1>Welcome to our company!</h1>
<div class="scen" style="margin-top:0;padding:2.4mm 4mm"><b>Scenario</b> A group of international partners is visiting your company (real or invented) next week. <b>Your mission:</b> design a 3-minute tour, explain who does what and describe one process – then give the tour to another group.</div>
<style>.p-tsk table.wr tr:not(:first-child):not(.exr) td{{height:11.4mm}}</style><div class="steps">{st}</div>
<div class="cols"><div class="col">{''.join(left)}</div><div class="col">{''.join(right)}</div></div>'''
    return UN.P(36, 'real-world task', body)

def p37():
    h = UN.nutshell(37, [
        ('Describing a company', '… is based in … · was founded in … · makes / provides / offers … · has … employees'),
        ('Departments and roles', "I work in … · I report to … · She's in charge of … · He's responsible for … · We work closely with …"),
        ('Current projects', "At the moment we're … · This month I'm working on … · Currently, we're …"),
        ('A company tour', "Let me show you around. · This way, please. · This is where we … · I'd like you to meet …"),
        ('Processes', "First, … are bought. · Next, they're checked. · After that, … · Finally, they're delivered.")],
        'Present Simple · Present Continuous · Passive', [['routine', 'I <b>prepare</b> invoices every week.'], ['now / temporary', "I<b>'m working</b> on the budget this month."],
                                                          ['process', 'The bars <b>are packed</b> by machines.']],
        'State verbs (<i>know, need, want</i>) → Present Simple · passive = <i>am/is/are</i> + past participle',
        'Interactive exercises for this unit: departments, Present Simple or Continuous, the passive and Episode 3.',
        ['describe a company: what it does, where it is based and how big it is.', 'explain departments, roles and who reports to whom.', 'talk about routines and current projects.',
         'describe a process using the passive.', 'show visitors around and introduce colleagues.', 'write a short company profile.'])
    h = h.replace('margin:1mm 0 2mm">How well', 'margin:4mm 0 2mm">How well')
    h = h.replace('<col style="width:30%"><col style="width:70%">', '<col style="width:38%"><col style="width:62%">')
    return h

PAGES = [(28, pg(p28), 'Opener'), (29, pg(p29), 'Opener'), (30, pg(p30), 'Vocabulary'), (31, pg(p31), 'Grammar'), (32, pg(p32), 'Reading'), (33, pg(p33), 'Functional language'),
         (34, pg(p34), 'Connected · Ep. 3'), (35, pg(p35), 'Writing'), (36, pg(p36), 'Real-world task'), (37, pg(p37), 'In a nutshell')]
