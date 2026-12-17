# -*- coding: utf-8 -*-
"""Dựng catalogue cụm tăng áp biến tần 2IVT-MHI cho REDPUMP (A4 ngang, cột tối trái) và AQUARIS (A4 dọc, Lato, dải cờ Ý)
— anh Trung 17/12/2026 "cho a cả redpump và aquaris". Cùng nội dung bản PEROTAC (build_2ivt.py), giao diện theo rules/HO_SO_HANG.json.
Số liệu: 2IVT-MHI.xlsx (tao_du_lieu.py). Biểu đồ: tools/ve_duong_cong.py --hang <HÃNG> (RP/, AQ/).
Dùng: python build_hang.py <gốc kho> <thư mục việc> REDPUMP|AQUARIS <tệp ra>
"""
import sys, io, re, json
import numpy as np, pymupdf, openpyxl
R, W, HANG, OUT = sys.argv[1:5]
HS = json.load(open(R + '/rules/HO_SO_HANG.json', encoding='utf-8'))['hang'][HANG]
def rgb(h): h = h.lstrip('#'); return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
WHITE = (1, 1, 1)
if HANG == 'REDPUMP':
    FR, FB = R + '/vendor/fonts/LiberationSans-Regular.ttf', R + '/vendor/fonts/LiberationSans-Bold.ttf'
    PW, PH_ = 842, 595
    DARK, RED, NEN = rgb(HS['mau']['chinh']), rgb(HS['mau']['nhan']), rgb(HS['mau']['nen'])
    TXT, GREY, LIGHT, PINK, LINE, ZEBRA = rgb('222428'), rgb('595D63'), rgb('C9CDD2'), rgb('E8767B'), rgb('D9D4D1'), rgb('F1EEEC')
    CD = 'RP'; LOGO_XREF = 10
else:
    FR, FB = R + '/vendor/fonts/Lato-Regular.ttf', R + '/vendor/fonts/Lato-Bold.ttf'
    PW, PH_ = 595, 842
    GREEN, NEN = rgb(HS['mau']['chinh']), rgb(HS['mau']['nen'])
    FG, FW_, FR_ = [rgb(c) for c in HS['mau']['co_y']]
    TXT, GREY, LINE = rgb('1E2B29'), rgb('5B6B68'), rgb('BFD3CF')
    CD = 'AQ'; LOGO_XREF = 13
V1, V3 = '1~ 220–240 V', '3~ 380–415 V'

# ---------- số liệu ----------
wb = openpyxl.load_workbook(W + '/2IVT-MHI.xlsx', data_only=True)
QH = {}
for r in wb['QH'].iter_rows(min_row=2, values_only=True):
    if r[0] == HANG: QH.setdefault(r[1], []).append((r[2], r[3]))
for k in QH: QH[k].sort()
BO = [dict(zip([c.value for c in wb['BO'][1]], r)) for r in wb['BO'].iter_rows(min_row=2, values_only=True)]
def g(v): return '%g' % v
def key(b): return b['ma_ban_T'][:-1]
P2 = sorted({b['p2_kw_1bom'] for b in BO}); HM = sorted({b['hmax'] for b in BO}); Q2 = sorted({b['qmax_2'] for b in BO})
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
MODES = [('Alternating', 'One pump runs, the other stands by; the two pumps take turns.'),
         ('Parallel', 'Both pumps run together for higher flow at peak demand.')]
CODE = [('2IVT', 'twin-pump booster set with frequency inverter'), ('405 / 803 / 804 / 1604', 'MHI pump size (2 × MHI-405 …)'),
        ('T', V3 + ', 50 Hz'), ('M', V1 + ', 50 Hz'), ('(MHI-405Q …)', 'pump set code')]
NOTES = ['T and M versions have the same hydraulic data; only the power supply differs.',
         '1 pump: data of one MHI pump. 2 pumps: both pumps in parallel, flow doubled at the same head.',
         'Rated point and pressure setting as in the MHI / IVT-MHI catalogue.']
CURVE_NOTE = ('Curves at 50 Hz, clean water at 20 °C, kinematic viscosity 1 mm²/s. T and M versions: same curve. '
              '"2 pumps" = both pumps running in parallel at the same head. Circle = rated point. Typical values, not guaranteed.')

class Pg:
    def __init__(self, doc):
        self.p = doc.new_page(width=PW, height=PH_)
        self.p.insert_font(fontname='LR', fontfile=FR); self.p.insert_font(fontname='LB', fontfile=FB)
        self.F = {False: pymupdf.Font(fontfile=FR), True: pymupdf.Font(fontfile=FB)}
    def tl(self, s, z, b=False): return self.F[b].text_length(s, z)
    def t(self, x, y, s, z, b=False, c=None, al='l'):
        c = TXT if c is None else c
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

