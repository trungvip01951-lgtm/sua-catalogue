# -*- coding: utf-8 -*-
"""Dựng catalogue PEROTAC - Cụm tăng áp biến tần 2IVT-MHI (anh Trung 17/12/2026), 4 trang A4 ngang.
Số liệu: 2IVT-MHI.xlsx (tao_du_lieu.py: sheet BO, QH — số SUY RA từ đường MHI đã duyệt). Biểu đồ: tools/ve_duong_cong.py (chart_<mã>.pdf, chart_tong.pdf).
Mã bán hàng 2IVT-xxxT (3~ 380–415 V) / 2IVT-xxxM (1~ 220–240 V) cạnh mã cụm MHI-xxxQ; bản M thủy lực giống bản T.
Dùng: python build_2ivt.py <gốc kho> <thư mục việc> <tệp ra>
"""
import sys, io, json, re
import numpy as np, pymupdf, openpyxl
R, W, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
HS = json.load(open(R + '/rules/HO_SO_HANG.json', encoding='utf-8'))
FR, FB = R + '/vendor/fonts/LiberationSans-Regular.ttf', R + '/vendor/fonts/LiberationSans-Bold.ttf'
def rgb(h): h = h.lstrip('#'); return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
WHITE = (1, 1, 1)
H = HS['hang']['PEROTAC']['mau']; NAVY, BLUE, BAND = rgb(H['chinh']), rgb(H['duong']), rgb(H['nen'])
TXT, GREY, LINE = rgb('1F3847'), rgb('5C6E78'), rgb('B9C9D3')
ML, MR = 34, 808
SERIES = '2IVT-MHI SERIES'
V1, V3 = '1~ 220–240 V', '3~ 380–415 V'
wb = openpyxl.load_workbook(W + '/2IVT-MHI.xlsx', data_only=True)
QH = {}
for r in wb['QH'].iter_rows(min_row=2, values_only=True): QH.setdefault(r[1], []).append((r[2], r[3]))
for k in QH: QH[k].sort()
BO = [dict(zip([c.value for c in wb['BO'][1]], r)) for r in wb['BO'].iter_rows(min_row=2, values_only=True)]
def g(v): return '%g' % v
def key(b): return b['ma_ban_T'][:-1]          # 2IVT-405
FEATURES = ['Two MHI horizontal multi-stage stainless steel pumps on a common base frame',
            'Alternating operation: one pump runs while the other stands by, the pumps take turns',
            'Parallel operation: both pumps run together at peak demand',
            'Frequency inverter control in a stainless steel control cabinet',
            'Stainless steel suction and discharge manifolds with flanged connections',
            'Isolation valves on the suction and discharge of each pump',
            'Pressure tank, pressure gauge and pressure sensor on the discharge manifold']
APPS = ['Water supply and pressure boosting', 'Apartment buildings, hotels and offices',
        'Air-conditioning and industrial circulation systems', 'Washing and sprinkler systems']
OPER = [('Approved fluids', 'Clean water'), ('Fluid temperature', '0–100 °C'), ('Max. suction lift', '8 m'),
        ('Max. pressure', '10 bar'), ('Protection class', 'IP54'), ('Power supply', f'{V3} (T) / {V1} (M), 50 Hz'),
        ('Number of pumps', '2 (alternating or parallel)')]
MATS = [('Casing', 'AISI 304 stainless steel'), ('Impeller', 'AISI 304 stainless steel'), ('Shaft', 'AISI 304 stainless steel'),
        ('Mechanical seal', 'Silicon carbide / graphite, resistant to 120 °C'), ('Manifolds', 'Stainless steel'),
        ('Control cabinet', 'Stainless steel')]

