# -*- coding: utf-8 -*-
"""REDPUMP CM 40-250/11 — catalogue riêng 1 trang A4 ngang (23/11/2026, phiên CLAUDE_20261123, QĐ 191).
Số: CM.xlsx (mk_xlsx.py) theo lời anh; mức giữa SUY RA. Giao diện REDPUMP (như GDL/TKP). Ảnh + vật liệu: bản chính REDPUMP - Bơm trục ngang CM.
Dùng: python build_cm.py <gốc kho> <thư mục làm> <tệp ra>"""
import sys, os, re, pymupdf, openpyxl
R, W, OUT = sys.argv[1:4]
FR, FB = R + '/vendor/fonts/LiberationSans-Regular.ttf', R + '/vendor/fonts/LiberationSans-Bold.ttf'
def rgb(h): h = h.lstrip('#'); return tuple(int(h[i:i+2], 16) / 255 for i in (0, 2, 4))
DARK, RED, GREY, TXT, WHITE, LINE = rgb('2B2E33'), rgb('A31A1F'), rgb('6B6F75'), rgb('222428'), (1, 1, 1), rgb('D9D4D1')
LIGHT, PINK = rgb('C9CDD2'), rgb('E8767B')
LOGO = R + '/KHO_ANH/Bom_chim_nuoc_thai_FC_inox/eb3ac079a784.jpeg'; ANH = R + '/KHO_ANH/Bom_truc_ngang_CM/b5925cb132f7.jpeg'
W_, H_ = 842, 595; COL = 238; CX0, CX1 = COL + 26, W_ - 34
wb = openpyxl.load_workbook(W + '/CM.xlsx', data_only=True)
md = [r for r in wb['MODEL'].iter_rows(min_row=2, values_only=True)][0]
QH = {r[2]: r[3] for r in wb['QH'].iter_rows(min_row=2, values_only=True)}
MOD = md[2]; QD, HD = map(float, re.search(r'điểm làm việc ([\d.]+) m³/h – ([\d.]+) m', md[11]).groups())
Q1 = max(QH); H0, H1 = QH[0], QH[Q1]
assert MOD == 'CM 40-250/11' and (QD, HD) == (30, 60) and QH[QD] == HD and (H0, Q1, H1) == (68, 42, 50) and QH[18] == 64
fs = lambda v: f'{v:g}'.replace('.', '.')
sys.path.insert(0, R + '/tools'); from dung_trang import trang_moi, KIEU_HEAD, luu
doc, tr = trang_moi(R, W_, H_); p = tr.p; FONT = tr.F; FONT[True] = tr.F['LB']
txt = lambda x, y, s, size, bold=False, color=TXT, align='l': tr.txt(x, y, s, size, bold, color, align)
wrap = tr.wrap
def head(x, y, s, w, color=DARK, line=RED): return tr.head(x, y, s, w, **dict(KIEU_HEAD['REDPUMP'], color=color, line=line))

# ---- cột tối
p.draw_rect(pymupdf.Rect(0, 0, COL, H_), color=None, fill=DARK); p.draw_rect(pymupdf.Rect(COL - 5, 0, COL, H_), color=None, fill=RED)
txt(28, 56, 'CM SERIES  ·  CENTRIFUGAL PUMP', 9, True, LIGHT)
txt(28, 100, MOD, 24, True, PINK)
y = 124
for l in wrap('Single-stage end-suction centrifugal pump, close-coupled to a three-phase motor.', 9.5, COL - 56): txt(28, y, l, 9.5, False, LIGHT); y += 13
y += 18; y = head(28, y, 'MAIN DATA', COL - 56, WHITE) + 2
for a, b in [('Power P2', f'{md[3]:g} kW / {md[4]} HP'), ('Duty point', f'{QD:g} m³/h – {HD:g} m'), ('Flow range', f'0 – {Q1:g} m³/h'),
             ('Head range', f'{H0:g} – {H1:g} m'), ('Suction / discharge', 'DN65 / DN40'), ('Speed', 'n ≈ 2900 /min (2 poles)'),
             ('Power supply', '3~ 380–415 V 50 Hz'), ('Motor', 'Class F  ·  IP 55  ·  S1')]:
    txt(28, y, a, 8, True, LIGHT); txt(116, y, b, 9, True, WHITE); y += 16
