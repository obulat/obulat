"""Builds art/body.svg, the tappable body picture.

  python3 tools/body-art.py SRC_DIR art/body.svg

The blood vessels, food pipe, windpipe, nerves and spinal cord are simple shapes drawn here (DRAWN);
the bladder is cut out of the kidneys picture so it can be tapped on its own.

SRC_DIR holds these Wikimedia Commons files, saved under the names given:
  girl.svg   Girl diagram template.svg, Mikael Häggström, public domain
             https://commons.wikimedia.org/wiki/File:Girl_diagram_template.svg
  leg.svg    Leg bones (female shadow).svg, Mikael Häggström, public domain
             https://commons.wikimedia.org/wiki/File:Leg_bones_(female_shadow).svg
  hip.png    Hip bone.png, Mikael Häggström, public domain
             https://commons.wikimedia.org/wiki/File:Hip_bone.png
  musc.png   Muscles; anterior view; unlabeled.png, OpenStax, CC BY 4.0
             https://commons.wikimedia.org/wiki/File:Muscles;_anterior_view;_unlabeled.png

The girl template gives the outline, the organs, the arm bones, spine, ribs and one arm's muscles.
The leg bones, pelvis and the muscles of the trunk and legs are fitted onto her outline here.
Each organ is wrapped in <g class="org" data-b="…">, labels are dropped, and every picture is
re-encoded as smaller WebP (needs ImageMagick)."""
import base64, os, re, subprocess, sys, tempfile
import xml.etree.ElementTree as ET

SVG, XL = 'http://www.w3.org/2000/svg', 'http://www.w3.org/1999/xlink'
ET.register_namespace('', SVG)
ET.register_namespace('xlink', XL)

# drawing order (back to front) and which template layers make each organ
ORGANS = [
    ('skin', ['g5311']),
    ('muscles', ['image5266']),
    ('bones', ['g5175', 'g5175-4', 'g6696', 'g3411']),
    ('vessels', []),
    ('nerves', []),
    ('intestines', ['image2224-4']),
    ('kidneys', ['image6280']),
    ('bladder', []),
    ('stomach', ['image3706']),
    ('foodpipe', []),
    ('liver', ['image10296']),
    ('lungs', ['image7849']),
    ('windpipe', []),
    ('heart', ['image3855']),
    ('brain', ['image2204']),
    ('eyes', ['g1641']),
]
# the girl's hair covers her ears, so they are drawn here
EARS = ('<path d="M1228 760c-40 0-58 40-50 92 8 50 40 80 70 76z M1830 760c40 0 58 40 50 92-8 50-40 80-70 76z" '
        'fill="#d9925f" stroke="#b06a3a" stroke-width="10"/>')
MAX_PX = 700


def tube(d, *layers, hit=60):
    """One path drawn as stacked strokes (outline first), plus a wide invisible stroke that is easy to tap."""
    out = ''.join(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"{x}/>'
                  for c, w, x in layers)
    return out + f'<path d="{d}" fill="none" stroke="#000" stroke-opacity="0" stroke-width="{hit}" pointer-events="stroke"/>'


# blood vessels: arteries bright red, veins dark red (blood is never blue); trunk parts hide behind the organs
ARTERIES = ('M1530 1560C1530 1440 1500 1385 1555 1385C1590 1385 1585 1440 1572 1500L1556 2290'
            'C1500 2340 1440 2380 1420 2470L1395 2700L1340 3100L1360 3420L1300 3900L1290 4250L1300 4370'
            'M1556 2290C1610 2340 1660 2380 1675 2470L1700 2700L1720 3100L1725 3420L1770 3900L1800 4250L1810 4370'
            'M1515 1388L1505 1200L1470 960M1565 1388L1575 1200L1600 960'
            'M1512 1392C1400 1370 1250 1380 1120 1430L850 1620L610 1815L800 1995L1010 2160'
            'M1562 1390C1680 1365 1790 1390 1860 1440L2080 1680L2205 1895L2050 2035L1890 2160')