class Pg:
    def __init__(self, doc):
        self.p = doc.new_page(width=842, height=595)
        self.p.insert_font(fontname='LR', fontfile=FR); self.p.insert_font(fontname='LB', fontfile=FB)
        self.F = {False: pymupdf.Font(fontfile=FR), True: pymupdf.Font(fontfile=FB)}
    def tl(self, s, z, b=False): return self.F[b].text_length(s, z)
    def t(self, x, y, s, z, b=False, c=TXT, al='l'):
        w = self.tl(s, z, b); x = x - w if al == 'r' else (x - w / 2 if al == 'c' else x)
        self.p.insert_text((x, y), s, fontname='LB' if b else 'LR', fontsize=z, color=c); return w
    def wrap(self, s, z, w, b=False):
        out, cur = [], ''
        for wd in s.split():
            c = (cur + ' ' + wd).strip()
            if self.tl(c, z, b) <= w or not cur: cur = c
            else: out.append(cur); cur = wd
        return out + [cur]
    def rect(self, r, fill=None, col=None, w=0.5): self.p.draw_rect(pymupdf.Rect(r), color=col, fill=fill, width=w)
    def line(self, a, b, c, w=0.5): self.p.draw_line(a, b, color=c, width=w)
    def img(self, r, data, size):
        r = pymupdf.Rect(r); s = min(r.width / size[0], r.height / size[1]); w, h = size[0] * s, size[1] * s
        rr = pymupdf.Rect(r.x0 + (r.width - w) / 2, r.y0 + (r.height - h) / 2, r.x0 + (r.width + w) / 2, r.y0 + (r.height + h) / 2)
        self.p.insert_image(rr, stream=data); return rr

def head(pg, x, y, s, w):
    pg.t(x, y, s, 9.5, True, BLUE); pg.line((x, y + 4), (x + w, y + 4), BLUE, 0.6); return y + 18
def bullets(pg, x, y, w, items, z=9):
    for it in items:
        for k, ln in enumerate(pg.wrap(it, z, w - 9)):
            if k == 0: pg.p.draw_circle((x + 2.5, y - 3), 1.3, color=None, fill=BLUE)
            pg.t(x + 9, y, ln, z); y += z * 1.32
        y += 2
    return y
def kv(pg, x, y, w, rows, c1, z=9, lead=14, hdr=None):
    if hdr:
        pg.rect((x, y, x + w, y + 14), NAVY); pg.t(x + 4, y + 10, hdr[0], 7.8, True, WHITE); pg.t(x + c1, y + 10, hdr[1], 7.8, True, WHITE); y += 14
    for i, (a, b) in enumerate(rows):
        lines = pg.wrap(b, z, w - c1 - 4); h = lead * len(lines)
        if i % 2 == 0: pg.rect((x, y, x + w, y + h), BAND)
        pg.t(x + 4, y + lead - 4, a, z, True, NAVY)
        for k, ln in enumerate(lines): pg.t(x + c1, y + lead - 4 + k * lead, ln, z)
        y += h
    pg.rect((x, y - sum(lead * len(pg.wrap(b, z, w - c1 - 4)) for _, b in rows), x + w, y), None, LINE, 0.4)
    return y
def frame(pg, doc_logo, title, sub, n, tot):
    pg.rect((200, 0, 842, 64), BAND); pg.img((ML, 10, ML + 150, 54), *doc_logo)
    pg.t(214, 44, '2IVT-MHI', 26, True, NAVY)
    pg.t(MR, 30, title, 11, True, NAVY, 'r'); pg.t(MR, 46, sub, 9, False, TXT, 'r')
    pg.line((0, 64), (842, 64), BLUE, 1)
    y = 595 - 22; pg.line((ML, y - 12), (MR, y - 12), rgb('C9D6DE'), 0.5)
    pg.t(ML, y, f'PEROTAC  /  {SERIES}', 7.5, True, GREY); pg.t(MR, y, f'{n:02d} / {tot:02d}', 7.5, False, GREY, 'r')
    pg.t(421, y, '2IVT-MHI  ·  twin-pump booster set with frequency inverter', 7.5, False, GREY, 'c')

def grid_table(pg, x, y, cols, rows, head_h=26, row_h=15, z=8.5):
    """PEROTAC: kẻ đầy đủ, mảnh. cols: [(tên dòng 1, tên dòng 2, rộng, căn)]"""
    w = sum(c[2] for c in cols)
    pg.rect((x, y, x + w, y + head_h), NAVY)
    xx = x
    for a, b, cw, al in cols:
        cx = xx + cw / 2
        pg.t(cx, y + 11, a, 7.6, True, WHITE, 'c'); pg.t(cx, y + 21, b, 7, False, WHITE, 'c'); xx += cw
    y0 = y; y += head_h
    for i, row in enumerate(rows):
        if i % 2 == 1: pg.rect((x, y, x + w, y + row_h), BAND)
        xx = x
        for k, ((a, b, cw, al), v) in enumerate(zip(cols, row)):
            if al == 'l': pg.t(xx + 5, y + row_h - 4.3, v, z, k == 0, NAVY if k == 0 else TXT)
            else: pg.t(xx + cw / 2, y + row_h - 4.3, v, z, k == 0, NAVY if k == 0 else TXT, 'c')
            xx += cw
        y += row_h
    xx = x
    for c in cols[:-1]: xx += c[2]; pg.line((xx, y0 + head_h), (xx, y), LINE, 0.4)
    for yy in [y0 + head_h + row_h * i for i in range(1, len(rows))]: pg.line((x, yy), (x + w, yy), LINE, 0.4)
    pg.rect((x, y0, x + w, y), None, LINE, 0.4)
    return y

