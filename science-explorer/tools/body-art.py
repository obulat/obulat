"""Builds art/body.svg, the tappable body picture.

  python3 tools/body-art.py SRC_DIR art/body.svg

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
    ('intestines', ['image2224-4']),
    ('kidneys', ['image6280']),
    ('stomach', ['image3706']),
    ('liver', ['image10296']),
    ('lungs', ['image7849']),
    ('heart', ['image3855']),
    ('brain', ['image2204']),
    ('eyes', ['g1641']),
]
# the girl's hair covers her ears, so they are drawn here
EARS = ('<path d="M1228 760c-40 0-58 40-50 92 8 50 40 80 70 76z M1830 760c40 0 58 40 50 92-8 50-40 80-70 76z" '
        'fill="#d9925f" stroke="#b06a3a" stroke-width="10"/>')
MAX_PX = 700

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
        inner = more.get(organ, '') + ''.join(ET.tostring(by_id[i], encoding='unicode') for i in ids)
        cls = 'org base' if organ == 'skin' else 'org'
        parts.append(f'<g class="{cls}" data-b="{organ}">{inner}</g>')
        if organ == 'brain':
            parts.append(f'<g class="org" data-b="ears">{EARS}</g>')
    body = re.sub(r'(?:xlink:)?href="(data:image/[^"]+)"', lambda m: f'href="{webp(m.group(1))}"', defs + f'<defs>{extra_defs}</defs>' + ''.join(parts))
    body = re.sub(r'\s(?:inkscape|sodipodi):[\w-]+="[^"]*"', '', body)
    svg = (f'<svg xmlns="{SVG}" xmlns:xlink="{XL}" viewBox="540 330 1780 4150">'
           '<!-- Girl diagram template, leg bones and hip bone by Mikael Häggström, public domain; '
           'muscles of the trunk and legs from OpenStax Anatomy and Physiology, CC BY 4.0; all via Wikimedia Commons -->'
           f'{body}</svg>')
    open(out, 'w', encoding='utf-8').write(svg)
    print(out, len(svg) // 1024, 'KB')


main(*sys.argv[1:3])
