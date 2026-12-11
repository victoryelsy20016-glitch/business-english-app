import json, os, re, subprocess, sys

W = '/home/claude/work'
RAW = W + '/raw'
PROC = W + '/proc'
OUT = '/home/claude/out'
os.makedirs(PROC, exist_ok=True)
os.makedirs(OUT, exist_ok=True)

STATUS_FILES = [
    '/tmp/claude-tool-results/2cf32783-86e7-5a67-bea5-9aa2753bca1d/toolu_01GZ1JcFVq447ogMLk45MXWU-3dad1fbf.json',
    '/tmp/claude-tool-results/2cf32783-86e7-5a67-bea5-9aa2753bca1d/toolu_01DLbaWecoH3bANFz9zX9X8q-d2ea669e.json',
]


def sh(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        raise SystemExit('ERR ' + ' '.join(cmd)[:400] + '\n' + r.stderr[-1800:])
    return r


def ff(*args):
    return sh(['ffmpeg', '-y', '-hide_banner', '-loglevel', 'error', *args])


def dur(p):
    return float(sh(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p]).stdout)


def lufs(p):
    r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', p, '-af', 'ebur128=peak=true', '-f', 'null', '-'],
                       capture_output=True, text=True)
    m = re.findall(r'I:\s+(-?[\d.]+) LUFS', r.stderr)
    return float(m[-1])


WORDS = {}
for f in STATUS_FILES:
    d = json.loads(json.load(open(f))[0]['text'])
    for m in d.get('media', []):
        if m.get('words'):
            WORDS[m['generation_id']] = m['words']

WORDS['bpEK3FdrPoAjumW79C6C'] = [{'text': 'starting.', 'end': 5.84}]


def prep_voice(gen, target, pan=None, tempo=None, tag='v', eq=None, fix=False):
    src = f'{RAW}/{gen}.mp3'
    tmp = f'{PROC}/{gen}_{tag}_t.wav'
    out = f'{PROC}/{gen}_{tag}.wav'
    chain = ['highpass=f=80', 'adeclick=w=55:o=75:t=2']
    if eq:
        chain.append(eq)
    if fix:
        chain.append('deesser=i=0.4:m=0.5:f=0.5:s=o')
        chain.append('acompressor=threshold=0.1:ratio=3:attack=4:release=90:makeup=1')
    if tempo:
        chain.append(f'atempo={tempo}')
    if pan:
        chain.append(f'pan=stereo|c0={pan[0]}*c0|c1={pan[1]}*c0')
    else:
        chain.append('pan=stereo|c0=c0|c1=c0')
    ff('-i', src, '-af', ','.join(chain), '-ar', '44100', '-ac', '2', tmp)
    g = target - lufs(tmp)
    ff('-i', tmp, '-af', f'volume={g:.2f}dB,alimiter=limit={0.6 if fix else 0.89}:attack=3:release=60', '-ar', '44100', '-ac', '2', out)
    return out


def build_loop(src, total, offsets, out):
    L = dur(src)
    XF = 2.0
    TAILCUT = 1.5
    segs = []
    k = 0
    acc = 0.0
    while True:
        o = offsets[k % len(offsets)]
        seglen = L - o - TAILCUT
        acc = seglen if k == 0 else acc + seglen - XF
        segs.append(o)
        k += 1
        if acc >= total + 1.0:
            break
    inputs, fc = [], []
    for i, o in enumerate(segs):
        inputs += ['-i', src]
        fc.append(f'[{i}:a]atrim=start={o}:end={L - TAILCUT},asetpts=PTS-STARTPTS,aformat=sample_rates=44100:channel_layouts=stereo[s{i}]')
    last = 's0'
    for i in range(1, len(segs)):
        fc.append(f'[{last}][s{i}]acrossfade=d={XF}:c1=qsin:c2=qsin[x{i}]')
        last = f'x{i}'
    fc.append(f'[{last}]atrim=0:{total},asetpts=PTS-STARTPTS,highpass=f=150,lowpass=f=10000[out]')
    ff(*inputs, '-filter_complex', ';'.join(fc), '-map', '[out]', '-ar', '44100', '-ac', '2', out)