def qh_table(pg, x, y, w, m):
    one = dict(QH[f'{m} 1 pump']); two = dict(QH[f'{m} 2 pumps'])
    qs = sorted(set(two) | {max(one)})
    # H tại Q của 2 bơm lấy từ chính sheet QH; cột Qmax 1 bơm cho hàng 2 bơm: điểm có trong bảng 2 bơm hay không
    one_q = sorted(one)
    c0 = 62; cw = (w - c0) / len(qs)
    pg.rect((x, y, x + w, y + 26), NAVY)
    pg.t(x + 5, y + 11, 'Q  m³/h', 7.6, True, WHITE); pg.t(x + 5, y + 21, 'Q  l/min', 7, False, WHITE)
    for i, q in enumerate(qs):
        cx = x + c0 + cw * i + cw / 2
        pg.t(cx, y + 11, g(q), 7.6, True, WHITE, 'c'); pg.t(cx, y + 21, g(round(q * 1000 / 60)), 7, False, WHITE, 'c')
    y0 = y; y += 26
    for j, (lab, d) in enumerate([('1 pump', one), ('2 pumps', two)]):
        if j == 1: pg.rect((x, y, x + w, y + 15), BAND)
        pg.t(x + 5, y + 10.7, lab, 8.3, True, NAVY)
        for i, q in enumerate(qs):
            v = d.get(q)
            s = '–' if v is None else g(round(v, 1))
            pg.t(x + c0 + cw * i + cw / 2, y + 10.7, s, 8.3, False, TXT, 'c')
        y += 15
    for i in range(len(qs) + 1): xx = x + c0 + cw * i if i else x + c0; pg.line((xx, y0 + 26), (xx, y), LINE, 0.4)
    pg.line((x, y0 + 41), (x + w, y0 + 41), LINE, 0.4); pg.rect((x, y0, x + w, y), None, LINE, 0.4)
    pg.t(x, y + 13, 'H (m) at Q. "–" = outside the operating range of one pump.', 9, False, GREY)
    return y + 13


def chart(pg, x, y, path, w):
    d = pymupdf.open(path); cut = [wd[1] for wd in d[0].get_text('words') if wd[4] == 'Curves'][0] - 4
    d[0].add_redact_annot(pymupdf.Rect(0, cut, w, d[0].rect.height)); d[0].apply_redactions(images=0, graphics=0)
    d = pymupdf.open('pdf', d.tobytes())
    r = pymupdf.Rect(x, y, x + w, y + cut + 2); pg.p.show_pdf_page(r, d, 0, clip=pymupdf.Rect(0, -2, w, cut))
    return d, r

def rated(pg, d, r, b):
    wd = d[0].get_text('words'); qrow = [w for w in wd if w[4] == '(m³/h)'][0]
    xs = [((w[0] + w[2]) / 2, float(w[4])) for w in wd if abs(w[1] - qrow[1]) < 2 and w[4].replace('.', '').isdigit()]
    ax, bx = np.polyfit([v for _, v in xs], [p for p, _ in xs], 1)
    curves = sorted([dr for dr in d[0].get_drawings() if len(dr['items']) > 20 and (dr.get('width') or 0) >= 1.5], key=lambda dr: dr['rect'].x1)
    for q, cv in zip((b['q_dm'], 2 * b['q_dm']), curves):
        pts = [it[1] for it in cv['items']] + [cv['items'][-1][2]]; X = ax * q + bx
        for a_, b_ in zip(pts, pts[1:]):
            if a_.x <= X <= b_.x: Y = a_.y + (b_.y - a_.y) * (X - a_.x) / (b_.x - a_.x); break
        pg.p.draw_circle((r.x0 + X, r.y0 + 1 + Y), 2.6, color=NAVY, fill=WHITE, width=1)

