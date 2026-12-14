# -*- coding: utf-8 -*-
"""PEROTAC 2CDX200/50 (5.5 kW) — catalogue riêng 1 trang A4 ngang (14/12/2026, QĐ 199). Giao diện PEROTAC (trắng, xanh navy).
Chữ lấy bằng mã từ CATALOG SUA/CATALOGUE DA DUYET/PEROTAC/PEROTAC - Bơm trục ngang 2CDX.pdf tr.1; số: 2CDX.xlsx (mk_xlsx.py).
Dùng: python build.py <gốc kho> <thư mục làm> <tệp ra>"""
import sys, os, re, pymupdf, openpyxl
R, W, OUT = sys.argv[1:4]
FR, FB = R + '/vendor/fonts/LiberationSans-Regular.ttf', R + '/vendor/fonts/LiberationSans-Bold.ttf'
def rgb(h): h = h.lstrip('#'); return tuple(int(h[i:i+2], 16) / 255 for i in (0, 2, 4))
NAVY, BLUE, TXT, GREY, BAND, WHITE = rgb('13334D'), rgb('1A669E'), rgb('1F3847'), rgb('5C6E78'), rgb('EDF5FA'), (1, 1, 1)
W_, H_ = 842, 595; ML, MR = 34, 808; LW = 236; RX = ML + LW + 30
DD = R + '/CATALOG SUA/CATALOGUE DA DUYET/PEROTAC/PEROTAC - Bơm trục ngang 2CDX.pdf'
L = [s.strip() for s in pymupdf.open(DD)[0].get_text().splitlines() if s.strip()]
def khoi(a, b):
    i = L.index(a); out = []
    for s in L[i + 1:L.index(b, i + 1)]:
        if out and (s[0].isdigit() or s[0].islower()): out[-1] += ' ' + s
        else: out.append(s)
    return out
COND = khoi('OPERATING CONDITIONS', 'MATERIALS'); MAT = khoi('MATERIALS', 'APPLICATIONS'); APP = khoi('APPLICATIONS', 'PERFORMANCE CURVES')
SUB = 'Stainless steel horizontal twin-impeller centrifugal pump'; assert SUB in L
TD = [s for s in khoi('TECHNICAL DATA', 'PEROTAC  /  2CDX SERIES') if not re.search(r'[Ss]ingle-phase|DNA|capacitor', s)]
assert COND == ['Maximum working pressure: 8 bar', 'Maximum liquid temperature: 110 °C'] and len(MAT) == 4 and len(APP) == 5, (COND, MAT, APP)
assert any(s.startswith('T.E.F.C.') for s in TD) and any(s.startswith('Thermal protection') for s in TD), TD
wb = openpyxl.load_workbook(W + '/2CDX.xlsx', data_only=True); md = [r for r in wb['MODEL'].iter_rows(min_row=2, values_only=True)][0]
QH = {r[2]: r[3] for r in wb['QH'].iter_rows(min_row=2, values_only=True)}; MOD = md[2]; Q0, Q1 = min(QH), max(QH)
assert (MOD, md[3], md[4], QH[Q0], Q1) == ('2CDX200/50', 5.5, 7.5, 71.5, 16)
doc = pymupdf.open(); p = doc.new_page(width=W_, height=H_)
p.insert_font(fontname='LR', fontfile=FR); p.insert_font(fontname='LB', fontfile=FB)
FONT = {False: pymupdf.Font(fontfile=FR), True: pymupdf.Font(fontfile=FB)}
def txt(x, y, s, size, bold=False, color=TXT, align='l'):
    w = FONT[bold].text_length(s, size); x = x - w if align == 'r' else x
    p.insert_text((x, y), s, fontname='LB' if bold else 'LR', fontsize=size, color=color); return w
def wrap(s, size, width, bold=False):
    out, cur = [], ''
    for w in s.split():
        c = (cur + ' ' + w).strip()
        if FONT[bold].text_length(c, size) <= width: cur = c
        else: out.append(cur); cur = w
    return out + [cur]
def head(x, y, s, w): txt(x, y, s, 9.5, True, BLUE); p.draw_line((x, y + 4), (x + w, y + 4), color=BLUE, width=0.6); return y + 17
def bullets(x, y, items, w):
    for s in items:
        ls = wrap(s, 9, w - 10)
        p.draw_rect(pymupdf.Rect(x, y - 5.5, x + 3, y - 2.5), color=None, fill=BLUE)
        for l in ls: txt(x + 9, y, l, 9); y += 11.5
        y += 1.5
    return y
