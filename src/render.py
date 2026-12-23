import os
import cairosvg
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ASSETS = os.path.join(ROOT, 'src', 'assets')
OUT = os.path.join(ROOT, 'output')
TMP = os.path.join(ROOT, 'work', 'tmp')
os.makedirs(OUT, exist_ok=True)
os.makedirs(TMP, exist_ok=True)

W, H = 1772, 1181  # 150 x 100 mm @ 300 dpi
A4_W, A4_H = 2480, 3508  # 210 x 297 mm @ 300 dpi

F_HEAVY = '/usr/share/fonts/luskyle-fonts/AlibabaPuHuiTi-3/AlibabaPuHuiTi-3-105-Heavy/AlibabaPuHuiTi-3-105-Heavy.otf'
F_BOLD = '/usr/share/fonts/luskyle-fonts/AlibabaPuHuiTi-3/AlibabaPuHuiTi-3-85-Bold/AlibabaPuHuiTi-3-85-Bold.ttf'
F_MED = '/usr/share/fonts/luskyle-fonts/AlibabaPuHuiTi-3/AlibabaPuHuiTi-3-65-Medium/AlibabaPuHuiTi-3-65-Medium.otf'
F_LATB = '/usr/share/fonts/truetype/msttcorefonts/Arial_Bold.ttf'

HEADLINE_DARK = '碰一碰，'
HEADLINE_ACCENT = '即刻体验'

DESIGNS = {
    'nfc-card-01-minimal-white': {
        'bg': '#FAFCFF',
        'headline': ('#0F2238', '#1E88F5'),
        'brand': ('#0F2238', '#93A6BB'),
        'panel': (255, 255, 255, 255),
        'panel_outline': (224, 234, 245, 255),
        'zone_fill': (241, 247, 254, 255),
        'zone_ring': (198, 220, 242, 255),
        'ink': '#122840',
        'sub': '#5E7A97',
        'use_white': False,
    },
    'nfc-card-02-deep-navy': {
        'bg': None,
        'headline': ('#FFFFFF', '#5AC8FF'),
        'brand': ('#FFFFFF', '#7FA4CB'),
        'panel': (255, 255, 255, 14),
        'panel_outline': (124, 190, 255, 66),
        'zone_fill': (76, 160, 255, 34),
        'zone_ring': (120, 200, 255, 120),
        'ink': '#FFFFFF',
        'sub': '#A6C5E4',
        'use_white': True,
    },
    'nfc-card-03-medical-aqua': {
        'bg': None,
        'headline': ('#0D3341', '#0F94A8'),
        'brand': ('#0D3341', '#6E99A4'),
        'panel': (255, 255, 255, 244),
        'panel_outline': (179, 227, 235, 255),
        'zone_fill': (229, 246, 250, 255),
        'zone_ring': (178, 224, 233, 255),
        'ink': '#0D3341',
        'sub': '#4F7B87',
        'use_white': False,
        'apple_panel': (13, 113, 132, 255),
    },
}


def f(path, size):
    return ImageFont.truetype(path, size)


def svg_png(svg, size, name):
    path = os.path.join(TMP, name + '.png')
    cairosvg.svg2png(bytestring=svg.encode(), write_to=path,
                     output_width=size, output_height=size)
    return Image.open(path).convert('RGBA')


def platform_svg(name, size, color):
    with open(os.path.join(ASSETS, name + '.svg'), encoding='utf-8') as fh:
        svg = fh.read()
    svg = svg.replace('currentColor', color)
    svg = svg.replace('<path ', '<path fill="%s" ' % color, 1)
    svg = svg.replace('<svg ', '<svg width="%d" height="%d" ' % (size, size), 1)
    return svg