y += 16; y = head(28, y, 'MODEL CODE', COL - 56, WHITE) + 4
for c, d in [('CM', 'Pump with square motor'), ('40', 'Discharge size (mm)'), ('250', 'Nominal impeller size (mm)'), ('11', 'Rated power (kW)')]:
    txt(28, y, c, 11, True, PINK); txt(68, y, d, 9, False, WHITE); y += 15
assert y < 560, y

# ---- phải
pix = pymupdf.Pixmap(LOGO); k = min(104 / pix.width, 46 / pix.height)
p.insert_image(pymupdf.Rect(CX1 - pix.width * k, 18, CX1, 18 + pix.height * k), filename=LOGO)
txt(CX0, 44, 'CLOSE-COUPLED CENTRIFUGAL PUMP', 16, True, DARK)
txt(CX0, 62, f'{MOD}  ·  11 kW  ·  3~ 380–415 V 50 Hz  ·  n ≈ 2900 /min', 9.5, True, RED)
XC = CX0 + 216
pi = pymupdf.Pixmap(ANH); AW = 196; AH = AW * pi.height / pi.width; PPI = pi.width / AW * 72; assert PPI >= 300, PPI
p.insert_image(pymupdf.Rect(CX0, 96, CX0 + AW, 96 + AH), filename=ANH)
ym = head(CX0, 96 + AH + 17, 'MATERIALS', AW)
for a_, b_ in [('Casing', 'Grey cast iron'), ('Impeller', 'Cast iron / AISI 304 / Brass'), ('Shaft', '45# steel / AISI 304'), ('Shaft seal', 'Mechanical seal'), ('Bearing', 'Grease-lubricated rolling bearings'), ('T max', '120 °C')]:
    txt(CX0, ym, a_, 8, True, GREY); txt(CX0 + 58, ym, b_, 9, False, TXT); ym += 13
assert ym < 360, ym
head(XC, 88, 'PERFORMANCE CURVE', CX1 - XC)
CR = pymupdf.Rect(XC, 102, CX1, 102 + 250)
tr.chen_pdf(W + '/qh/bd.pdf', CR); tr.diem_lam_viec(W + '/qh/bd.pdf', CR, QD, HD, RED, DARK, WHITE)
y = head(CX0, 372, 'PERFORMANCE DATA', CX1 - CX0)
tb = pymupdf.open(W + '/qh/bang.pdf'); rr = tb[0].rect
p.show_pdf_page(pymupdf.Rect(CX0, y - 6, CX0 + rr.width, y - 6 + rr.height), tb, 0); y += rr.height + 8
for l in wrap(f'Head at 0, 18, 30 (duty point) and {Q1:g} m³/h as specified; other head values are read on the performance curve.', 9, CX1 - CX0):
    txt(CX0, y, l, 9, False, GREY); y += 12
y += 14; xa, wa = CX0, 250; ya = head(xa, y, 'APPLICATIONS', wa)
ya = tr.bullets(xa, ya, ['Water supply and pressure boosting', 'Industrial water transfer and circulation', 'Irrigation, cooling and heating systems'], 999, cham=RED, color=TXT, buoc=12, cach=0, kieu='tron')
xb = CX0 + 280; yb = head(xb, y, 'DESIGN', CX1 - xb)
yb = tr.bullets(xb, yb, ['Single-stage, end-suction, close-coupled design', 'Axial suction DN65, radial discharge DN40', 'Two-pole motor, n ≈ 2900 /min'], 999, cham=RED, color=TXT, buoc=12, cach=0, kieu='tron')
assert max(ya, yb) < 560, (ya, yb)
p.draw_line((CX0, 566), (CX1, 566), color=LINE, width=0.5); txt(CX0, 580, 'REDPUMP  /  CM SERIES', 7.5, True, GREY); txt(CX1, 580, '01 / 01', 7.5, True, GREY, 'r')
luu(doc, OUT, 'REDPUMP - CM 40-250/11 close-coupled centrifugal pump', 'REDPUMP'); print('saved', OUT, os.path.getsize(OUT), 'ảnh %.0f ppi' % PPI)
