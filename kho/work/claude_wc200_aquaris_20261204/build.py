# -*- coding: utf-8 -*-
"""AQUARIS 200WC600-15-45 + 200WC600-20-55 — catalogue riêng 1 trang (khổ trang WC 1208×826 pt), sửa từ trang 200WC (tr.6) của bản chính
AQUARIS - Bơm cắt rác WC.pdf (QĐ 195). Số: WC200A.xlsx (mk_xlsx.py). Vẽ lại biểu đồ + bảng theo đúng kiểu trang gốc (màu, nét, cỡ chữ đo từ trang gốc).
Dùng: python build.py <gốc kho> <WC200A.xlsx> <tệp ra>"""
import sys, re, pymupdf, openpyxl
R, XL, OUT = sys.argv[1:4]
def rgb(h): return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
GREEN, MUTE, TXT, BG, GRID = rgb('0d6159'), rgb('5c6e73'), rgb('1f3036'), rgb('f0f7f5'), rgb('d4e0de')
MAU = [rgb('0b6158'), rgb('c0392b')]
wb = openpyxl.load_workbook(XL, data_only=True)
MD = [r for r in wb['MODEL'].iter_rows(min_row=2, values_only=True)]; QH = {}
for r in wb['QH'].iter_rows(min_row=2, values_only=True): QH.setdefault(r[1], []).append((r[2], r[3]))
TEN = [r[2] for r in MD]; assert TEN == ['200WC600-15-45', '200WC600-20-55']
NM = {r[2]: float(re.search(r'n_mu ([\d.]+)', r[11]).group(1)) for r in MD}; HMX = {m: QH[m][0][1] for m in TEN}
QM = max(q for q, h in QH[TEN[0]]); HE = 5
goc = pymupdf.open(R + '/CATALOG SUA/CATALOGUE DA DUYET/AQUARIS/AQUARIS - Bơm cắt rác WC.pdf')
doc = pymupdf.open(); doc.insert_pdf(goc, from_page=5, to_page=5); p = doc[0]
FF = {'WR': R + '/vendor/fonts/LiberationSans-Regular.ttf', 'WB': R + '/vendor/fonts/LiberationSans-Bold.ttf', 'LTB': R + '/vendor/fonts/Lato-Bold.ttf'}
FO = {k: pymupdf.Font(fontfile=v) for k, v in FF.items()}
def sp(): return [s for b in p.get_text('dict')['blocks'] for l in b.get('lines', []) for s in l['spans'] if s['text'].strip()]
def tim(t, y=None): return [s for s in sp() if s['text'].strip() == t and (y is None or abs(s['bbox'][1] - y) < 1.5)]
# ---- xoá
chu = []
for t, y in [('11 – 37 kW', None), ('780 m³/h', None), ('40 m', None), ('06 / 08', None), ('Single-phase: 220–240 V / 50 Hz', None), ('It can work in water containing fiber', None),
             ('Curve tolerance according to ISO 9906', None), ('WCD: single-phase 1~', None), ('200', 246.5), ('9', 261.5), ('11', 276.5), ('3~  380–415 V   /   1~  220–240 V', None), ('Three-phase: 380–415 V / 50 Hz', None), ('PERFORMANCE DATA', None)]:
    f = tim(t, y); assert len(f) == 1, (t, len(f)); chu.append(pymupdf.Rect(f[0]['bbox']) + (-0.5, 0.5, 0.5, -0.5))
for r in chu: p.add_redact_annot(r)
p.apply_redactions(images=0, graphics=0)
for r in [(445, 195, 885, 502), (430, 548, 1170, 700)]: p.add_redact_annot(pymupdf.Rect(r))
p.apply_redactions(images=0, graphics=1)
for k, v in FF.items(): p.insert_font(fontname=k, fontfile=v)
def t(x, ytop, s, size, f='WR', col=TXT, al='l'):
    w = FO[f].text_length(s, size); x = x - w if al == 'r' else x - w / 2 if al == 'c' else x
    asc = 0.987 if f == 'LTB' else 0.905; lech = (size * 1.117 - size) / 2 if f != 'LTB' else 0
    p.insert_text((x, ytop + size * asc), s, fontname=f, fontsize=size, color=col); return w
# ---- ô tóm tắt, cách đọc mã, động cơ, chân trang
t(501.6, 137.9, '45 – 55 kW', 15, 'LTB', GREEN, 'c'); t(800.1, 137.9, f'{QM} m³/h', 15, 'LTB', GREEN, 'c'); t(949.3, 137.9, f'{max(HMX.values()):g} m', 15, 'LTB', GREEN, 'c')
for y, s_ in [(246.5, '600'), (261.5, '15'), (276.5, '45')]: t(914, y, s_, 10.5, 'WB', GREEN)
t(40, 584.4, 'Three-phase: 380–415 V / 50 Hz', 8.4); t(40, 596.8, 'It can work in water containing fiber', 8.4); t(40, 609.2, 'Curve tolerance according to ISO 9906', 8.4)
t(1168.2, 803.8, '01 / 01', 8.0, 'WR', MUTE, 'r')
# ---- biểu đồ (khung vẽ như trang gốc: 530–858 × 202–468)
x0, y0, x1, y1 = 530, 202, 858, 560; HM = 35; DY = 92      # 2 mã: biểu đồ cao thêm 92 pt, bảng dời xuống 92 pt cho kín trang
X = lambda q: x0 + (x1 - x0) * q / QM; Y = lambda h: y1 - (y1 - y0) * h / HM
for h in range(0, HM + 1, 5): p.draw_line((x0, Y(h)), (x1, Y(h)), color=GRID, width=0.55); t(865, Y(h) - 4.25, str(h), 7.6, 'WR', MUTE)
for q in range(0, QM + 1, 100):
    p.draw_line((X(q), y0), (X(q), y1), color=GRID, width=0.55); t(X(q), y1 + 7.8, str(q), 8.0, 'WB', GREEN, 'c'); t(X(q), y1 + 21.5, f'{q * 1000 / 60:.0f}', 7.2, 'WR', MUTE, 'c')