def prep_event(gen, tag='e'):
    src = f'{RAW}/{gen}.mp3'
    out = f'{PROC}/{gen}_{tag}.wav'
    ff('-i', src, '-af', 'aformat=sample_rates=44100:channel_layouts=stereo,highpass=f=120,lowpass=f=12000,afade=t=in:st=0:d=0.03',
       '-ar', '44100', '-ac', '2', out)
    return out


def ms(t):
    return int(round(t * 1000))


def build_dialog_bus(items, total, out, fix=False):
    inputs, fc = [], []
    for i, (p, t) in enumerate(items):
        inputs += ['-i', p]
        fc.append(f'[{i}:a]adelay={ms(t)}|{ms(t)}[v{i}]')
    mix = ''.join(f'[v{i}]' for i in range(len(items)))
    fc.append(f'{mix}amix=inputs={len(items)}:normalize=0:duration=longest,highpass=f=80,'
              f'acompressor=threshold=0.125:ratio=3:attack=20:release=250:makeup=1,' +
              (f'aecho=0.85:0.9:70|130:0.05|0.03,' if fix else f'aecho=0.8:0.85:25|45:0.12|0.07,') + f'apad=whole_dur={total},atrim=0:{total}[out]')
    raw = out + '.raw.wav'
    ff(*inputs, '-filter_complex', ';'.join(fc), '-map', '[out]', '-ar', '44100', '-ac', '2', raw)
    g = -18.0 - lufs(raw)
    ff('-i', raw, '-af', f'volume={g:.2f}dB,alimiter=limit={0.6 if fix else 0.89}:attack=3:release=60', '-ar', '44100', '-ac', '2', out)


def build_amb(layers, events, T_scene, total, out):
    inputs, fc = [], []
    n = 0
    for p, g in layers:
        inputs += ['-i', p]
        fc.append(f'[{n}:a]volume={g:.2f}dB,afade=t=in:st=0:d=1.5,adelay={ms(T_scene)}|{ms(T_scene)}[a{n}]')
        n += 1
    for p, g, t in events:
        inputs += ['-i', p]
        fc.append(f'[{n}:a]volume={g:.2f}dB,adelay={ms(t)}|{ms(t)}[a{n}]')
        n += 1
    mix = ''.join(f'[a{i}]' for i in range(n))
    fc.append(f'{mix}amix=inputs={n}:normalize=0:duration=longest,apad=whole_dur={total},atrim=0:{total},'
              f'afade=t=out:st={total - 2.0:.2f}:d=2.0[out]')
    ff(*inputs, '-filter_complex', ';'.join(fc), '-map', '[out]', '-ar', '44100', '-ac', '2', out)


def master(inputs_fc, inputs, name, total):
    mixwav = f'{PROC}/{name}_mix.wav'
    ff(*inputs, '-filter_complex', inputs_fc, '-map', '[mix]', '-ar', '44100', '-ac', '2', mixwav)
    r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', mixwav, '-af',
                        'loudnorm=I=-16:TP=-1:LRA=9:print_format=json', '-f', 'null', '-'], capture_output=True, text=True)
    j = json.loads(re.search(r'\{[^{}]*"input_i"[^{}]*\}', r.stderr, re.S).group(0))
    af = (f"loudnorm=I=-16:TP=-1:LRA=9:measured_I={j['input_i']}:measured_TP={j['input_tp']}:"
          f"measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true")
    mp3 = f'{OUT}/{name}.mp3'
    ff('-i', mixwav, '-af', af + ',aresample=44100', '-c:a', 'libmp3lame', '-b:a', '192k', '-ar', '44100', '-ac', '2', mp3)
    return mp3


def verify(mp3):
    r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', mp3, '-af', 'ebur128=peak=true', '-f', 'null', '-'],
                       capture_output=True, text=True)
    I = re.findall(r'I:\s+(-?[\d.]+) LUFS', r.stderr)[-1]
    LRA = re.findall(r'LRA:\s+(-?[\d.]+) LU', r.stderr)[-1]
    TP = re.findall(r'Peak:\s+(-?[\d.]+) dBFS', r.stderr)[-1]
    return dict(dur=round(dur(mp3), 1), I=I, LRA=LRA, TP=TP)