# ---------- khối chung theo hãng ----------
def head(pg, x, y, s, w, c=None, line=None):
    if HANG == 'REDPUMP':
        pg.t(x, y, s, 10, True, DARK if c is None else c); pg.line((x, y + 5), (x + w, y + 5), RED if line is None else line, 1.2); return y + 19
    pg.t(x, y, s, 9.5, True, GREEN); pg.line((x, y + 5), (x + w, y + 5), LINE, 0.8); return y + 18

def bullets(pg, x, y, w, items, z=9, c=None):
    for it in items:
        for k, ln in enumerate(pg.wrap(it, z, w - 10)):
            if k == 0:
                if HANG == 'REDPUMP': pg.p.draw_circle((x + 2.5, y - 3), 1.5, color=None, fill=RED)
                else: pg.rect((x, y - 5.5, x + 3, y - 2.5), FG)
            pg.t(x + 10, y, ln, z, False, c); y += z * 1.32
        y += 2
    return y

def kv(pg, x, y, w, rows, c1, z=9, lead=13.5):
    for i, (a, b) in enumerate(rows):
        L = pg.wrap(b, z, w - c1 - 4); h = lead * len(L)
        if HANG == 'REDPUMP':
            if i % 2 == 0: pg.rect((x, y, x + w, y + h), ZEBRA)
            pg.t(x + 4, y + lead - 4, a, z - 0.5, True, GREY)
        else:
            pg.line((x, y + h), (x + w, y + h), LINE, 0.5); pg.t(x, y + lead - 4, a, z, True, GREEN)
        for k, ln in enumerate(L): pg.t(x + c1, y + lead - 4 + k * lead, ln, z)
        y += h
    return y

def table_rows(pg, x, y, cols, rows, row_h=15, z=8.4):
    """Model theo dòng (REDPUMP): đầu bảng nền tối chữ trắng, sọc xám xen kẽ, không kẻ dọc."""
    w = sum(c[2] for c in cols)
    pg.rect((x, y, x + w, y + 26), DARK); xx = x
    for a, b, cw, al in cols:
        cx = xx + 5 if al == 'l' else xx + cw / 2; A = 'l' if al == 'l' else 'c'
        pg.t(cx, y + 11, a, 7.4, True, WHITE, A); pg.t(cx, y + 21, b, 7, False, LIGHT, A); xx += cw
    y += 26
    for i, row in enumerate(rows):
        if i % 2 == 1: pg.rect((x, y, x + w, y + row_h), ZEBRA)
        xx = x
        for k, ((a, b, cw, al), v) in enumerate(zip(cols, row)):
            pg.t(xx + 5 if al == 'l' else xx + cw / 2, y + row_h - 4.3, v, z, k == 0, DARK if k == 0 else TXT, 'l' if al == 'l' else 'c'); xx += cw
        y += row_h
    pg.line((x, y), (x + w, y), DARK, 0.8)
    return y

def table_cols(pg, x, y, w, c0, heads, rows, z=8.4, row_h=14.5, zh=7.8):
    """Model theo cột (AQUARIS): heads = [(dòng 1, dòng 2)] mỗi model một cột; rows = [(nhãn, đơn vị, [giá trị])]; kẻ ngang mảnh."""
    cw = (w - c0) / len(heads)
    for i, (a, b) in enumerate(heads):
        cx = x + c0 + cw * i + cw / 2; pg.t(cx, y + 10, a, zh, True, GREEN, 'c')
        if b: pg.t(cx, y + 20, b, 7, False, GREY, 'c')
    y += 25 if any(b for _, b in heads) else 15
    pg.line((x, y), (x + w, y), GREEN, 1.1)
    for lab, unit, vals in rows:
        pg.t(x, y + row_h - 4, lab, z, True, TXT)
        if unit: pg.t(x + pg.tl(lab, z, True) + 4, y + row_h - 4, unit, max(7, z - 1), False, GREY)
        for i, v in enumerate(vals): pg.t(x + c0 + cw * i + cw / 2, y + row_h - 4, v, z, False, TXT, 'c')
        y += row_h; pg.line((x, y), (x + w, y), LINE, 0.5)
    return y