def main():
    src = pymupdf.open(R + '/CATALOG SUA/CATALOGUE DA DUYET/PEROTAC/PEROTAC - Bơm trục ngang MHI.pdf')
    x = src[0].get_images(full=True)[0][0]; info = src.extract_image(x); LOGO = (info['image'], (info['width'], info['height']))
    ph = open(W + '/img/MHI-Q_PEROTAC_v4.jpg', 'rb').read()
    import PIL.Image as I; PH = (ph, I.open(io.BytesIO(ph)).size)
    doc = pymupdf.open(); tot = 4
    SUB = f'2 × MHI pumps  |  {V3} (T)  ·  {V1} (M)  |  50 Hz'
    # ---- trang 1: tổng quan
    pg = Pg(doc)
    frame(pg, LOGO, 'TWIN-PUMP BOOSTER SET WITH FREQUENCY INVERTER', SUB, 1, tot)
    pg.img((ML, 76, 300, 342), *PH)
    pg.t(167, 356, '2 × MHI  ·  alternating / parallel operation', 9, False, GREY, 'c')
    y = head(pg, ML, 378, 'OPERATING MODES', 266)
    for t1, t2 in [('Alternating', 'One pump runs, the other stands by; the two pumps take turns.'),
                   ('Parallel', 'Both pumps run together for higher flow at peak demand.')]:
        pg.t(ML, y, t1, 9, True, NAVY)
        L = pg.wrap(t2, 9, 266 - 64)
        for k, ln in enumerate(L): pg.t(ML + 64, y + k * 12, ln, 9)
        y += 12 * len(L) + 6
    y = head(pg, 318, 86, 'FEATURES', 230); y = bullets(pg, 318, y, 230, FEATURES)
    y = head(pg, 318, y + 8, 'APPLICATION SCOPE', 230); bullets(pg, 318, y, 230, APPS)
    y = head(pg, 566, 86, 'OPERATING DATA', MR - 566); y = kv(pg, 566, y - 8, MR - 566, OPER, 100)
    y = head(pg, 566, y + 18, 'MATERIALS', MR - 566); kv(pg, 566, y - 8, MR - 566, MATS, 100, hdr=('COMPONENT', 'MATERIAL'))
    y = head(pg, ML, 458, 'MODEL RANGE', MR - ML)
    cols = [('MODEL  ' + V3, '', 150, 'l'), ('MODEL  ' + V1, '', 150, 'l'), ('PUMP SET', '', 92, 'c'), ('PUMPS', '', 92, 'c'),
            ('P2 total', 'kW', 70, 'c'), ('H max', 'm', 70, 'c'), ('Q max 2 pumps', 'm³/h', 150, 'c')]
    rows = [[b['ma_ban_T'], b['ma_ban_M'], b['ma_cum'], b['bom'], f"2 × {g(b['p2_kw_1bom'])}", g(b['hmax']), g(b['qmax_2'])] for b in BO]
    grid_table(pg, ML, y - 8, cols, rows)
    # ---- trang 2: thông số + biểu đồ chọn bơm
    pg = Pg(doc)
    frame(pg, LOGO, 'TECHNICAL DATA', SUB, 2, tot)
    y = head(pg, ML, 86, 'TECHNICAL DATA', MR - ML)
    cols = [('MODEL', '', 126, 'l'), ('POWER SUPPLY', '50 Hz', 70, 'c'), ('PUMPS', '', 62, 'c'), ('P2 per pump', 'kW', 50, 'c'),
            ('P2 total', 'kW', 44, 'c'), ('H max', 'm', 38, 'c'), ('Rated 1 pump', 'Q m³/h / H m', 64, 'c'), ('Rated 2 pumps', 'Q m³/h / H m', 64, 'c'),
            ('Q max 1 pump', 'm³/h', 60, 'c'), ('Q max 2 pumps', 'm³/h', 60, 'c'), ('Inlet / outlet', 'DN', 70, 'c'), ('Set pressure', 'bar', 66, 'c')]
    rows = []
    for b in BO:
        for code, v in ((b['ma_ban_T'], V3), (b['ma_ban_M'], V1)):
            rows.append([f"{code} ({b['ma_cum']})", v, b['bom'], g(b['p2_kw_1bom']), g(2 * b['p2_kw_1bom']), g(b['hmax']),
                         f"{g(b['q_dm'])} / {g(b['h_dm'])}", f"{g(2 * b['q_dm'])} / {g(b['h_dm'])}", g(b['qmax_1']), g(b['qmax_2']),
                         f"DN{b['hut']} / DN{b['xa']}", '%.1f' % b['ap_cai_dat_bar']])
    y = grid_table(pg, ML, y - 8, cols, rows, z=8.2)
    y0 = y + 22
    yy = head(pg, ML, y0, 'SELECTION CHART  ·  1 PUMP RUNNING (ALTERNATING OPERATION)', 470)
    d, r = chart(pg, ML, yy, W + '/chart_tong.pdf', 470)
    xr = ML + 470 + 24; wr = MR - xr
    yy = head(pg, xr, y0, 'MODEL CODE', wr)
    for a, b_ in [('2IVT', 'twin-pump booster set with frequency inverter'), ('405 / 803 / 804 / 1604', 'MHI pump size (2 × MHI-405 …)'),
                  ('T', V3 + ', 50 Hz'), ('M', V1 + ', 50 Hz'), ('(MHI-405Q …)', 'pump set code')]:
        pg.t(xr, yy, a, 9, True, NAVY); L = pg.wrap(b_, 9, wr - 8)
        for k, ln in enumerate(L): pg.t(xr + 8, yy + 12 + k * 12, ln, 9)
        yy += 12 * (len(L) + 1) + 5
    yy = head(pg, xr, yy + 10, 'NOTES', wr)
    for s in ['T and M versions have the same hydraulic data; only the power supply differs.',
              '1 pump: data of one MHI pump. 2 pumps: both pumps in parallel, flow doubled at the same head.',
              'Rated point and pressure setting as in the MHI / IVT-MHI catalogue.']:
        for k, ln in enumerate(pg.wrap(s, 9, wr - 9)):
            if k == 0: pg.p.draw_circle((xr + 2.5, yy - 3), 1.3, color=None, fill=BLUE)
            pg.t(xr + 9, yy, ln, 9, False, TXT); yy += 12
        yy += 3
    # ---- trang 3–4: đường đặc tính, 2 cụm mỗi trang
    for n, part in ((3, BO[:2]), (4, BO[2:])):
        pg = Pg(doc)
        frame(pg, LOGO, 'PERFORMANCE CURVES', '  ·  '.join(f"{b['ma_ban_T']} / {b['ma_ban_M']}" for b in part) + '  |  50 Hz', n, tot)
        y = head(pg, ML, 86, 'PERFORMANCE CURVES  ·  1 PUMP AND 2 PUMPS IN PARALLEL', MR - ML) + 4
        cw = 380
        for i, b in enumerate(part):
            x = ML + i * (MR - ML - cw); t1 = f"{b['ma_ban_T']}  ·  {b['ma_ban_M']}"
            pg.t(x, y, t1, 10, True, NAVY); pg.t(x + pg.tl(t1, 10, True) + 6, y, f"({b['ma_cum']})  ·  {b['bom']}  ·  2 × {g(b['p2_kw_1bom'])} kW", 9, False, GREY)
            d, r = chart(pg, x, y + 8, W + f"/chart_{key(b)[5:]}.pdf", cw)
            rated(pg, d, r, b)
            yy = qh_table(pg, x, r.y1 + 8, cw, key(b))
        for k, ln in enumerate(pg.wrap('Curves at 50 Hz, clean water at 20 °C, kinematic viscosity 1 mm²/s. T and M versions: same curve. "2 pumps" = both pumps running in parallel at the same head. Circle = rated point. Typical values, not guaranteed.', 9, MR - ML)):
            pg.t(ML, yy + 22 + k * 12, ln, 9, False, GREY)
    canon = {}
    for p in doc:
        for f in p.get_fonts(full=True):
            if f[4] in ('LR', 'LB'): canon[f[3].split('+')[-1]] = f[0]
    for x in range(1, doc.xref_length()):
        for kk in ('Resources/Font', 'Font'):
            try: t, v = doc.xref_get_key(x, kk)
            except Exception: continue
            if t != 'dict': continue
            def rep(mm):
                fx = int(mm.group(2)); base = doc.xref_get_key(fx, 'BaseFont')[1].lstrip('/').split('+')[-1]
                return f'/{mm.group(1)} {canon.get(base, fx)} 0 R'
            nv = re.sub(r'/([\w.-]+)\s+(\d+)\s+0\s+R', rep, v)
            if nv != v: doc.xref_set_key(x, kk, nv)
    doc.set_metadata({'title': 'PEROTAC - 2IVT-MHI twin-pump booster set with frequency inverter', 'author': 'PEROTAC'})
    doc.subset_fonts(); doc.save(OUT, garbage=4, deflate=True)
main()
