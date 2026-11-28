"""Builds art/cell-animal.svg and art/cell-plant.svg for the Cells topic.

The cell outlines, nucleus, vacuole and chloroplasts come from domdomegg's
"Simple diagram of animal cell (blank).svg" and "Simple diagram of plant cell (blank).svg"
on Wikimedia Commons (CC BY 4.0):
  https://commons.wikimedia.org/wiki/File:Simple_diagram_of_animal_cell_(blank).svg
  https://commons.wikimedia.org/wiki/File:Simple_diagram_of_plant_cell_(blank).svg
The other parts (mitochondria, ER, Golgi, ribosomes, lysosomes, small vacuoles,
centrioles) are added here in the same flat style, so every part the topic teaches is drawn.

  python3 tools/cell-art.py animal-blank.svg plant-blank.svg art/

Each part is a <g class="org" data-o="…">. Small parts get invisible circles around them
(class "hit") so they are easy to tap on a phone."""
import math, os, sys
import xml.etree.ElementTree as ET

SVG = 'http://www.w3.org/2000/svg'
ET.register_namespace('', SVG)
HIT = 34  # radius of the invisible tap circle in picture units: about 22 px on a phone, so a 44 px finger target


def el(root, i):
    for e in root.iter():
        if e.get('id') == i:
            return e
    raise KeyError(i)


def xml(e, **style):
    e = ET.fromstring(ET.tostring(e))
    for k in list(e.attrib):
        if ':' in k or k.startswith('{'):
            del e.attrib[k]
    if style:
        old = dict(p.split(':', 1) for p in e.get('style', '').split(';') if ':' in p)
        old.update({k.replace('_', '-'): v for k, v in style.items()})
        e.set('style', ';'.join(f'{k}:{v}' for k, v in old.items()))
    return ET.tostring(e, encoding='unicode').replace(f' xmlns="{SVG}"', '').replace('ns0:', '')


def hits(points, r=HIT):
    return ''.join(f'<circle class="hit" cx="{x}" cy="{y}" r="{r}"/>' for x, y in points)


def mito(x, y, a, s=1.0):
    w, h = 24 * s, 11 * s
    zig = ' '.join(f'{"M" if i == 0 else "L"}{-w * .7 + i * w * 1.4 / 6:.1f} {(-1) ** i * h * .45:.1f}' for i in range(7))
    return (f'<g transform="translate({x} {y}) rotate({a})"><ellipse rx="{w}" ry="{h}" fill="#d88ebf" stroke="#b0609a" stroke-width="2.5"/>'
            f'<path d="{zig}" fill="none" stroke="#fff" stroke-width="2.2" stroke-linejoin="round" opacity=".85"/></g>')


def arc(cx, cy, r, a0, a1, ry=None):
    ry = ry or r
    p = lambda a: (cx + r * math.cos(math.radians(a)), cy + ry * math.sin(math.radians(a)))
    (x0, y0), (x1, y1) = p(a0), p(a1)
    return f'M{x0:.1f} {y0:.1f}A{r} {ry} 0 0 1 {x1:.1f} {y1:.1f}'


def er(cx, cy, radii, a0, a1, squash=1.15):
    bands = ''.join(f'<path d="{arc(cx, cy, r, a0, a1, r * squash)}" fill="none" stroke="#b197fc" stroke-width="10" stroke-linecap="round"/>' for r in radii)
    wide = ''.join(f'<path d="{arc(cx, cy, r, a0, a1, r * squash)}" fill="none" stroke="transparent" stroke-width="26" stroke-linecap="round"/>' for r in radii)
    return wide + bands


def er_dots(cx, cy, r, a0, a1, n, squash=1.15):
    pts = [(cx + (r + 9) * math.cos(math.radians(a0 + (a1 - a0) * k / (n - 1))), cy + (r + 9) * squash * math.sin(math.radians(a0 + (a1 - a0) * k / (n - 1)))) for k in range(n)]
    return ''.join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3.4" fill="#5f3dc4"/>' for x, y in pts)


def golgi(x, y, w=36):
    p = ''.join(f'<path d="M{x - w + i * 6} {y + i * 12}Q{x} {y + i * 12 - 22} {x + w - i * 6} {y + i * 12}" fill="none" stroke="#f59f00" stroke-width="8" stroke-linecap="round"/>' for i in range(4))
    return p + f'<circle cx="{x + w + 6}" cy="{y + 6}" r="5" fill="#ffc078"/><circle cx="{x - w - 4}" cy="{y + 24}" r="4" fill="#ffc078"/>'


def dots(points):
    return ''.join(f'<circle cx="{x}" cy="{y}" r="3.6" fill="#5f3dc4"/>' for x, y in points)


def lyso(x, y):
    return f'<circle cx="{x}" cy="{y}" r="12" fill="#c0eb75" stroke="#74b816" stroke-width="2.5"/><circle cx="{x - 4}" cy="{y - 3}" r="2.3" fill="#5c940d"/><circle cx="{x + 4}" cy="{y + 4}" r="2.3" fill="#5c940d"/>'


def vesicle(x, y, r=14):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#d0ebff" stroke="#74c0fc" stroke-width="2.5"/>'


def centrioles(x, y):
    tube = lambda: '<rect x="-15" y="-6" width="30" height="12" rx="3" fill="#ffe066" stroke="#e8a400" stroke-width="2"/><path d="M-7 -6v12M0 -6v12M7 -6v12" stroke="#e8a400" stroke-width="1.6"/>'
    return f'<g transform="translate({x} {y})"><g transform="rotate(-20)">{tube()}</g><g transform="translate(3 -2) rotate(70)">{tube()}</g></g>'