def qh_table(pg, x, y, w, m):
    one = dict(QH[f'{m} 1 pump']); two = dict(QH[f'{m} 2 pumps']); qs = sorted(set(two) | {max(one)})
    c0 = 60; cw = (w - c0) / len(qs)
    rows = [('1 pump', one), ('2 pumps', two)]
    if HANG == 'REDPUMP':
        pg.rect((x, y, x + w, y + 24), DARK)
        pg.t(x + 5, y + 10, 'Q  m³/h', 7.4, True, WHITE); pg.t(x + 5, y + 20, 'Q  l/min', 7, False, LIGHT)
        for i, q in enumerate(qs):
            cx = x + c0 + cw * i + cw / 2; pg.t(cx, y + 10, g(q), 7.4, True, WHITE, 'c'); pg.t(cx, y + 20, g(round(q * 1000 / 60)), 7, False, LIGHT, 'c')
        y += 24
        for j, (lab, d) in enumerate(rows):
            if j == 1: pg.rect((x, y, x + w, y + 14), ZEBRA)
            pg.t(x + 5, y + 10, lab, 8, True, DARK)
            for i, q in enumerate(qs): pg.t(x + c0 + cw * i + cw / 2, y + 10, '–' if d.get(q) is None else g(round(d[q], 1)), 8, False, TXT, 'c')
            y += 14
        pg.line((x, y), (x + w, y), DARK, 0.8)
    else:
        pg.t(x, y + 10, 'Q m³/h', 7.8, True, GREEN); pg.t(x, y + 20, 'Q l/min', 7, False, GREY)
        for i, q in enumerate(qs):
            cx = x + c0 + cw * i + cw / 2; pg.t(cx, y + 10, g(q), 7.8, True, GREEN, 'c'); pg.t(cx, y + 20, g(round(q * 1000 / 60)), 7, False, GREY, 'c')
        y += 25; pg.line((x, y), (x + w, y), GREEN, 1.1)
        for lab, d in rows:
            pg.t(x, y + 10.5, lab + '  H m', 8.2, True, TXT)
            for i, q in enumerate(qs): pg.t(x + c0 + cw * i + cw / 2, y + 10.5, '–' if d.get(q) is None else g(round(d[q], 1)), 8.2, False, TXT, 'c')
            y += 14.5; pg.line((x, y), (x + w, y), LINE, 0.5)
    pg.t(x, y + 12, 'H (m) at Q. "–" = outside the operating range of one pump.', 9, False, GREY)
    return y + 12

def chart(pg, x, y, path):
    d = pymupdf.open(path); pr = d[0].rect
    cut = [wd[1] for wd in d[0].get_text('words') if wd[4] == 'Curves'][0] - 3
    d[0].add_redact_annot(pymupdf.Rect(0, cut, pr.width, pr.height)); d[0].apply_redactions(images=0, graphics=0)
    d = pymupdf.open('pdf', d.tobytes())
    r = pymupdf.Rect(x, y, x + pr.width, y + cut + 2); pg.p.show_pdf_page(r, d, 0, clip=pymupdf.Rect(0, -2, pr.width, cut))
    return d, r

def rated(pg, d, r, pts, line_c, fill_c):
    """Vòng tròn điểm định mức: quy đổi trục từ chính số trên trục của biểu đồ (trục Q m³/h, trục H)."""
    wd = d[0].get_text('words')
    num = lambda s: re.fullmatch(r'\d+(\.\d+)?', s) is not None
    lab = [w for w in wd if w[4] == '(m³/h)'][0]; labl = [w for w in wd if w[4] == '(l/min)'][0]
    nums = [w for w in wd if num(w[4])]
    rows = {}
    for w in nums: rows.setdefault(round((w[1] + w[3]) / 2), []).append(w)
    rows = {k: v for k, v in rows.items() if len(v) >= 4}
    yq = min(rows, key=lambda k: abs(k - (lab[1] + lab[3]) / 2) - (1000 if abs(k - (labl[1] + labl[3]) / 2) > abs(k - (lab[1] + lab[3]) / 2) else 0))
    xs = [((w[0] + w[2]) / 2, float(w[4])) for w in rows[yq]]
    qrows = set(rows)
    cols = {}
    for w in nums:
        if round((w[1] + w[3]) / 2) in qrows: continue
        cols.setdefault(round(w[2] / 3), []).append(w)
    cy = max(cols.values(), key=len)
    ys = [((w[1] + w[3]) / 2, float(w[4])) for w in cy]
    ax, bx = np.polyfit([v for _, v in xs], [p for p, _ in xs], 1); ay, by = np.polyfit([v for _, v in ys], [p for p, _ in ys], 1)
    for q, h in pts:
        pg.p.draw_circle((r.x0 + ax * q + bx, r.y0 + 2 + ay * h + by), 2.8, color=line_c, fill=fill_c, width=1.1)