def nfc_svg(size, color, stroke=4.6):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" viewBox="0 0 64 64">'
        f'<g fill="none" stroke="{color}" stroke-width="{stroke}" stroke-linecap="round" stroke-linejoin="round">'
        '<rect x="12" y="20" width="22" height="24" rx="6"/>'
        '<path d="M41 25c2.8 2.4 4.4 4.8 4.4 7s-1.6 4.6-4.4 7"/>'
        '<path d="M47.5 19.2c4.7 4.1 7.5 8.2 7.5 12.8s-2.8 8.7-7.5 12.8" opacity=".55"/>'
        '</g></svg>'
    )


def rounded_panel(img, box, radius, fill, outline, width=3, shadow=None):
    x1, y1, x2, y2 = box
    w, h = x2 - x1, y2 - y1
    if shadow:
        dx, dy, blur, opacity = shadow
        sh = Image.new('RGBA', (w + blur * 4, h + blur * 4), (0, 0, 0, 0))
        ImageDraw.Draw(sh).rounded_rectangle(
            (blur * 2, blur * 2, blur * 2 + w - 1, blur * 2 + h - 1),
            radius=radius, fill=(18, 52, 96, opacity))
        sh = sh.filter(ImageFilter.GaussianBlur(blur))
        img.alpha_composite(sh, (x1 - blur * 2 + dx, y1 - blur * 2 + dy))
    layer = Image.new('RGBA', (w * 2, h * 2), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    d.rounded_rectangle((0, 0, w * 2 - 1, h * 2 - 1), radius=radius * 2, fill=fill)
    d.rounded_rectangle((0, 0, w * 2 - 1, h * 2 - 1), radius=radius * 2,
                        outline=outline, width=width * 2)
    img.alpha_composite(layer.resize((w, h), Image.LANCZOS), (x1, y1))


def gradient_bg(stops):
    img = Image.new('RGBA', (W, H))
    px = img.load()
    for y in range(H):
        ty = y / (H - 1)
        for x in range(W):
            t = 0.6 * ty + 0.4 * (x / (W - 1))
            idx = 0
            while idx < len(stops) - 2 and t > stops[idx + 1][0]:
                idx += 1
            t0, c0 = stops[idx]
            t1, c1 = stops[idx + 1]
            k = (t - t0) / (t1 - t0) if t1 != t0 else 0
            px[x, y] = tuple(int(c0[i] + (c1[i] - c0[i]) * k) for i in range(3)) + (255,)
    return img


def brand_header(img, ink, sub):
    icon = Image.open(os.path.join(ASSETS, 'app_icon_clean.png')).convert('RGBA').resize((94, 94), Image.LANCZOS)
    img.alpha_composite(icon, (104, 76))
    d = ImageDraw.Draw(img)
    d.text((220, 80), '血管管家', font=f(F_HEAVY, 46), fill=ink)
    d.text((223, 148), 'V A S C U L A R   C A R E', font=f(F_LATB, 14), fill=sub)


def headline(d, y, dark, accent, size=112):
    font = f(F_HEAVY, size)
    box_a = d.textbbox((0, 0), HEADLINE_DARK, font=font)
    box_b = d.textbbox((0, 0), HEADLINE_ACCENT, font=font)
    wa, wb = box_a[2] - box_a[0], box_b[2] - box_b[0]
    gap = int(size * 0.14)
    x = (W - (wa + gap + wb)) / 2
    top = min(box_a[1], box_b[1])
    d.text((x - box_a[0], y - top), HEADLINE_DARK, font=font, fill=dark)
    d.text((x + wa + gap - box_b[0], y - top), HEADLINE_ACCENT, font=font, fill=accent)


def platform_block(img, cx, cy, kind, fill, ring, ink, sub, use_white=False):
    layer = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    r = 228
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=fill)
    for i in range(0, 40, 2):
        a0 = 360 * i / 40
        a1 = 360 * (i + 1) / 40 - 1.2
        d.arc((cx - r - 14, cy - r - 14, cx + r + 14, cy + r + 14), a0, a1, fill=ring, width=3)
    img.alpha_composite(layer)

    size = 96 if kind == 'android' else 104
    icon = svg_png(platform_svg(kind, size, ink), size, f'{kind}_{"w" if use_white else "d"}')
    img.alpha_composite(icon, (int(cx - size / 2), int(cy - 138)))
    d = ImageDraw.Draw(img)
    label = 'Android' if kind == 'android' else 'iPhone'
    d.text((cx, cy - 20), label, font=f(F_BOLD, 92), fill=ink, anchor='ma')

    ns = 30
    label_sub = '轻触下载'
    sub_font = f(F_MED, 30)
    text_w = d.textlength(label_sub, font=sub_font)
    x0 = cx - (ns + 10 + text_w) / 2
    nfc = svg_png(nfc_svg(ns, sub, 4.6), ns, f'nfc_{kind}_{"w" if use_white else "d"}')
    img.alpha_composite(nfc, (int(x0), int(cy + 104)))
    d = ImageDraw.Draw(img)
    d.text((x0 + ns + 10, cy + 105), label_sub, font=sub_font, fill=sub)


