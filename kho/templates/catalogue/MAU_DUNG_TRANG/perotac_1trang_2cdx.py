# -*- coding: utf-8 -*-
"""PEROTAC 2CDX200/50 (5.5 kW) — catalogue riêng 1 trang A4 ngang (QĐ 199–200), viết lại bằng tools/dung_trang.py.
Dùng: python build.py <gốc kho> <thư mục làm> <tệp ra>"""
import sys, re, os, openpyxl
R, W, OUT = sys.argv[1:4]; sys.path.insert(0, R + '/tools')
from dung_trang import *
NAVY, BLUE, TXT, GREY, BAND = rgb('13334D'), rgb('1A669E'), rgb('1F3847'), rgb('5C6E78'), rgb('EDF5FA')
W_, H_ = 842, 595; ML, MR = 34, 808; LW = 236; RX = ML + LW + 30; HK = KIEU_HEAD['PEROTAC']
DD = R + '/CATALOG SUA/CATALOGUE DA DUYET/PEROTAC/PEROTAC - Bơm trục ngang 2CDX.pdf'
COND, MAT, APP = khoi_chu(DD, 0, 'OPERATING CONDITIONS', 'MATERIALS'), khoi_chu(DD, 0, 'MATERIALS', 'APPLICATIONS'), khoi_chu(DD, 0, 'APPLICATIONS', 'PERFORMANCE CURVES')
SUB = 'Stainless steel horizontal twin-impeller centrifugal pump'; assert SUB in dong_chu(DD)
TD = [s for s in khoi_chu(DD, 0, 'TECHNICAL DATA', 'PEROTAC  /  2CDX SERIES') if not re.search(r'[Ss]ingle-phase|DNA|capacitor', s)]
assert COND == ['Maximum working pressure: 8 bar', 'Maximum liquid temperature: 110 °C'] and len(MAT) == 4 and len(APP) == 5
wb = openpyxl.load_workbook(W + '/2CDX.xlsx', data_only=True); md = [r for r in wb['MODEL'].iter_rows(min_row=2, values_only=True)][0]
QH = {r[2]: r[3] for r in wb['QH'].iter_rows(min_row=2, values_only=True)}; MOD = md[2]; Q0, Q1 = min(QH), max(QH)
assert (MOD, md[3], md[4], QH[Q0], Q1) == ('2CDX200/50', 5.5, 7.5, 71.5, 16)
doc, tr = trang_moi(R, W_, H_); p = tr.p
txt = lambda x, y, s, size, bold=False, color=TXT, align='l': tr.txt(x, y, s, size, bold, color, align)
head = lambda x, y, s, w: tr.head(x, y, s, w, **HK)
bullets = lambda x, y, items, w: tr.bullets(x, y, items, w, cham=BLUE, color=TXT)
p.insert_image(pymupdf.Rect(30, 14, 165, 60), filename=R + '/KHO_ANH/Bom_chim_nuoc_thai_FC_inox/f05538b98e09.jpeg')
txt(MR, 40, MOD, 24, True, NAVY, 'r'); txt(MR, 56, SUB, 9.5, False, GREY, 'r')
txt(MR, 70, f'{md[3]:g} kW  |  3~ 380–415 V  |  50 Hz  |  2-pole motor', 9.5, True, BLUE, 'r')
p.draw_line((ML, 80), (MR, 80), color=NAVY, width=1.2)
ANH = R + '/KHO_ANH/Bom_truc_ngang_2CDX/da662f95a131.jpeg'; pi = pymupdf.Pixmap(ANH); AW = 116
AH, PPI = tr.anh(ANH, ML + (LW - AW) / 2, 90, AW, ppi_min=300)
y = head(ML, 90 + AH + 18, 'MAIN DATA', LW)
for a, b in [('Power P2', f'{md[3]:g} kW / {md[4]:g} HP'), ('Max. flow', f'{Q1:g} m³/h'), ('Max. head', f'{QH[Q0]:g} m'), ('Power supply', '3~ 380–415 V 50 Hz'),
             ('Suction / discharge', '1½" / 1"  (Ø 49 / 34 mm)'), ('Motor', '2-pole  ·  Class F  ·  IP55')]:
    p.draw_rect(pymupdf.Rect(ML, y - 9.5, ML + LW, y + 3.5), color=None, fill=BAND) if (y // 1) % 2 == 0 else None
    txt(ML + 4, y, a, 8.5, True, GREY); txt(ML + 100, y, b, 9, True, NAVY); y += 14
y = head(ML, y + 10, 'OPERATING CONDITIONS', LW); y = bullets(ML, y, COND, LW)
y = head(ML, y + 8, 'MATERIALS', LW); y = bullets(ML, y, MAT, LW); assert y < 565, y
yc = head(RX, 98, 'PERFORMANCE CURVE', MR - RX)
tr.chen_pdf(W + '/qh/bieu_do.pdf', pymupdf.Rect(RX, yc - 6, MR, yc - 6 + 240))
yt = head(RX, yc + 252, 'PERFORMANCE DATA', MR - RX); tb = pymupdf.open(W + '/qh/bang.pdf'); r_ = tb[0].rect
p.show_pdf_page(pymupdf.Rect(RX, yt - 6, RX + r_.width, yt - 6 + r_.height), tb, 0); yt += r_.height + 4
for l in tr.wrap(f'Head values from 3.6 to 12.6 m³/h as the standard 2CDX200/50 curve; 14.4 and {Q1:g} m³/h extend the same curve to the maximum flow.', 9, MR - RX): txt(RX, yt, l, 9, False, GREY); yt += 11
yb = yt + 14; CW = (MR - RX - 24) / 2
ya = head(RX, yb, 'APPLICATIONS', CW); ya = bullets(RX, ya, APP, CW)
yd = head(RX + CW + 24, yb, 'TECHNICAL DATA', CW); yd = bullets(RX + CW + 24, yd, TD + ['Three-phase 3~ 380–415 V, 50 Hz'], CW)
assert max(ya, yd) < 565, (ya, yd)
p.draw_line((ML, 572), (MR, 572), color=NAVY, width=0.6); txt(ML, 584, 'PEROTAC  /  2CDX SERIES', 7.5, True, GREY); txt(MR, 584, '01 / 01', 7.5, True, GREY, 'r')
luu(doc, OUT, f'PEROTAC - {MOD} stainless steel horizontal twin-impeller centrifugal pump', 'PEROTAC'); print('saved', OUT, os.path.getsize(OUT), 'ảnh %.0f ppi' % PPI)