def ann_wav(gen, T0, total):
    p = prep_voice(gen, -18, tag='ann')
    out = f'{PROC}/{gen}_annpad.wav'
    ff('-i', p, '-af', f'adelay={ms(T0)}|{ms(T0)},apad=whole_dur={total},atrim=0:{total}', '-ar', '44100', '-ac', '2', out)
    return out


FINAL_FC = ('[1:a]asplit=2[sc][vb];'
            '[0:a][sc]sidechaincompress=threshold=0.06:ratio=2:attack=60:release=500:makeup=1[amb];'
            '[amb][vb][2:a]amix=inputs=3:normalize=0:duration=longest,atrim=0:{total}[mix]')


def scene(name, ann, lines, pans, layers, events, preroll, targets=None, tail=2.5, fix=False, eqs=None, gaps=None):
    """lines: list of (speaker, gen). layers: list of (gen, lufs, offsets). events: list of (gen, lufs, spec)."""
    A0 = 0.3
    ann_d = dur(f'{RAW}/{ann}.mp3')
    T_scene = A0 + ann_d + 1.6
    vs = []
    t = T_scene + preroll
    timeline = []
    for li, item in enumerate(lines):
        spk, gen = item[0], item[1]
        eq = item[2] if len(item) > 2 else (eqs or {}).get(spk)
        p = prep_voice(gen, -18, pan=pans[spk], tag='v', eq=eq, fix=fix)
        d = dur(p)
        timeline.append((spk, gen, t, t + d))
        vs.append((p, t))
        t = t + d + (gaps or {}).get(li, 0.6)
    last_end = timeline[-1][3]
    total = round(last_end + tail, 2)

    def resolve(spec):
        kind = spec[0]
        if kind == 'start':
            return timeline[spec[1]][2] + spec[2]
        if kind == 'end':
            return timeline[spec[1]][3] + spec[2]
        if kind == 'word':
            idx, w, dlt = spec[1], spec[2], spec[3]
            gen = timeline[idx][1]
            for wd in WORDS[gen]:
                if wd['text'].lower().startswith(w):
                    return timeline[idx][2] + wd['end'] + dlt
            raise SystemExit('word not found ' + w)
        raise SystemExit('bad spec')

    dlg = f'{PROC}/{name}_dialog.wav'
    build_dialog_bus(vs, total, dlg, fix=fix)

    lay = []
    for i, (gen, tgt, offs) in enumerate(layers):
        lp = f'{PROC}/{name}_loop{i}.wav'
        build_loop(f'{RAW}/{gen}.mp3', total - T_scene, offs, lp)
        lay.append((lp, tgt - lufs(lp)))
    evs = []
    for gen, tgt, spec in events:
        ep = prep_event(gen)
        evs.append((ep, tgt - lufs(ep), resolve(spec)))
    amb = f'{PROC}/{name}_amb.wav'
    build_amb(lay, evs, T_scene, total, amb)
    annp = ann_wav(ann, A0, total)
    mp3 = master(FINAL_FC.format(total=total), ['-i', amb, '-i', dlg, '-i', annp], name, total)
    info = verify(mp3)
    print(name, 'T_scene=%.1f' % T_scene, 'first_voice=%.1f' % timeline[0][2], 'total=%.1f' % total, info)
    for e in evs:
        print('   event at %.1f s gain %.1f dB' % (e[2], e[1]))
    return timeline