DRAWN = {
    'vessels': (tube(ARTERIES, ('#8f1d1d', 28, ' transform="translate(36 10)"'), ('#e03131', 28, ''), hit=70)),
    'nerves': (tube('M1530 760L1530 2330C1470 2370 1400 2420 1360 2500L1250 2750L1220 3100L1260 3420L1220 3900L1240 4250'
                    'M1530 2330C1590 2370 1660 2420 1700 2500L1790 2750L1810 3100L1790 3420L1820 3900L1840 4250'
                    'M1530 1300C1400 1320 1250 1350 1150 1400L900 1560L640 1760M640 1760L840 1960L1040 2130'
                    'M1530 1300C1660 1320 1770 1350 1830 1400L2050 1600L2230 1850M2230 1850L2060 2000L1900 2120'
                    'M1530 1500l-110 40M1530 1500l110 40M1530 1680l-130 40M1530 1680l130 40M1530 1860l-130 40M1530 1860l130 40'
                    'M1530 2040l-120 40M1530 2040l120 40M1530 2200l-110 40M1530 2200l110 40'
                    'M1530 760L1440 820M1530 760L1630 820',
                    ('#c77700', 24, ''), ('#ffd43b', 12, ''), hit=40)),
    'foodpipe': tube('M1556 1010C1556 1300 1562 1500 1562 1680C1562 1730 1556 1760 1560 1785',
                     ('#a8504a', 38, ''), ('#f4a6a0', 28, ''), hit=70),
    'windpipe': tube('M1495 1010L1495 1385M1495 1385C1495 1415 1465 1425 1445 1455M1495 1385C1495 1415 1525 1425 1545 1455',
                     ('#8d99a6', 46, ''), ('#eef2f5', 36, ''), hit=70)
                + '<path d="M1495 1030L1495 1375" stroke="#b8c2cc" stroke-width="36" stroke-dasharray="7 15" fill="none" pointer-events="none"/>',
    # the bladder is the lower part of the kidneys picture; the kidneys keep the rest
    'bladder': '<use href="#image6280"/>',
}
BLADDER = dict(cx=1545, cy=2552, rx=112, ry=104)
CLIPS = {'kidneys': 'not-bladder', 'bladder': 'bladder-clip'}

# where the extra pieces go, in the template's coordinates (the outline spans x 557-2300, y 343-4447)
LEG_L = 'matrix(1.4,0,-0.22,1.436,1308,2428)'      # the leg file is a right leg; this one is skewed to follow her splayed leg
LEG_R = 'matrix(-1.4,0,0.203,1.436,1753,2428)'     # mirrored for the other side
HIP = dict(x=1262, y=2236, width=540, height=409)
# the OpenStax figure is an adult with straight arms, so only the trunk and each leg are used, each fitted separately
TRUNK = dict(view='200 120 200 265', x=1018, y=1201, width=1014, height=1609,
             clip='242,125 358,125 380,150 372,200 366,300 378,360 330,392 270,392 222,360 234,300 228,200 220,150')
LEGS = [('matrix(5.2,0,-0.479,4.55,140,1061)', '215,375 301,375 301,751 215,751'),
        ('matrix(5.2,0,0.395,4.55,-188,1061)', '301,375 392,375 392,751 301,751')]


def magick(*args):
    subprocess.run(['magick', *args], check=True)


def b64(path, mime):
    return f'data:{mime};base64,' + base64.b64encode(open(path, 'rb').read()).decode()


def webp(data_uri):
    raw = base64.b64decode(data_uri.split(',', 1)[1])
    with tempfile.TemporaryDirectory() as d:
        src, dst = os.path.join(d, 'in'), os.path.join(d, 'out.webp')
        open(src, 'wb').write(raw)
        magick(src + '[0]', '-resize', f'{MAX_PX}x{MAX_PX}>', '-quality', '78', '-define', 'webp:alpha-quality=90', dst)
        return b64(dst, 'image/webp')


def clean_muscles(src, d):
    """The 'unlabeled' figure still has grey leader lines: drop grey pixels, fill the gaps from
    the colours around them, then make the white background transparent."""
    holed, filled, out = (os.path.join(d, n) for n in ('holed.png', 'filled.png', 'musc.png'))
    magick(src, '-alpha', 'set', '-channel', 'RGBA', '-fx',
           '(max(max(r,g),b)-min(min(r,g),b)<0.13 && max(max(r,g),b)<0.82) ? 0 : u', holed)
    magick(holed, '(', '+clone', '-channel', 'RGBA', '-blur', '0x3', ')', '+swap', '-compose', 'over', '-composite',
           '(', '+clone', '-channel', 'RGBA', '-blur', '0x6', ')', '+swap', '-compose', 'over', '-composite', '-alpha', 'off', filled)
    magick(filled, '-alpha', 'set', '-fuzz', '7%', '-fill', 'none',
           *[a for c in ('2,2', '650,740', '2,740', '650,2') for a in ('-draw', f'color {c} floodfill')], out)
    return out