def logo():
    src = pymupdf.open(R + f'/CATALOG SUA/CATALOGUE DA DUYET/{HANG}/{HANG} - Bơm trục ngang MHI.pdf')
    pix = pymupdf.Pixmap(src, LOGO_XREF)
    sm = [im for im in src[0].get_images(full=True) if im[0] == LOGO_XREF][0][1]
    if sm: pix = pymupdf.Pixmap(pix, pymupdf.Pixmap(src, sm))
    return pix.tobytes('png'), (pix.width, pix.height)

def photo(pg, r, PH, shadow):
    rr = pg.img(r, *PH)
    # bóng: REDPUMP đổ dưới đế, AQUARIS tiếp xúc mờ
    e = pymupdf.Rect(rr.x0 + rr.width * 0.24, rr.y1 - 5, rr.x1 - rr.width * 0.24, rr.y1 + 3)
    sh = pg.p.new_shape(); sh.draw_oval(e); sh.finish(color=None, fill=shadow, fill_opacity=0.16 if HANG == 'REDPUMP' else 0.08); sh.commit()
    return rr

def fonts_fix(doc, title):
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
    doc.set_metadata({'title': title, 'author': HANG}); doc.subset_fonts()
    if HANG == 'AQUARIS': sua_tounicode(doc)
    doc.save(OUT, garbage=4, deflate=True)

def sua_tounicode(doc):
    """Lato: glyph '-' và dấu cách có ToUnicode U+2010 / U+00A0 → tìm chữ "2IVT-405T" trong PDF không thấy.
    Đổi đích (chỉ đích, không đổi mã glyph) về U+002D / U+0020 — chữ hiển thị không đổi."""
    MAP = {'2010': '002d', '00a0': '0020'}
    for x in range(1, doc.xref_length()):
        t, v = doc.xref_get_key(x, 'ToUnicode')
        if t != 'xref': continue
        sx = int(v.split()[0]); s = doc.xref_stream(sx).decode('latin1')
        def bfchar(m):
            return re.sub(r'(<[0-9A-Fa-f]+>)(\s*)<([0-9A-Fa-f]{4})>', lambda k: k.group(1) + k.group(2) + '<' + MAP.get(k.group(3).lower(), k.group(3)) + '>', m.group(0))
        def bfrange(m):
            return re.sub(r'(<[0-9A-Fa-f]+>)(\s*)(<[0-9A-Fa-f]+>)(\s*)<([0-9A-Fa-f]{4})>',
                          lambda k: k.group(1) + k.group(2) + k.group(3) + k.group(4) + '<' + (MAP.get(k.group(5).lower(), k.group(5)) if k.group(1).lower() == k.group(3).lower() else k.group(5)) + '>', m.group(0))
        s2 = re.sub(r'beginbfchar.*?endbfchar', bfchar, s, flags=re.S); s2 = re.sub(r'beginbfrange.*?endbfrange', bfrange, s2, flags=re.S)
        if s2 != s: doc.update_stream(sx, s2.encode('latin1'))

def range_txt(v, unit): return f'{g(v[0])}–{g(v[-1])} {unit}'