def scene_13(name, ann, phrases):
    A0 = 0.3
    ann_d = dur(f'{RAW}/{ann}.mp3')
    T = A0 + ann_d + 1.8
    items = []
    for i, gen in enumerate(phrases):
        p = prep_voice(gen, -18, tempo=0.88, tag='slow', fix=True)
        d = dur(p)
        items.append((p, T))
        T = T + d + 3.0
    total = round(T + 0.5, 2)
    dlg = f'{PROC}/{name}_dialog.wav'
    inputs, fc = [], []
    for i, (p, t) in enumerate(items):
        inputs += ['-i', p]
        fc.append(f'[{i}:a]adelay={ms(t)}|{ms(t)}[v{i}]')
    mix = ''.join(f'[v{i}]' for i in range(len(items)))
    fc.append(f'{mix}amix=inputs={len(items)}:normalize=0:duration=longest,apad=whole_dur={total},atrim=0:{total}[mix2]')
    ff(*inputs, '-filter_complex', ';'.join(fc), '-map', '[mix2]', '-ar', '44100', '-ac', '2', dlg)
    annp = ann_wav(ann, A0, total)
    mp3 = master(f'[0:a][1:a]amix=inputs=2:normalize=0:duration=longest,atrim=0:{total}[mix]', ['-i', dlg, '-i', annp], name, total)
    print(name, 'total=%.1f' % total, verify(mp3))