def leg_bones(path):
    """The leg file's drawing, with its ids prefixed so they can't clash with the template's."""
    root = ET.parse(path).getroot()
    inner = ''.join(ET.tostring(c, encoding='unicode') for c in root
                    if c.tag.split('}')[1] not in ('metadata', 'namedview'))
    inner = re.sub(r'id="([^"]+)"', r'id="leg-\1"', inner)
    return re.sub(r'(url\(#|href="#)([^")]+)', r'\1leg-\2', inner)


def main(src_dir, out):
    root = ET.parse(os.path.join(src_dir, 'girl.svg')).getroot()
    by_id = {e.get('id'): e for e in root.iter() if e.get('id')}
    defs = ''.join(ET.tostring(d, encoding='unicode') for d in root.findall(f'{{{SVG}}}defs'))
    with tempfile.TemporaryDirectory() as d:
        musc = b64(clean_muscles(os.path.join(src_dir, 'musc.png'), d), 'image/png')
    outline = by_id['g5311'].get('transform')
    extra_defs = (f'<clipPath id="girl-clip"><use href="#path2" transform="{outline}"/><use href="#path2-9" transform="{outline}"/></clipPath>'
                  f'<clipPath id="trunk-clip"><polygon points="{TRUNK["clip"]}"/></clipPath>'
                  + ''.join(f'<clipPath id="leg-clip{i}"><polygon points="{p}"/></clipPath>' for i, (_, p) in enumerate(LEGS))
                  + '<clipPath id="bladder-clip"><ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}"/></clipPath>'.format(**BLADDER)
                  + ('<clipPath id="not-bladder"><path clip-rule="evenodd" d="M0 0H4000V5000H0Z'
                     'M{l} {cy}a{rx} {ry} 0 1 0 {d} 0a{rx} {ry} 0 1 0 -{d} 0Z"/></clipPath>').format(l=BLADDER['cx'] - BLADDER['rx'], d=2 * BLADDER['rx'], **BLADDER)
                  + f'<image id="musc-img" width="659" height="751" href="{musc}"/>'
                  + f'<g id="leg-bones">{leg_bones(os.path.join(src_dir, "leg.svg"))}</g>')
    more = {
        'muscles': (f'<g clip-path="url(#girl-clip)">'
                    f'<svg x="{TRUNK["x"]}" y="{TRUNK["y"]}" width="{TRUNK["width"]}" height="{TRUNK["height"]}" viewBox="{TRUNK["view"]}" preserveAspectRatio="none">'
                    f'<use href="#musc-img" clip-path="url(#trunk-clip)"/></svg>'
                    + ''.join(f'<use href="#musc-img" transform="{m}" clip-path="url(#leg-clip{i})"/>' for i, (m, _) in enumerate(LEGS))
                    + '</g>'),
        'bones': (f'<use href="#leg-bones" transform="{LEG_L}"/><use href="#leg-bones" transform="{LEG_R}"/>'
                  f'<image x="{HIP["x"]}" y="{HIP["y"]}" width="{HIP["width"]}" height="{HIP["height"]}" '
                  f'href="{b64(os.path.join(src_dir, "hip.png"), "image/png")}"/>'),
    }
    parts = []
    for organ, ids in ORGANS:
        inner = more.get(organ, '') + DRAWN.get(organ, '') + ''.join(ET.tostring(by_id[i], encoding='unicode') for i in ids)
        cls = 'org base' if organ == 'skin' else 'org'
        clip = f' clip-path="url(#{CLIPS[organ]})"' if organ in CLIPS else ''
        parts.append(f'<g class="{cls}" data-b="{organ}"{clip}>{inner}</g>')
        if organ == 'brain':
            parts.append(f'<g class="org" data-b="ears">{EARS}</g>')
    body = re.sub(r'(?:xlink:)?href="(data:image/[^"]+)"', lambda m: f'href="{webp(m.group(1))}"', defs + f'<defs>{extra_defs}</defs>' + ''.join(parts))
    body = re.sub(r'\s(?:inkscape|sodipodi):[\w-]+="[^"]*"', '', body)
    svg = (f'<svg xmlns="{SVG}" xmlns:xlink="{XL}" viewBox="540 330 1780 4150">'
           '<!-- Girl diagram template, leg bones and hip bone by Mikael Häggström, public domain; '
           'muscles of the trunk and legs from OpenStax Anatomy and Physiology, CC BY 4.0; all via Wikimedia Commons; '
           'blood vessels, food pipe, windpipe and nerves drawn for this app -->'
           f'{body}</svg>')
    open(out, 'w', encoding='utf-8').write(svg)
    print(out, len(svg) // 1024, 'KB')


main(*sys.argv[1:3])
