# -*- coding: utf-8 -*-
"""REDPUMP catalogue riêng CM 40-200/5.5 (19/12/2026): 1 trang A4 ngang, giao diện như bản CM 40-200/7.5 (QĐ 196–197), 2 điểm làm việc theo lời anh.
Chép từ work/claude_redpump_le_20261214/build.py, chỉ giữ cấu hình CM.
Dùng: python build.py <gốc kho> <thư mục làm> CM <tệp ra>"""
import sys, os, re, pymupdf, openpyxl
R, W, T, OUT = sys.argv[1:5]
FR, FB = R + '/vendor/fonts/LiberationSans-Regular.ttf', R + '/vendor/fonts/LiberationSans-Bold.ttf'
def rgb(h): h = h.lstrip('#'); return tuple(int(h[i:i+2], 16) / 255 for i in (0, 2, 4))
DARK, RED, GREY, TXT, WHITE, LINE = rgb('2B2E33'), rgb('A31A1F'), rgb('6B6F75'), rgb('222428'), (1, 1, 1), rgb('D9D4D1')
LIGHT, PINK = rgb('C9CDD2'), rgb('E8767B')
LOGO = R + '/KHO_ANH/Bom_chim_nuoc_thai_FC_inox/eb3ac079a784.jpeg'; 
W_, H_ = 842, 595; COL = 238; CX0, CX1 = COL + 26, W_ - 34

SSMAT = [('Motor casing', 'Cast iron G20'), ('Mechanical seal', 'Graphite-Ceramic'), ('Shaft', 'AISI 304 SS-ASTM 5140'), ('Seal oil', 'Food-grade oil')]
SSAPP = ['Sewage treatment plants', 'Industrial drainage', 'Agricultural irrigation']
SSDES = ['Open impeller', 'Rewindable motor', 'Suitable for water containing fibres', 'Curve tolerance according to ISO 9906']
C = {'CM': dict(ser='CM SERIES  ·  CENTRIFUGAL PUMP', title='CLOSE-COUPLED CENTRIFUGAL PUMP', foot='CM SERIES', anh=R + '/KHO_ANH/Bom_truc_ngang_CM/b5925cb132f7.jpeg', aw=196,
            desc='Single-stage end-suction centrifugal pump, close-coupled to a three-phase motor.', sup='3~ 380–415 V 50 Hz', spd='n ≈ 2900 /min',
            extra=[('Suction / discharge', 'DN65 / DN40'), ('Speed', 'n ≈ 2900 /min (2 poles)'), ('Power supply', '3~ 380–415 V 50 Hz'), ('Motor', 'Class F  ·  IP 55  ·  S1')],
            code=[('CM', 'Pump with square motor'), ('40', 'Discharge size (mm)'), ('200', 'Nominal impeller size (mm)'), ('5.5', 'Rated power (kW)')],
            mat=[('Casing', 'Grey cast iron'), ('Impeller', 'Cast iron / AISI 304 / Brass'), ('Shaft', '45# steel / AISI 304'), ('Shaft seal', 'Mechanical seal'), ('Bearing', 'Grease-lubricated rolling bearings'), ('T max', '120 °C')],
            app=['Water supply and pressure boosting', 'Industrial water transfer and circulation', 'Irrigation, cooling and heating systems'],
            des=['Single-stage, end-suction, close-coupled design', 'Axial suction DN65, radial discharge DN40', 'Two-pole motor, n ≈ 2900 /min'], qmax_h0=False),
     'SFM': dict(ser='SF SERIES  ·  HIGH HEAD', title='STAINLESS STEEL SUBMERSIBLE PUMP', foot='SF SERIES', anh=W + '/anh_SF_redpump.png', aw=70,
            desc='Single-phase stainless steel submersible pump, high head, with float switch for automatic operation.', sup='1~ 220–240 V 50 Hz', spd='n ≈ 2850 /min',
            extra=[('Speed', 'n ≈ 2850 /min (2 poles)'), ('Power supply', '1~ 220–240 V 50 Hz'), ('Float switch', 'Low-water cut-off'), ('Thermal protection', 'Built-in')],
            code=[('SF', 'Model'), ('M', 'Single-phase'), ('6', 'Capacity (m³/h)'), ('22', 'Head (m)'), ('0.75', 'Power (kW)'), ('F', 'Floating switch')],
            mat=[('Impeller', 'Cast aluminium'), ('Strainer', 'AISI 304 stainless steel'), ('Motor casing', 'AISI 304 stainless steel'), ('Top cover', 'AISI 304 stainless steel'), ('Mechanical seal', 'Graphite / ceramic'), ('Seal oil', 'Oil for food machinery')],
            app=['Water supply from wells or reservoirs', 'Domestic, civil and industrial applications', 'Garden use and irrigation'],
            des=['AISI 304 stainless steel construction', 'Rewindable motor', 'Max. liquid temperature +40 °C', 'Max. sand content 0.1 %'], qmax_h0=True),
     'PR': dict(ser='SUBMERSIBLE PUMP', title='SUBMERSIBLE PUMP', foot='SUBMERSIBLE PUMP', anh=W + '/anh_PR2506.jpg', aw=150,
            desc='Compact single-phase submersible pump with float switch for automatic operation.', sup='1~ 220–240 V 50 Hz', spd=None,
            extra=[('Power supply', '1~ 220–240 V 50 Hz'), ('Float switch', 'Low-water cut-off'), ('Thermal protection', 'Built-in')],
            code=None, mat=None, app=['Draining tanks, pits and basements', 'Emptying ponds and flooded areas', 'Garden and household water transfer'],
            des=['Float switch with low-water cut-off', 'Stepped hose connector on the discharge', 'Light and compact body'], qmax_h0=True)}