# đầu trang
LOGO = R + '/KHO_ANH/Bom_chim_nuoc_thai_FC_inox/f05538b98e09.jpeg'
p.insert_image(pymupdf.Rect(30, 14, 165, 60), filename=LOGO)
txt(MR, 40, MOD, 24, True, NAVY, 'r'); txt(MR, 56, SUB, 9.5, False, GREY, 'r')
txt(MR, 70, f'{md[3]:g} kW  |  3~ 380–415 V  |  50 Hz  |  2-pole motor', 9.5, True, BLUE, 'r')
p.draw_line((ML, 80), (MR, 80), color=NAVY, width=1.2)
# cột trái
ANH = R + '/KHO_ANH/Bom_truc_ngang_2CDX/da662f95a131.jpeg'; pi = pymupdf.Pixmap(ANH); AW = 116; AH = AW * pi.height / pi.width; PPI = pi.width / AW * 72; assert PPI >= 300
p.insert_image(pymupdf.Rect(ML + (LW - AW) / 2, 90, ML + (LW + AW) / 2, 90 + AH), filename=ANH)
y = head(ML, 90 + AH + 18, 'MAIN DATA', LW)
for a, b in [('Power P2', f'{md[3]:g} kW / {md[4]:g} HP'), ('Max. flow', f'{Q1:g} m³/h'), ('Max. head', f'{QH[Q0]:g} m'), ('Power supply', '3~ 380–415 V 50 Hz'),
             ('Suction / discharge', '1½" / 1"  (Ø 49 / 34 mm)'), ('Motor', '2-pole  ·  Class F  ·  IP55')]:
    p.draw_rect(pymupdf.Rect(ML, y - 9.5, ML + LW, y + 3.5), color=None, fill=BAND) if (y // 1) % 2 == 0 else None
    txt(ML + 4, y, a, 8.5, True, GREY); txt(ML + 100, y, b, 9, True, NAVY); y += 14
y = head(ML, y + 10, 'OPERATING CONDITIONS', LW); y = bullets(ML, y, COND, LW)
y = head(ML, y + 8, 'MATERIALS', LW); y = bullets(ML, y, MAT, LW)
assert y < 565, y
# cột phải
yc = head(RX, 98, 'PERFORMANCE CURVE', MR - RX)
p.show_pdf_page(pymupdf.Rect(RX, yc - 6, MR, yc - 6 + 240), pymupdf.open(W + '/qh/bieu_do.pdf'), 0)
yt = head(RX, yc + 252, 'PERFORMANCE DATA', MR - RX); tb = pymupdf.open(W + '/qh/bang.pdf'); tr = tb[0].rect
p.show_pdf_page(pymupdf.Rect(RX, yt - 6, RX + tr.width, yt - 6 + tr.height), tb, 0); yt += tr.height + 4
for l in wrap(f'Head values from 3.6 to 12.6 m³/h as the standard 2CDX200/50 curve; 14.4 and {Q1:g} m³/h extend the same curve to the maximum flow.', 9, MR - RX): txt(RX, yt, l, 9, False, GREY); yt += 11
yb = yt + 14; CW = (MR - RX - 24) / 2
ya = head(RX, yb, 'APPLICATIONS', CW); ya = bullets(RX, ya, APP, CW)
yd = head(RX + CW + 24, yb, 'TECHNICAL DATA', CW); yd = bullets(RX + CW + 24, yd, TD + ['Three-phase 3~ 380–415 V, 50 Hz'], CW)
assert max(ya, yd) < 565, (ya, yd)
p.draw_line((ML, 572), (MR, 572), color=NAVY, width=0.6); txt(ML, 584, 'PEROTAC  /  2CDX SERIES', 7.5, True, GREY); txt(MR, 584, '01 / 01', 7.5, True, GREY, 'r')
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
doc.set_metadata({'title': f'PEROTAC - {MOD} stainless steel horizontal twin-impeller centrifugal pump', 'author': 'PEROTAC'}); doc.subset_fonts()
doc.save(OUT, garbage=4, deflate=True); print('saved', OUT, os.path.getsize(OUT), 'ảnh %.0f ppi' % PPI, 'TD', TD)