p.draw_line((x0, y0), (x0, y1), color=MUTE, width=0.7); p.draw_line((x0, y1), (x1, y1), color=MUTE, width=0.7)
t(521, y1 + 8.1, 'Q (m³/h)', 7.6, 'WB', GREEN, 'r'); t(521, y1 + 21.5, 'Q (l/min)', 7.2, 'WR', MUTE, 'r')
for m, c in zip(TEN, MAU):
    hm, n = HMX[m], NM[m]; pts = [pymupdf.Point(X(QM * i / 200), Y(hm - (hm - HE) * (i / 200) ** n)) for i in range(201)]
    sh = p.new_shape(); sh.draw_polyline(pts); sh.finish(color=c, width=1.15, closePath=False, lineCap=1, lineJoin=1); sh.commit()
    p.draw_line((x0 - 6, Y(hm)), (x0, Y(hm)), color=c, width=0.4); t(521, Y(hm) - 4.35, m, 7.8, 'WB', c, 'r')
# ---- bảng (mỗi mã một dòng như trang gốc; cột Q 0…1100 bước 100)
QC = list(range(0, QM + 1, 100)); cw = (1168.2 - 700) / len(QC)
T0 = 552 + DY; t(432, 534.3 + DY, 'PERFORMANCE DATA', 9.6, 'WB', GREEN)
p.draw_rect(pymupdf.Rect(432, T0, 1168.2, T0 + 34), color=None, fill=BG); p.draw_line((432, T0), (1168.2, T0), color=GREEN, width=1.1); p.draw_line((432, T0 + 34), (1168.2, T0 + 34), color=GREEN, width=1.1)
t(442, T0 + 5.8, 'MODEL', 8.0, 'WB', GREEN); t(442, T0 + 20.3, '3~  380–415 V', 6.8, 'WR', MUTE); t(614, T0 + 5.2, 'P', 8.6, 'WB', GREEN); t(620, T0 + 9.7, '2', 5.8, 'WB', GREEN)
t(594.8, T0 + 20, 'kW', 7.2, 'WR', MUTE); t(631, T0 + 20, 'HP', 7.2, 'WR', MUTE); t(660, T0 + 12.4, 'Q', 8.6, 'WB', GREEN); t(695, T0 + 6.2, 'm³/h', 7.0, 'WR', GREEN, 'r'); t(695, T0 + 20.9, 'l/min', 7.0, 'WR', MUTE, 'r')
for j, q in enumerate(QC): cx = 700 + (j + 0.5) * cw; t(cx, T0 + 5.3, str(q), 8.0, 'WB', GREEN, 'c'); t(cx, T0 + 20.9, f'{q * 1000 / 60:.0f}', 7.0, 'WR', MUTE, 'c')
rh = 21.5; yb = T0 + 34 + rh * len(TEN)
p.draw_rect(pymupdf.Rect(654, T0 + 34.6, 700, yb), color=None, fill=BG); t(677, (T0 + 34 + yb) / 2 - 4.5, 'H (m)', 8.0, 'WB', GREEN, 'c')
for i, (m, c, r) in enumerate(zip(TEN, MAU, MD)):
    ya = T0 + 34 + i * rh; p.draw_rect(pymupdf.Rect(433, ya + 4.5, 436.4, ya + 17), color=None, fill=c)
    t(442, ya + 6.2, m, 8.2, 'WB'); t(564.2, ya + 7.5, '3~', 6.8, 'WR', MUTE); t(600, ya + 6.2, f'{r[3]:g}', 8.2, 'WR', TXT, 'c'); t(636, ya + 6.2, f'{r[4]:g}', 8.2, 'WR', TXT, 'c')
    hq = dict(QH[m])
    for j, q in enumerate(QC): t(700 + (j + 0.5) * cw, ya + 6.2, f'{hq[q]:g}', 8.2, 'WR', TXT, 'c')
    if i < len(TEN) - 1: p.draw_line((432, ya + rh), (654, ya + rh), color=GRID, width=0.5); p.draw_line((700, ya + rh), (1168.2, ya + rh), color=GRID, width=0.5)
p.draw_line((432, yb), (1168.2, yb), color=GREEN, width=0.8)
doc.set_metadata({'title': 'AQUARIS - WC SERIES 200WC600-15-45, 200WC600-20-55', 'author': 'AQUARIS'}); doc.subset_fonts(); doc.save(OUT, garbage=4, deflate=True)
print('saved', OUT)