def org(i, inner, extra=''):
    return f'<g class="org" data-o="{i}"{extra}>{inner}</g>'


def animal(src):
    root = ET.parse(src).getroot()
    lay = el(root, 'layer1').get('transform')
    cell, nuc = el(root, 'path4138'), el(root, 'path4140')
    mitos = [(120, 115, -35), (325, 128, 80), (115, 313, -10), (375, 378, 75), (270, 465, 0), (345, 292, 30)]
    ribos = [(196, 300), (208, 311), (402, 150), (414, 160), (88, 232), (330, 425), (342, 434)]
    parts = [
        org('cytoplasm', f'<g transform="{lay}">{xml(cell, stroke="none")}</g>', ' data-base="1"'),
        org('membrane', f'<g transform="{lay}">{xml(cell, fill="none", stroke_width="16", stroke="transparent")}{xml(cell, fill="none")}</g>', ' style="pointer-events:stroke"'),
        org('nucleus', f'<g transform="{lay}">{xml(nuc)}</g><circle cx="190" cy="222" r="13" fill="#11575d"/>'),
        org('er', er(187, 220, (62, 78, 94), -55, 70) + er_dots(187, 220, 94, -55, 70, 12)),
        org('vacuole', vesicle(150, 440) + vesicle(418, 318, 12) + hits([(150, 440), (418, 318)])),
        org('golgi', golgi(285, 335) + hits([(285, 350)], 34)),
        org('mito', ''.join(mito(x, y, a) for x, y, a in mitos) + hits([(x, y) for x, y, _ in mitos])),
        org('lyso', lyso(215, 420) + lyso(400, 212) + hits([(215, 420), (400, 212)])),
        org('centri', centrioles(240, 118) + hits([(245, 112)])),
        org('ribo', dots(ribos) + hits([(202, 305), (408, 155), (88, 232), (336, 430)], 28)),
    ]
    return '0 0 496.6 560.4', parts


def plant(src):
    root = ET.parse(src).getroot()
    lay = el(root, 'layer1').get('transform')
    outer, inner, nuc, vac = el(root, 'rect4520'), el(root, 'rect4359'), el(root, 'path4140'), el(root, 'path6496')
    chloros = ''.join(xml(el(root, i)) for i in ('ellipse7556', 'ellipse7558', 'ellipse7560', 'ellipse7562', 'ellipse7564', 'ellipse7566'))
    mitos = [(85, 117, -35), (178, 92, 80), (70, 318, -10), (150, 485, 0), (304, 492, 30)]
    ribos = [(182, 332), (194, 342), (62, 392), (74, 400), (252, 165), (264, 172)]
    ix, iy = float(inner.get('x')), float(inner.get('y'))
    iw, ih = float(inner.get('width')), float(inner.get('height'))
    tx, ty = (float(v) for v in lay[lay.index('(') + 1:-1].split(','))
    mx, my, mw, mh = ix + tx + 6, iy + ty + 6, iw - 12, ih - 12
    parts = [
        org('wall', f'<g transform="{lay}">{xml(outer)}{xml(inner, fill="none")}</g>'),
        org('cytoplasm', f'<g transform="{lay}">{xml(inner, stroke="none")}</g>', ' data-base="1"'),
        org('membrane', f'<rect x="{mx:.1f}" y="{my:.1f}" width="{mw:.1f}" height="{mh:.1f}" rx="34" fill="none" stroke="transparent" stroke-width="14"/>'
                        f'<rect x="{mx:.1f}" y="{my:.1f}" width="{mw:.1f}" height="{mh:.1f}" rx="34" fill="none" stroke="#0088aa" stroke-width="3"/>', ' style="pointer-events:stroke"'),
        org('vacuole', f'<g transform="{lay}">{xml(vac)}</g>'),
        org('nucleus', f'<g transform="{lay}">{xml(nuc)}</g><circle cx="146" cy="228" r="12" fill="#11575d"/>'),
        org('er', er(142, 228, (64, 80), 15, 150, 1.0) + er_dots(142, 228, 80, 15, 150, 10, 1.0)),
        org('golgi', golgi(112, 360, 30) + hits([(112, 375)], 32)),
        org('chloro', f'<g transform="{lay}">{chloros}</g>'),
        org('mito', ''.join(mito(x, y, a, .85) for x, y, a in mitos) + hits([(x, y) for x, y, _ in mitos])),
        org('ribo', dots(ribos) + hits([(188, 337), (68, 396), (258, 168)], 28)),
    ]
    return '0 0 433.7 573.4', parts


CREDIT = ('Based on "Simple diagram of {0} cell (blank)" by domdomegg, CC BY 4.0, via Wikimedia Commons; '
          'mitochondria, ER, Golgi, ribosomes and other small parts added for Science Explorer')

a_src, p_src, out = sys.argv[1:4]
for name, (vb, parts) in (('animal', animal(a_src)), ('plant', plant(p_src))):
    svg = (f'<svg xmlns="{SVG}" viewBox="{vb}"><!-- {CREDIT.format(name)} -->'
           + ''.join(parts) + '</svg>')
    dst = os.path.join(out, f'cell-{name}.svg')
    open(dst, 'w', encoding='utf-8').write(svg)
    print(dst, len(svg) // 1024, 'KB')
