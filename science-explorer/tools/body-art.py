"""Builds art/body.svg, the tappable body picture, from Mikael Häggström's public-domain
"Girl diagram template.svg" on Wikimedia Commons:
https://commons.wikimedia.org/wiki/File:Girl_diagram_template.svg

  python3 tools/body-art.py Girl_diagram_template.svg art/body.svg

Keeps only the layers the Body topic uses, wraps each in <g class="org" data-b="…">,
drops the labels, and re-encodes the embedded PNGs and GIFs as smaller WebP (needs ImageMagick)."""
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


def webp(data_uri):
    raw = base64.b64decode(data_uri.split(',', 1)[1])
    with tempfile.TemporaryDirectory() as d:
        src, dst = os.path.join(d, 'in'), os.path.join(d, 'out.webp')
        open(src, 'wb').write(raw)
        subprocess.run(['magick', src + '[0]', '-resize', f'{MAX_PX}x{MAX_PX}>', '-quality', '78', '-define', 'webp:alpha-quality=90', dst], check=True)
        return 'data:image/webp;base64,' + base64.b64encode(open(dst, 'rb').read()).decode()


def main(src, out):
    root = ET.parse(src).getroot()
    by_id = {e.get('id'): e for e in root.iter() if e.get('id')}
    defs = ''.join(ET.tostring(d, encoding='unicode') for d in root.findall(f'{{{SVG}}}defs'))
    parts = []
    for organ, ids in ORGANS:
        inner = ''.join(ET.tostring(by_id[i], encoding='unicode') for i in ids)
        cls = 'org base' if organ == 'skin' else 'org'
        parts.append(f'<g class="{cls}" data-b="{organ}">{inner}</g>')
        if organ == 'brain':
            parts.append(f'<g class="org" data-b="ears">{EARS}</g>')
    body = ''.join(parts)
    body = re.sub(r'(?:xlink:)?href="(data:image/[^"]+)"', lambda m: f'href="{webp(m.group(1))}"', body)
    body = re.sub(r'\s(?:inkscape|sodipodi):[\w-]+="[^"]*"', '', body)
    svg = (f'<svg xmlns="{SVG}" xmlns:xlink="{XL}" viewBox="540 330 1780 2750">'
           f'<!-- Girl diagram template by Mikael Häggström, public domain, via Wikimedia Commons -->{defs}{body}</svg>')
    open(out, 'w', encoding='utf-8').write(svg)
    print(out, len(svg) // 1024, 'KB')


main(*sys.argv[1:3])