# ================= REDPUMP =================
def redpump(LOGO, PH):
    doc = pymupdf.open(); tot = 4
    def col(pg, w, n, sec):
        pg.rect((0, 0, w, PH_), DARK); pg.rect((w - 5, 0, w, PH_), RED)
        pg.t(24, 52, '2IVT-MHI SERIES', 9, True, LIGHT); pg.t(24, 92 if w > 200 else 84, '2IVT-MHI', 26 if w > 200 else 21, True, PINK)
        pg.t(24, PH_ - 18, f'REDPUMP  /  2IVT-MHI SERIES', 7.5, True, LIGHT)
        return 0
    def top(pg, x0, x1, title, sub, n):
        pg.img((x1 - 104, 16, x1, 60), *LOGO)
        pg.t(x0, 40, title, 15, True, DARK); pg.t(x0, 57, sub, 9.2, True, RED)
        pg.line((x0, PH_ - 28), (x1, PH_ - 28), LINE, 0.5); pg.t(x1, PH_ - 16, f'{n:02d} / {tot:02d}', 7.5, True, GREY, 'r')
        pg.t((x0 + x1) / 2, PH_ - 16, 'Twin-pump booster set with frequency inverter', 7.5, False, GREY, 'c')
    SUB = f'2 × MHI  ·  {V3} (T)  ·  {V1} (M)  ·  50 Hz'
    # ---- trang 1
    COL = 238; X0, X1 = COL + 26, PW - 34
    pg = Pg(doc); col(pg, COL, 1, '')
    y = 112
    for l in pg.wrap('Two horizontal multi-stage stainless steel pumps with frequency inverter control, alternating or parallel operation.', 9.5, COL - 52):
        pg.t(24, y, l, 9.5, False, LIGHT); y += 13
    y += 16; y = head(pg, 24, y, 'MAIN DATA', COL - 52, WHITE) + 2
    for a, b in [('Pumps', '2 × MHI'), ('Power P2', '2 × ' + range_txt(P2, 'kW')), ('Max. head', range_txt(HM, 'm')),
                 ('Max. flow, 2 pumps', range_txt(Q2, 'm³/h')), ('Max. pressure', '10 bar'), ('Fluid temperature', '0–100 °C'),
                 ('Protection class', 'IP54'), ('Power supply T', V3), ('Power supply M', V1)]:
        pg.t(24, y, a, 8, True, LIGHT); pg.t(COL - 28, y, b, 9, True, WHITE, 'r'); y += 16
    y += 14; y = head(pg, 24, y, 'MODEL CODE', COL - 52, WHITE) + 4
    for c, d_ in CODE[:4]:
        pg.t(24, y, c, 10, True, PINK); L = pg.wrap(d_, 9, COL - 52 - 8)
        for k, ln in enumerate(L): pg.t(32, y + 12 + k * 11.5, ln, 9, False, WHITE)
        y += 12 + 11.5 * len(L) + 4
    assert y < PH_ - 30, y
    top(pg, X0, X1, 'TWIN-PUMP BOOSTER SET WITH FREQUENCY INVERTER', SUB, 1)
    AW = 196; rr = photo(pg, (X0, 78, X0 + AW, 78 + AW), PH, DARK)
    pg.t(X0 + AW / 2, rr.y1 + 16, 'alternating / parallel operation', 8.5, False, GREY, 'c')
    XC = X0 + AW + 22; WC = X1 - XC
    y = head(pg, XC, 88, 'FEATURES', WC); y = bullets(pg, XC, y, WC, FEATURES)
    y = head(pg, XC, y + 6, 'APPLICATION SCOPE', WC)
    half = WC / 2
    y1 = bullets(pg, XC, y, half, APPS[:2]); y2 = bullets(pg, XC + half, y, half, APPS[2:]); y = max(y1, y2)
    yb = max(y, rr.y1 + 30) + 4
    wa = (X1 - X0 - 24) / 2
    ya = head(pg, X0, yb, 'OPERATING DATA', wa); ya = kv(pg, X0, ya - 9, wa, OPER, 100, z=9, lead=12.8)
    ym = head(pg, X0 + wa + 24, yb, 'MATERIALS', wa); ym = kv(pg, X0 + wa + 24, ym - 9, wa, MATS, 100, z=9, lead=12.8)
    y = head(pg, X0, max(ya, ym) + 18, 'MODEL RANGE', X1 - X0)
    cols = [('MODEL  ' + V3, '', 118, 'l'), ('MODEL  ' + V1, '', 118, 'l'), ('PUMP SET', '', 70, 'c'), ('PUMPS', '', 74, 'c'),
            ('P2 total', 'kW', 52, 'c'), ('H max', 'm', 46, 'c'), ('Q max 2 pumps', 'm³/h', 66, 'c')]
    rows = [[b['ma_ban_T'], b['ma_ban_M'], b['ma_cum'], b['bom'], f"2 × {g(b['p2_kw_1bom'])}", g(b['hmax']), g(b['qmax_2'])] for b in BO]
    y = table_rows(pg, X0, y - 9, cols, rows, row_h=14)
    assert y < PH_ - 32, ('tr1', y)
    # ---- trang 2
    COL = 150; X0, X1 = COL + 26, PW - 34
    pg = Pg(doc); col(pg, COL, 2, 'TECHNICAL DATA')
    pg.t(24, 128, 'TECHNICAL DATA', 9, True, WHITE); pg.t(24, 142, 'Selection chart', 8.6, False, LIGHT)
    top(pg, X0, X1, 'TECHNICAL DATA', SUB, 2)
    y = head(pg, X0, 88, 'TECHNICAL DATA', X1 - X0)
    cols = [('MODEL', '', 112, 'l'), ('SUPPLY', '50 Hz', 58, 'c'), ('PUMPS', '', 56, 'c'), ('P2 / pump', 'kW', 40, 'c'),
            ('P2 total', 'kW', 38, 'c'), ('H max', 'm', 32, 'c'), ('Rated 1 pump', 'm³/h / m', 56, 'c'), ('Rated 2 pumps', 'm³/h / m', 58, 'c'),
            ('Q max', '1 pump m³/h', 44, 'c'), ('Q max', '2 pumps m³/h', 48, 'c'), ('Inlet / outlet', 'DN', 54, 'c'), ('Setting', 'bar', 36, 'c')]
    rows = []
    for b in BO:
        for code, v in ((b['ma_ban_T'], V3), (b['ma_ban_M'], V1)):
            rows.append([f"{code} ({b['ma_cum']})", v.replace(' V', ''), b['bom'], g(b['p2_kw_1bom']), g(2 * b['p2_kw_1bom']), g(b['hmax']),
                         f"{g(b['q_dm'])} / {g(b['h_dm'])}", f"{g(2 * b['q_dm'])} / {g(b['h_dm'])}", g(b['qmax_1']), g(b['qmax_2']),
                         f"DN{b['hut']}/{b['xa']}", '%.1f' % b['ap_cai_dat_bar']])
    assert abs(sum(c[2] for c in cols) - (X1 - X0)) < 1, sum(c[2] for c in cols)
    y = table_rows(pg, X0, y - 9, cols, rows, z=8)
    pg.t(X0, y + 12, 'Supply in V, 50 Hz. Inlet / outlet: suction DN / discharge DN of each pump.', 9, False, GREY)
    y0 = y + 32
    yy = head(pg, X0, y0, 'SELECTION CHART  ·  2 PUMPS IN PARALLEL', 420)
    chart(pg, X0, yy - 4, W + f'/{CD}/chart_tong.pdf')
    xr = X0 + 420 + 20; wr = X1 - xr
    yy = head(pg, xr, y0, 'MODEL CODE', wr)
    for a, b_ in CODE:
        pg.t(xr, yy, a, 9, True, RED); L = pg.wrap(b_, 9, wr - 8)
        for k, ln in enumerate(L): pg.t(xr + 8, yy + 12 + k * 12, ln, 9)
        yy += 12 * (len(L) + 1) + 4
    yy = head(pg, xr, yy + 8, 'NOTES', wr); bullets(pg, xr, yy, wr, NOTES)
    # ---- trang 3–4
    for n, part in ((3, BO[:2]), (4, BO[2:])):
        pg = Pg(doc); col(pg, COL, n, '')
        pg.t(24, 128, 'PERFORMANCE', 9, True, WHITE); pg.t(24, 142, 'CURVES', 9, True, WHITE)
        y = 166
        for b in part:
            pg.t(24, y, b['ma_ban_T'], 10, True, PINK); pg.t(24, y + 13, b['ma_ban_M'], 10, True, PINK)
            pg.t(24, y + 26, f"({b['ma_cum']})", 8.6, False, LIGHT); y += 48
        top(pg, X0, X1, 'PERFORMANCE CURVES', '  ·  '.join(f"{b['ma_ban_T']} / {b['ma_ban_M']}" for b in part) + '  ·  50 Hz', n)
        cw = 306
        for i, b in enumerate(part):
            x = X0 + i * (cw + (X1 - X0 - 2 * cw))
            t1 = f"{b['ma_ban_T']}  ·  {b['ma_ban_M']}"
            pg.t(x, 90, t1, 10, True, DARK); pg.t(x, 103, f"({b['ma_cum']})  ·  {b['bom']}  ·  2 × {g(b['p2_kw_1bom'])} kW", 8.6, False, GREY)
            d, r = chart(pg, x, 112, W + f"/{CD}/chart_{key(b)[5:]}.pdf")
            rated(pg, d, r, [(b['q_dm'], b['h_dm']), (2 * b['q_dm'], b['h_dm'])], RED, WHITE)
            yy = qh_table(pg, x, r.y1 + 8, cw, key(b))
        ln_y = yy + 18
        for k, ln in enumerate(pg.wrap(CURVE_NOTE, 9, X1 - X0)): pg.t(X0, ln_y + k * 12, ln, 9, False, GREY)
        assert ln_y + 24 < PH_ - 30, ('tr', n, ln_y)
    fonts_fix(doc, 'REDPUMP - 2IVT-MHI twin-pump booster set with frequency inverter')