C['SSM'] = dict(C['SFM'], ser='SUBMERSIBLE SEWAGE PUMP', title='SUBMERSIBLE SEWAGE PUMP', foot='SUBMERSIBLE SEWAGE PUMP', anh=R + '/KHO_ANH/Bom_chim_nuoc_thai_SS/330209ae11be.jpeg', aw=76, desc='Single-phase submersible sewage pump with float switch for automatic operation.', extra=[('Speed', 'n ≈ 2850 /min'), ('Power supply', '1~ 220–240 V 50 Hz'), ('Float switch', 'Low-water cut-off'), ('Thermal protection', 'Built-in'), ('Liquid temp.', 'max +50 °C')], mat=SSMAT, app=SSAPP, des=SSDES, code=[('SS', 'Submersible sewage pump series'), ('M', 'Single-phase motor'), ('250', 'Rated power (W)'), ('F', 'With float switch')])
K = C[T]
wb = openpyxl.load_workbook(f'{W}/{T}.xlsx', data_only=True)
md = [r for r in wb['MODEL'].iter_rows(min_row=2, values_only=True)][0]
QH = {r[2]: r[3] for r in wb['QH'].iter_rows(min_row=2, values_only=True)}
MOD = md[1] or md[2]; DP = [tuple(map(float, g)) for g in re.findall(r'điểm làm việc(?: 2)? ([\d.]+) m³/h – ([\d.]+) m', md[11])]; assert len(DP) == 2, DP; QD, HD = DP[0]
Q1 = max(QH); Q0 = min(QH); H0 = float(re.search(r'H max ([\d.]+) m', md[11]).group(1)); H1 = QH[Q1]; assert all(QH[q] == h for q, h in DP)
kw = f'{md[3]:g} kW' if md[3] >= 1 else f'{md[3]*1000:g} W'
fs = lambda v: f'{v:g}'.replace('.', '.')
doc = pymupdf.open(); p = doc.new_page(width=W_, height=H_)
p.insert_font(fontname='LR', fontfile=FR); p.insert_font(fontname='LB', fontfile=FB)
FONT = {False: pymupdf.Font(fontfile=FR), True: pymupdf.Font(fontfile=FB)}
def txt(x, y, s, size, bold=False, color=TXT, align='l'):
    w = FONT[bold].text_length(s, size); x = x - w if align == 'r' else x - w / 2 if align == 'c' else x
    p.insert_text((x, y), s, fontname='LB' if bold else 'LR', fontsize=size, color=color); return w
def wrap(s, size, width, bold=False):
    out, cur = [], ''
    for w in s.split():
        c = (cur + ' ' + w).strip()
        if FONT[bold].text_length(c, size) <= width: cur = c
        else: out.append(cur); cur = w
    return out + [cur]
def head(x, y, s, w, color=DARK, line=RED):
    txt(x, y, s, 10, True, color); p.draw_line((x, y + 5), (x + w, y + 5), color=line, width=1.2); return y + 19