def save(img, name):
    img.save(os.path.join(OUT, name + '.png'), dpi=(300, 300))


def crop_marks(d, x, y):
    offset, length, color, width = 8, 38, (154, 166, 181, 255), 2
    for cx in (x, x + W):
        for cy in (y, y + H):
            sx = -1 if cx == x else 1
            sy = -1 if cy == y else 1
            d.line((cx + sx * offset, cy, cx + sx * (offset + length), cy), fill=color, width=width)
            d.line((cx, cy + sy * offset, cx, cy + sy * (offset + length)), fill=color, width=width)


def a4_sheet(card_path):
    page = Image.new('RGBA', (A4_W, A4_H), (255, 255, 255, 255))
    card = Image.open(card_path).convert('RGBA')
    x = (A4_W - W) // 2
    gap = (A4_H - 2 * H) // 3
    ys = [gap, gap + H + gap]
    for y in ys:
        page.alpha_composite(card, (x, y))
    d = ImageDraw.Draw(page)
    for y in ys:
        crop_marks(d, x, y)
    note = '150 × 100 mm  ·  请以 100% 实际比例打印，并沿角线裁切'
    d.text((A4_W // 2, 3335), note, font=f(F_MED, 32), fill=(160, 174, 189, 255), anchor='ma')
    return page.convert('RGB')


def render_white(name):
    cfg = DESIGNS[name]
    img = Image.new('RGBA', (W, H), (250, 252, 255, 255))
    wash = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    wd = ImageDraw.Draw(wash)
    wd.ellipse((-520, -520, 720, 720), fill=(45, 144, 247, 20))
    wd.ellipse((1200, 700, 2300, 1550), fill=(45, 144, 247, 14))
    img.alpha_composite(wash.filter(ImageFilter.GaussianBlur(160)))
    brand_header(img, *cfg['brand'])
    d = ImageDraw.Draw(img)
    headline(d, 238, *cfg['headline'])
    rounded_panel(img, (104, 448, 858, 1058), 48, cfg['panel'], cfg['panel_outline'], shadow=(0, 14, 30, 22))
    rounded_panel(img, (914, 448, 1668, 1058), 48, cfg['panel'], cfg['panel_outline'], shadow=(0, 14, 30, 22))
    platform_block(img, 481, 742, 'android', cfg['zone_fill'], cfg['zone_ring'], cfg['ink'], cfg['sub'])
    platform_block(img, 1291, 742, 'apple', cfg['zone_fill'], cfg['zone_ring'], cfg['ink'], cfg['sub'])
    save(img, name)


def render_navy(name):
    cfg = DESIGNS[name]
    img = gradient_bg([(0.0, (7, 22, 46)), (0.5, (10, 34, 66)), (1.0, (6, 20, 42))])
    glow = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse((-420, -520, 760, 660), fill=(32, 128, 255, 92))
    gd.ellipse((1240, 700, 2320, 1580), fill=(0, 170, 220, 48))
    img.alpha_composite(glow.filter(ImageFilter.GaussianBlur(180)))
    grid = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    dg = ImageDraw.Draw(grid)
    for x in range(0, W, 80):
        dg.line((x, 0, x, H), fill=(130, 190, 255, 7), width=1)
    for y in range(0, H, 80):
        dg.line((0, y, W, y), fill=(130, 190, 255, 7), width=1)
    img.alpha_composite(grid)
    brand_header(img, *cfg['brand'])
    d = ImageDraw.Draw(img)
    headline(d, 238, *cfg['headline'])
    rounded_panel(img, (104, 448, 858, 1058), 48, cfg['panel'], cfg['panel_outline'])
    rounded_panel(img, (914, 448, 1668, 1058), 48, cfg['panel'], cfg['panel_outline'])
    platform_block(img, 481, 742, 'android', cfg['zone_fill'], cfg['zone_ring'], cfg['ink'], cfg['sub'], use_white=True)
    platform_block(img, 1291, 742, 'apple', cfg['zone_fill'], cfg['zone_ring'], cfg['ink'], cfg['sub'], use_white=True)
    save(img, name)


def render_aqua(name):
    cfg = DESIGNS[name]
    img = gradient_bg([(0.0, (238, 250, 252)), (0.5, (222, 244, 249)), (1.0, (207, 234, 244))])
    wash = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    wd = ImageDraw.Draw(wash)
    wd.ellipse((-450, -460, 700, 600), fill=(70, 190, 224, 56))
    wd.ellipse((1200, 650, 2280, 1600), fill=(70, 140, 240, 38))
    img.alpha_composite(wash.filter(ImageFilter.GaussianBlur(170)))
    brand_header(img, *cfg['brand'])
    d = ImageDraw.Draw(img)
    headline(d, 238, *cfg['headline'])
    rounded_panel(img, (104, 448, 858, 1058), 48, cfg['panel'], cfg['panel_outline'], shadow=(0, 12, 28, 20))
    rounded_panel(img, (914, 448, 1668, 1058), 48, cfg['apple_panel'], cfg['apple_panel'], shadow=(0, 14, 32, 30))
    platform_block(img, 481, 742, 'android', cfg['zone_fill'], cfg['zone_ring'], cfg['ink'], cfg['sub'])
    platform_block(img, 1291, 742, 'apple', (255, 255, 255, 30), (255, 255, 255, 86), '#FFFFFF', '#CFF1F5', use_white=True)
    save(img, name)


def write_pdf():
    files = [
        'nfc-card-01-minimal-white.png',
        'nfc-card-02-deep-navy.png',
        'nfc-card-03-medical-aqua.png',
    ]
    imgs = [Image.open(os.path.join(OUT, f)).convert('RGB') for f in files]
    imgs[0].save(os.path.join(OUT, 'nfc-card-print-150x100mm.pdf'),
                 save_all=True, append_images=imgs[1:], resolution=300.0)

    a4_files = []
    for style, label in [
        ('nfc-card-01-minimal-white', '01-minimal-white'),
        ('nfc-card-02-deep-navy', '02-deep-navy'),
        ('nfc-card-03-medical-aqua', '03-medical-aqua'),
    ]:
        sheet = a4_sheet(os.path.join(OUT, style + '.png'))
        png_path = os.path.join(OUT, 'A4-' + label + '.png')
        pdf_path = os.path.join(OUT, 'A4-' + label + '.pdf')
        sheet.save(png_path, dpi=(300, 300))
        sheet.save(pdf_path, resolution=300.0)
        a4_files.append(sheet)

    a4_files[0].save(os.path.join(OUT, 'A4-all-styles-3pages.pdf'),
                     save_all=True, append_images=a4_files[1:], resolution=300.0)


if __name__ == '__main__':
    render_white('nfc-card-01-minimal-white')
    render_navy('nfc-card-02-deep-navy')
    render_aqua('nfc-card-03-medical-aqua')
    write_pdf()
    print('done')