# ================= AQUARIS =================
def aquaris(LOGO, PH):
    doc = pymupdf.open(); tot = 4; ML, MR = 34, PW - 34
    def frame(pg, sub, n):
        pg.rect((0, 0, 200, 4), FG); pg.rect((PW - 200, 0, PW, 4), FR_)
        pg.img((MR - 122, 18, MR, 60), *LOGO)
        w = pg.t(ML, 52, '2IVT-MHI', 30, True, GREEN); pg.t(ML + w + 8, 52, 'MHI-Q', 17, False, GREEN)
        pg.t(ML, 70, 'TWIN-PUMP BOOSTER SET WITH FREQUENCY INVERTER', 9, True, GREEN); pg.t(ML, 83, sub, 9, False, GREY)
        pg.line((ML, 93), (MR, 93), GREEN, 1.2)
        pg.line((ML, PH_ - 34), (MR, PH_ - 34), LINE, 0.5)
        pg.t(ML, PH_ - 22, 'AQUARIS  /  2IVT-MHI SERIES', 7.5, True, GREY); pg.t(PW / 2, PH_ - 22, f'{n:02d} / {tot:02d}', 7.5, False, GREY, 'c')
        pg.t(MR, PH_ - 22, f'2IVT-MHI  ·  {V3} (T)  ·  {V1} (M)', 7.5, False, GREY, 'r')
    # ---- trang 1
    pg = Pg(doc); frame(pg, 'PRODUCT OVERVIEW  ·  50 Hz', 1)
    rr = photo(pg, (ML, 104, ML + 228, 104 + 228), PH, GREEN)
    pg.t(ML + 114, rr.y1 + 16, '2 × MHI  ·  alternating / parallel operation', 9, False, GREY, 'c')
    XC = ML + 248; WC = MR - XC
    y = head(pg, XC, 116, 'FEATURES', WC); y = bullets(pg, XC, y, WC, FEATURES, z=9)
    y = head(pg, XC, y + 6, 'APPLICATION SCOPE', WC); y = bullets(pg, XC, y, WC, APPS, z=9)
    y = max(y, rr.y1 + 26) + 8
    tiles = [(f'2 × {range_txt(P2, "kW")}', 'RATED POWER'), (range_txt(Q2, 'm³/h'), 'MAX. FLOW, 2 PUMPS'),
             (range_txt(HM, 'm'), 'MAX. HEAD'), ('10 bar', 'MAX. PRESSURE')]
    tw = (MR - ML - 3 * 8) / 4
    for i, (a, b) in enumerate(tiles):
        x = ML + i * (tw + 8); pg.rect((x, y, x + tw, y + 44), NEN); pg.line((x, y), (x + tw, y), GREEN, 1.6)
        pg.t(x + tw / 2, y + 22, a, 12.5, True, GREEN, 'c'); pg.t(x + tw / 2, y + 36, b, 7, True, GREY, 'c')
    y += 66
    y = head(pg, ML, y, 'OPERATING MODES', MR - ML)
    for t1, t2 in MODES:
        pg.t(ML, y, t1, 9, True, GREEN); pg.t(ML + 74, y, t2, 9); y += 13
    y += 12
    wa = (MR - ML - 20) / 2
    ya = head(pg, ML, y, 'OPERATING DATA', wa); ya = kv(pg, ML, ya - 9, wa, OPER, 96, z=9, lead=13)
    ym = head(pg, ML + wa + 20, y, 'MATERIALS', wa); ym = kv(pg, ML + wa + 20, ym - 9, wa, MATS, 86, z=9, lead=13)
    y = head(pg, ML, max(ya, ym) + 20, 'MODEL RANGE', MR - ML)
    heads = [(key(b), b['ma_cum']) for b in BO]
    rows = [('Model', V3, [b['ma_ban_T'] for b in BO]), ('Model', V1, [b['ma_ban_M'] for b in BO]),
            ('Pumps', '', [b['bom'] for b in BO]), ('P2 total', 'kW', [f"2 × {g(b['p2_kw_1bom'])}" for b in BO]),
            ('H max', 'm', [g(b['hmax']) for b in BO]), ('Q max, 2 pumps', 'm³/h', [g(b['qmax_2']) for b in BO])]
    y = table_cols(pg, ML, y - 6, MR - ML, 150, heads, rows)
    assert y < PH_ - 40, ('tr1', y)
    # ---- trang 2
    pg = Pg(doc); frame(pg, 'TECHNICAL DATA  ·  50 Hz', 2)
    y = head(pg, ML, 116, 'TECHNICAL DATA', MR - ML)
    heads = []; cols_v = []
    for b in BO:
        for code, v in ((b['ma_ban_T'], V3), (b['ma_ban_M'], V1)): heads.append((code, f"({b['ma_cum']})")); cols_v.append((b, v))
    rows = [('Power supply', 'V', [v.replace(' V', '') for _, v in cols_v]), ('Pumps', '2 ×', [b['bom'].replace('2 × ', '') for b, _ in cols_v]),
            ('P2 per pump', 'kW', [g(b['p2_kw_1bom']) for b, _ in cols_v]), ('P2 total', 'kW', [g(2 * b['p2_kw_1bom']) for b, _ in cols_v]),
            ('H max', 'm', [g(b['hmax']) for b, _ in cols_v]),
            ('Rated 1 pump', 'm³/h / m', [f"{g(b['q_dm'])} / {g(b['h_dm'])}" for b, _ in cols_v]),
            ('Rated 2 pumps', 'm³/h / m', [f"{g(2 * b['q_dm'])} / {g(b['h_dm'])}" for b, _ in cols_v]),
            ('Q max 1 pump', 'm³/h', [g(b['qmax_1']) for b, _ in cols_v]), ('Q max 2 pumps', 'm³/h', [g(b['qmax_2']) for b, _ in cols_v]),
            ('Inlet / outlet', 'DN', [f"{b['hut']} / {b['xa']}" for b, _ in cols_v]),
            ('Pressure setting', 'bar', ['%.1f' % b['ap_cai_dat_bar'] for b, _ in cols_v])]
    y = table_cols(pg, ML, y - 6, MR - ML, 112, heads, rows, z=7.9, zh=7.3)
    pg.t(ML, y + 12, 'Inlet / outlet: suction DN / discharge DN of each pump.', 9, False, GREY)
    y = head(pg, ML, y + 38, 'SELECTION CHART  ·  2 PUMPS IN PARALLEL', MR - ML)
    d, r = chart(pg, ML, y - 2, W + f'/{CD}/chart_tong.pdf')
    y = r.y1 + 22; wa = (MR - ML - 24) / 2
    yc = head(pg, ML, y, 'MODEL CODE', wa)
    for a, b_ in CODE:
        pg.t(ML, yc, a, 9, True, GREEN); L = pg.wrap(b_, 9, wa - 104)
        for k, ln in enumerate(L): pg.t(ML + 104, yc + k * 11.5, ln, 9)
        yc += 11.5 * (len(L) - 1) + 13
    yn = head(pg, ML + wa + 24, y, 'NOTES', wa); yn = bullets(pg, ML + wa + 24, yn, wa, NOTES, z=9)
    assert max(yc, yn) < PH_ - 40, ('tr2', yc, yn)
    # ---- trang 3–4
    for n, part in ((3, BO[:2]), (4, BO[2:])):
        pg = Pg(doc); frame(pg, 'PERFORMANCE CURVES  ·  1 PUMP AND 2 PUMPS IN PARALLEL  ·  50 Hz', n)
        y = 116
        for b in part:
            t1 = f"{b['ma_ban_T']}  ·  {b['ma_ban_M']}"
            w = pg.t(ML, y, t1, 11, True, GREEN); pg.t(ML + w + 8, y, f"({b['ma_cum']})  ·  {b['bom']}  ·  2 × {g(b['p2_kw_1bom'])} kW", 8.6, False, GREY)
            pg.line((ML, y + 5), (MR, y + 5), LINE, 0.8)
            d, r = chart(pg, ML, y + 10, W + f"/{CD}/chart_{key(b)[5:]}.pdf")
            rated(pg, d, r, [(b['q_dm'], b['h_dm']), (2 * b['q_dm'], b['h_dm'])], GREEN, WHITE)
            y = qh_table(pg, ML, r.y1 + 6, MR - ML, key(b)) + 34
        for k, ln in enumerate(pg.wrap(CURVE_NOTE, 9, MR - ML)): pg.t(ML, y - 10 + k * 12, ln, 9, False, GREY)
        assert y + 14 < PH_ - 40, ('tr', n, y)
    fonts_fix(doc, 'AQUARIS - 2IVT-MHI twin-pump booster set with frequency inverter')

def main():
    import PIL.Image as I
    ph = open(W + '/img/MHI-Q_PEROTAC_v4.jpg', 'rb').read(); PH = (ph, I.open(io.BytesIO(ph)).size)
    (redpump if HANG == 'REDPUMP' else aquaris)(logo(), PH)
main()