# ---- cột tối
p.draw_rect(pymupdf.Rect(0, 0, COL, H_), color=None, fill=DARK); p.draw_rect(pymupdf.Rect(COL - 5, 0, COL, H_), color=None, fill=RED)
txt(28, 56, K['ser'], 9, True, LIGHT)
txt(28, 100, MOD, 24 if len(MOD) < 14 else 20, True, PINK)
y = 124
for l in wrap(K['desc'], 9.5, COL - 56): txt(28, y, l, 9.5, False, LIGHT); y += 13
y += 18; y = head(28, y, 'MAIN DATA', COL - 56, WHITE) + 2
rows = [('Power P2', f'{kw} / {md[4]:g} HP')] + [(f'Duty point {i}', f'{q:g} m³/h – {h:g} m') for i, (q, h) in enumerate(DP, 1)]
rows += [('Max. head', f'{H0:g} m'), ('Max. flow', f'{Q1:g} m³/h (H = 0)')] if K['qmax_h0'] else [('Shut-off head', f'{H0:g} m (Q = 0)'), ('Flow range', f'{Q0:g} – {Q1:g} m³/h'), ('Head range', f'{QH[Q0]:g} – {H1:g} m')]
for a, b in rows + K['extra']:
    txt(28, y, a, 8, True, LIGHT); txt(116, y, b, 9, True, WHITE); y += 16
if K['code']:
    y += 16; y = head(28, y, 'MODEL CODE', COL - 56, WHITE) + 4
    for c, d in K['code']:
        txt(28, y, c, 11, True, PINK); txt(68, y, d, 9, False, WHITE); y += 15 if len(K['code']) <= 4 else 13
if T != 'CM':   # anh 14/12: ghi rõ phao báo cạn + rơ le nhiệt
    y = max(y + 22, 418); bx0 = y - 16
    yy = y + 4; tl = []
    for t1, t2 in [('Float switch', 'stops the pump automatically at low water level, protecting it against dry running.'), ('Thermal overload protector', 'built into the motor, switches the pump off in case of overheating or overload.')]:
        tl.append((yy, t1)); yy += 13
        for l in wrap(t2, 9, COL - 60): tl.append((yy, l)); yy += 12
        yy += 5
    p.draw_rect(pymupdf.Rect(20, bx0, COL - 24, yy), color=PINK, fill=DARK, width=1)
    txt(30, y, 'PUMP PROTECTION', 10, True, PINK)
    for i, (yl, l) in enumerate(tl): txt(30, yl + 10, l, 9 if l in ('Float switch', 'Thermal overload protector') else 9, l in ('Float switch', 'Thermal overload protector'), WHITE if l in ('Float switch', 'Thermal overload protector') else LIGHT)
    y = yy
assert y < 560, y

# ---- phải
pix = pymupdf.Pixmap(LOGO); k = min(104 / pix.width, 46 / pix.height)
p.insert_image(pymupdf.Rect(CX1 - pix.width * k, 18, CX1, 18 + pix.height * k), filename=LOGO)
txt(CX0, 44, K['title'], 16, True, DARK)
txt(CX0, 62, '  ·  '.join(x for x in [MOD, kw, K['sup'], K['spd']] if x), 9.5, True, RED)
XC = CX0 + 216
ANH = K['anh']; pi = pymupdf.Pixmap(ANH); AW = K['aw']; AH = AW * pi.height / pi.width; PPI = pi.width / AW * 72; assert PPI >= 300, PPI
ax = CX0 + (196 - AW) / 2; p.insert_image(pymupdf.Rect(ax, 96, ax + AW, 96 + AH), filename=ANH)
ym = 96 + AH
if K['mat']:
    ym = head(CX0, ym + 17, 'MATERIALS', 196)
    for a_, b_ in K['mat']:
        txt(CX0, ym, a_, 8, True, GREY); txt(CX0 + 72, ym, b_, 9, False, TXT); ym += 13