if __name__ == '__main__':
    which = sys.argv[1]
    if which == '1.2':
        scene('1.2', 'd5cvCefl8IkZt6sDKVu4',
              [('SARA', 'IHwnzTldrj2wlIPgAWS3'), ('AHMED', 'nR5UrnMflXyDuGTGhwGj'), ('SARA', 'zpQfck3LiID8kckVqopV'),
               ('AHMED', 'niyr5Z6nCCQfFKxTC9qr'), ('SARA', 'VGdOdbIi8hMqCbU1Nk0m'), ('AHMED', 'o9ZKDYaL1AQBFlWG9CYE'),
               ('SARA', 'IU4JYj2lbJPTfJn3tz5N'), ('AHMED', 'bpEK3FdrPoAjumW79C6C'), ('SARA', 'qZu3l4XRVgQKhuLPICQT')],
              {'SARA': (0.9, 0.55), 'AHMED': (0.55, 0.9)},
              [('vTa00M0OXjeckjMwR4zK', -36, [0, 9, 4, 14]), ('eGlaGTCC6x2pj1NpYLEw', -40, [6, 0, 11, 3])],
              [('chair_trim', -27, ('end', 1, 0.0)),
               ('IJ3CfKmlvJyrl6o2CgGD', -32, ('word', 7, 'starting', 0.25))],
              preroll=2.0, fix=True)
    elif which == '1.1':
        scene('1.1', '5Jbs9UscHZ0ea7Yk3Xvm',
              [('RANIA', 'mPhGilurUWmb2CFNrCK4'), ('LUCAS', 'gtmE1uJl61g9AvtyoDLW'),
               ('MEI', 'aUYYNzV7CObYmA3HWSJf'), ('DAVID', '4tq7jELcJrqAx2WF9APp')],
              {'RANIA': (0.9, 0.55), 'LUCAS': (0.6, 0.85), 'MEI': (0.85, 0.6), 'DAVID': (0.55, 0.9)},
              [('mGgOnT1qAra5DKX3EqHI', -36, [0, 9, 4, 14]), ('mGgOnT1qAra5DKX3EqHI', -41, [15, 6, 21, 11])],
              [], preroll=2.0, fix=True)
    elif which == '1.3':
        scene_13('1.3', 'o3I4uUzs6MMIt55vaEFt',
                 ['C6hfIS9xNqDgLjIQ6ydf', 'FiaHtTpkRkG9zKKNMcf2', 'QnYjg9K2YoLVcoC0hGoc', 'ljc1SVgK1qJ3duqD8Pdu',
                  '3uYEjIqyNAKLp311pJwx', 'p7VsxL3TwPmsL8N3dqZb', 'CerhmOH8m4bSGxBMmHXQ', 'NDq7PuyuhFseSpqvKsgZ'])
    elif which == '1.4':
        L = ['redmiBUn4T5EykgXysXd', 'Z6HRmtOjKjdr20SBbZ2N', 'MO8YhdSOjrRaYnbkPqeJ', 'hWgHZrqhhlrn6Iy8y902',
             'SVZ46DOExHdnZ2qKmpHp', '7PFW7vOjHtemug3RTUjE', '6Xn5ulXEURJIKOxHEl8V', 'p7Fz5SmcgosPyztBljpH',
             'yhIlFw8DXvxYMwFsCbot', 'WRgjsqUSUQKpjolh7wB3', 'xjcdWy80Q90LojnBmia8', 'nifak5Qpvh7q18d4e34B',
             '1KZahJBW2lwAEUHR0BA9', 'smuo9e3jj4biEm8Zc5Rz', 'YfvZvDVwkk9zDCRRjUKL', 'HzE5CESgwDIO9U45S54x',
             'K1UH8Kjwv5KVCRCQnfy5', 'Nast0L3z2dneEtiux3xS', 'VmFgcUsktLZgHpVP8HUF', 'LDOFrPgbVBRv63S2hURB',
             'gUCn07fvhiuNq7Gmpm4U', '0LDMxRJo7dHBgulsen5P']
        spk = ['LEO', 'HANA', 'LEO', 'HANA', 'TOM', 'LEO', 'TOM', 'LEO', 'TOM', 'HANA', 'LEO', 'HANA', 'LEO', 'TOM',
               'LEO', 'HANA', 'LEO', 'HANA', 'TOM', 'LEO', 'TOM', 'HANA']
        scene('1.4', '0YlqKpuk6KALA8xAOE8I', list(zip(spk, L)),
              {'LEO': (0.9, 0.55), 'HANA': (0.55, 0.9), 'TOM': (0.72, 0.72)},
              [('XcNsKkyV0hPJYKQA6ZJB', -36, [0, 9, 4, 14, 6, 11, 2, 12]),
               ('uD15znO1Ba50iiSPQMWH', -40, [10.5, 13, 11, 14, 12, 10, 13.5, 11.5]),
               ('3x9JHhwRQqMvefe2tpR8', -41, [16, 13, 17, 19, 14, 18, 15, 20])],
              [('iUToVWDkqN7yGCUH76m9', -34, ('start', 8, 0.4)),
               ('h5XWvlD5FFcAVXq3hLPD', -33, ('start', 16, 0.1)),
               ('KF6kYYdDiPVrLthebeid', -32, ('end', 18, 0.15))],
              preroll=4.0, fix=True,
              eqs={'LEO': 'equalizer=f=4500:width_type=o:w=2:g=-2'})
    elif which == '2.1':
        scene('2.1', 'x6cWXK0eX0MagXPfuMbd', [('TOM', 'fZtXkpIjI6VVOfUul2E8')],
              {'TOM': (0.72, 0.72)},
              [('QqLX9AvVDRpGPiN7qh0p', -37, [0, 8, 3]), ('19vD50MJhPmF9vNgiSqU', -41, [2, 10, 5])],
              [], preroll=2.0, fix=True,
              eqs={'TOM': 'highpass=f=300,lowpass=f=3400'})
    elif which == '2.2':
        ids = ['ewYPFENhxq0PXOFVglDU', 'XhKtD1fH7zaxFlXphZ4y', '8G82z9xGhQhxsngoGUJO', 'IEYZo8rnQ285GcUrZTKW',
               'HM5t1w0RdE2XhvbIZvQg', 'k9oNUxyxHnKPzPowebDD', 'RAFll1j8FU1gZ427Brnf', 'zG6PYLqyhfaugbGA1Ijv',
               'pzVSmWG1RQKpHr7pU1b3', 'rChBXtyJKh7z7hsqdFqj', 'dL8zDEqSkbAGBYGJpdZv', 'TbIbxHj2K7qLLu72GGdN']
        spk = ['LEO', 'EMMA'] * 6
        scene('2.2', '0cza3uZTzbcVNBvjFoH3', list(zip(spk, ids)),
              {'LEO': (0.85, 0.6), 'EMMA': (0.6, 0.85)},
              [('RnVfynYBDeFWHtYqukXp', -37, [0, 9, 4, 14, 6, 11]), ('bSqRZaFkhnmLzz2BZcqT', -42, [3, 12, 7, 16, 1, 10])],
              [('TGNiVCGGs8tJFULIB0YF', -30, ('start', 0, -3.6))],
              preroll=4.0, fix=True,
              eqs={'EMMA': 'highpass=f=300,lowpass=f=3400'})
    elif which == '2.3':
        scene_13('2.3', 'p8YBr8cLTV2NsvdT7DLO',
                 ['R62QuAdr0cpIKd8C0rWv', '8rMcShth6Pzt30JFg5rA', 'GJqXLP5abobkOWnuibDa', '1EAU1jufqgN2nqyuQ2yq',
                  'gXDRC41xX56CTN2d5xkK', '4yjk9iM1KAnov3zRcrdL', 'JwRwaN4fdBrkhAiOliF0', 'lZOjiBfgIDNoGn10OdT6'])
    elif which in ('2.4', '2.4b'):
        ids = ['wOe6rdtbXcGU9IPzBt49', 'mQ2oTgXyhqa328mxPGyd', 'La5AFiwYdslN6OOZApv9', 'b49Oeu9UxTosWEEOh7z5',
               'aPiP7pc0NbWO4mZObdz4', 'YgztxOaGpNDex4Ks5aMA', 'li1h609yYrAdntw0P3pM', 'sZGRUEvJnwhcoKw3AYxV',
               'STRbVWKuAdnRcMhp9oFR', 'vGGLjXiNo563dw4Sh5Aj', 'hRUWhSGI5KvphD2Np6ZF', 'o2vYhdiCYQFCc5bwseYz',
               'rp14js07hYG79bR05BlC', 'y0dqIzUjUBUPqbS0UIby', 'BFJA7zyXJ1CmIGrWn3YC', 'SCCtjXwRRwoY04uVm6Y1',
               'SqCpgnea3Kpecmca5n9R', 'i1uYeNVSOvxcKxMW2SYg', 'cZ5oHSzYRl7JKEHD8xye', 'lBNLfwYHByst0hlQcXsm',
               'IGrVVI7uj2K88dJcDbPm', 'HpT7hKiQtw4EuZ8H5INn']
        spk = ['HANA', 'LEO', 'HANA', 'LEO', 'HANA', 'LEO', 'HANA', 'LEO', 'HANA', 'LEO', 'HANA', 'LEO', 'HANA', 'TOM',
               'HANA', 'TOM', 'LEO', 'TOM', 'HANA', 'LEO', 'HANA', 'LEO']
        LEOE = 'equalizer=f=4500:width_type=o:w=2:g=-2'
        HEAD = ('highpass=f=380,lowpass=f=3900,equalizer=f=1000:width_type=o:w=1.5:g=2,equalizer=f=2000:width_type=o:w=1.2:g=4,'
                'acompressor=threshold=0.04:ratio=6:attack=4:release=70:makeup=3')
        TOMF = ('highpass=f=450,lowpass=f=3400,equalizer=f=1200:width_type=o:w=1.5:g=3,equalizer=f=1800:width_type=o:w=1.2:g=5,'
                'acompressor=threshold=0.035:ratio=7:attack=4:release=70:makeup=3')
        head = {1, 3, 4, 6, 9, 11, 16, 19, 21}  # voice heard through the headset / call
        lines = []
        for i, (sp, g) in enumerate(zip(spk, ids)):
            if sp == 'TOM':
                e = TOMF
            elif i in head:
                e = HEAD + (',' + LEOE if sp == 'LEO' else '')
            else:
                e = LEOE if sp == 'LEO' else None
            lines.append((sp, g, e))
        ANN24 = {'2.4': 'ann24a_cut', '2.4b': 'ann24b_cut'}
        scene(which, ANN24[which], lines,
              {'LEO': (0.9, 0.55), 'HANA': (0.55, 0.9), 'TOM': (0.72, 0.72)},
              [('7iFMcAY6QI3fQuDqNqcb', -37, [0, 9, 4, 14, 6, 11, 2, 12]), ('7iFMcAY6QI3fQuDqNqcb', -42, [15, 7, 20, 3, 17, 10, 22, 5])],
              [('YcsmNTEjvnTEYbuboPhB', -25, ('end', 12, -2.4)),
               ('7eWPzHOixFZB071h7CIg', -26, ('end', 17, 0.25))],
              preroll=3.0, fix=True, gaps={0: 2.0, 16: 0.3})