assert ym < 360, ym
head(XC, 88, 'PERFORMANCE CURVE', CX1 - XC)
CR = pymupdf.Rect(XC, 102, CX1, 102 + 250)
bd = pymupdf.open(f'{W}/qh/{T}_bieu_do.pdf'); p.show_pdf_page(CR, bd, 0); bp = bd[0]; sc = CR.width / bp.rect.width
nen = max([d['rect'] for d in bp.get_drawings() if d.get('fill') and all(abs(c - 0xF4 / 255) < 0.01 for c in d['fill'][:3])], key=lambda r: r.width * r.height)
sp = [(s['text'].strip(), pymupdf.Rect(s['bbox'])) for b in bp.get_text('dict')['blocks'] for l in b.get('lines', []) for s in l['spans']]
num = lambda t: re.fullmatch(r'\d+(\.\d+)?', t)
q1 = max(float(t) for t, r in sp if num(t) and nen.y1 < r.y0 < nen.y1 + 14); h1 = max(float(t) for t, r in sp if num(t) and r.x0 > nen.x1)
X = lambda q: CR.x0 + (nen.x0 + nen.width * q / q1) * sc; Y = lambda h: CR.y0 + (nen.y1 - nen.height * h / h1) * sc
for i, (qd, hd) in enumerate(DP, 1):
    pt = pymupdf.Point(X(qd), Y(hd)); L1, L2 = f'Duty point {i}', f'{qd:g} m³/h – {hd:g} m'; col = RED if i == 1 else DARK
    p.draw_line((X(qd), Y(0)), pt, color=RED, width=0.6, dashes='[2 2] 0'); p.draw_line((X(0), Y(hd)), pt, color=RED, width=0.6, dashes='[2 2] 0')
    p.draw_circle(pt, 3.6 if i == 1 else 3.2, color=col, fill=RED if i == 1 else WHITE, width=1.1)
    w = max(FONT[True].text_length(L1, 8), FONT[False].text_length(L2, 8))
    bx = pymupdf.Rect(pt.x - w - 12, pt.y + 7, pt.x - 4, pt.y + 31) if i == 1 else pymupdf.Rect(pt.x + 6, pt.y - 31, pt.x + w + 14, pt.y - 7)
    assert CR.x0 <= bx.x0 and bx.x1 <= CR.x1 and all(not (bx.x0 < X(q) < bx.x1) for q, _ in DP), (i, bx)
    p.draw_rect(bx, color=col, fill=WHITE, width=0.6); txt(bx.x0 + 4, bx.y0 + 10, L1, 8, True, col); txt(bx.x0 + 4, bx.y0 + 21, L2, 8, False, TXT)
y = head(CX0, 372, 'PERFORMANCE DATA', CX1 - CX0)
tb = pymupdf.open(f'{W}/qh/{T}_bang.pdf'); tr = tb[0].rect
p.show_pdf_page(pymupdf.Rect(CX0, y - 6, CX0 + tr.width, y - 6 + tr.height), tb, 0); y += tr.height + 8
for l in wrap(f'Curve shown from {Q0:g} m³/h; shut-off head {H0:g} m at Q = 0. Duty points 1 and 2 as specified; other head values are read on the performance curve.', 9, CX1 - CX0):
    txt(CX0, y, l, 9, False, GREY); y += 12
y += 14; xa, wa = CX0, 250; ya = head(xa, y, 'APPLICATIONS', wa)
for s in K['app']:
    p.draw_circle((xa + 2.5, ya - 3), 1.3, color=None, fill=RED); txt(xa + 9, ya, s, 9); ya += 12
xb = CX0 + 280; yb = head(xb, y, 'DESIGN' if T != 'PR' else 'FEATURES', CX1 - xb)
for s in K['des']:
    p.draw_circle((xb + 2.5, yb - 3), 1.3, color=None, fill=RED); txt(xb + 9, yb, s, 9); yb += 12
assert max(ya, yb) < 560, (ya, yb)
p.draw_line((CX0, 566), (CX1, 566), color=LINE, width=0.5); txt(CX0, 580, 'REDPUMP  /  ' + K['foot'], 7.5, True, GREY); txt(CX1, 580, '01 / 01', 7.5, True, GREY, 'r')
canon = {}
for f in p.get_fonts(full=True):
    if f[4] in ('LR', 'LB'): canon[f[3].split('+')[-1]] = f[0]
for x in range(1, doc.xref_length()):
    for key in ('Resources/Font', 'Font'):
        try: t, v = doc.xref_get_key(x, key)
        except Exception: continue
        if t != 'dict': continue
        def rep(mm):
            fx = int(mm.group(2)); base = doc.xref_get_key(fx, 'BaseFont')[1].lstrip('/').split('+')[-1]
            return f'/{mm.group(1)} {canon.get(base, fx)} 0 R'
        nv = re.sub(r'/([\w.-]+)\s+(\d+)\s+0\s+R', rep, v)
        if nv != v: doc.xref_set_key(x, key, nv)
doc.set_metadata({'title': f'REDPUMP - {MOD}', 'author': 'REDPUMP'}); doc.subset_fonts()
doc.save(OUT, garbage=4, deflate=True); print('saved', OUT, os.path.getsize(OUT), 'ảnh %.0f ppi' % PPI)
