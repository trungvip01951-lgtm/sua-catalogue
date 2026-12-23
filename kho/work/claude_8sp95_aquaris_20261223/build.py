# -*- coding: utf-8 -*-
"""AQUARIS 8SP95-5 / -12 / -16 — 3 catalogue riêng, mỗi mã 1 PDF 2 trang A4 dọc (báo giá A Nam 23/12/2026).
Số: 8SP95.xlsx (mk_xlsx.py, chép từ DU_LIEU/SP.xlsx). Chữ mô tả + vật liệu: lấy bằng mã từ tr.33 bản đã duyệt AQUARIS - Bơm giếng SP.pdf.
Trục EN 1.4057, hiệu suất 76 %, biến tần, xuất xứ + CO/CQ: lời anh 23/12/2026 15:32 (QĐ 217), không có trong hồ sơ hãng tiêu chuẩn.
Đường Q–H: H = H0 − a·Q − b·(Q/110)^n, khớp số hãng; đi đúng Q = 0, 100, 110; lệch bảng ≤ 1,5 %. Điểm làm việc đặt đúng toạ độ yêu cầu, KHÔNG kéo đường.
Dùng: python build.py <gốc kho> <8SP95.xlsx> <thư mục ra>"""
import sys, math, openpyxl, numpy as np, pymupdf
from scipy.optimize import least_squares
R, XL, OUT = sys.argv[1:4]
sys.path.insert(0, R + '/tools'); from dung_trang import *
GREEN, TXT, MUTE, BG, GRID = rgb('0D6159'), rgb('1F3036'), rgb('55676C'), rgb('F0F7F5'), rgb('D4E0DE')
IT = [rgb('009246'), rgb('FFFFFF'), rgb('CE2B37')]; DO = rgb('B3202C'); XANH = rgb('0072B2')
W, H_, L, RR = 595, 842, 36, 559
PH = {'LR': R + '/vendor/fonts/Lato-Regular.ttf', 'LB': R + '/vendor/fonts/Lato-Bold.ttf'}
DUYET = R + '/CATALOG SUA/CATALOGUE DA DUYET/AQUARIS/AQUARIS - Bơm giếng SP.pdf'
g33 = pymupdf.open(DUYET)[32]
LOGO = R + '/KHO_ANH/Bom_gieng_SP/3b731ec5678c.jpeg'; ANH = R + '/KHO_ANH/Bom_gieng_SP/5e76c8b495d6.jpeg'
wb = openpyxl.load_workbook(XL, data_only=True); it = lambda s: list(wb[s].iter_rows(min_row=2, values_only=True))
MD = {r[2]: r for r in it('MODEL')}; DLV = {r[0]: r for r in it('DIEM_LAM_VIEC')}; QH = {}
for r in it('QH'): QH.setdefault(r[1], []).append((r[2], r[3]))
DAT = {r[1] for r in it('THONG_TIN') if r[0] == 'dat_hang'}      # bản đặt hàng: chỉ 3 điểm có nguồn, ghi rõ made-to-order (QĐ 216)
g34 = pymupdf.open(DUYET)[33]
def dai(m):                                          # cột Length mm, dòng của mã ở bảng tr.34
    y = [s for s in spans(g34) if s['text'].strip() == m and s['bbox'][0] < 60 and s['bbox'][1] > 600][0]['bbox'][1]
    return int([s for s in spans(g34) if abs(s['bbox'][1] - y) < 1 and s['bbox'][0] > 530][0]['text'])
VL = {}                                              # bảng vật liệu tr.33
for s in spans(g33):
    x, y = s['bbox'][0], s['bbox'][1]
    if 450 < y < 665: VL.setdefault(round(y / 15), {})['a' if x < 300 else 'b'] = s['text'].strip()
VL = [(v['a'], v['b']) for k, v in sorted(VL.items())]; assert len(VL) == 14 and ('Shaft', 'AISI 316ss') in VL, VL
TRUC = 'Stainless steel EN 1.4057 (made to order)'   # QĐ 217: anh đặt hãng làm trục EN 1.4057 cho cả 3 mã
if TRUC: VL = [(a, TRUC if a == 'Shaft' else b) for a, b in VL]
KH = lambda a, b: khoi_chu(DUYET, 32, a, b)

def dau(doc, m, n):
    p = doc.new_page(width=W, height=H_); t = Trang(p, PH)
    for i, c in enumerate(IT): p.draw_rect(pymupdf.Rect(W * i / 3, 0, W * (i + 1) / 3, 5), color=None, fill=c)
    t.txt(L, 58, m, 30, True, TXT); t.txt(L + 1, 75, 'STAINLESS STEEL SUBMERSIBLE BOREHOLE PUMP' + ('  –  MADE-TO-ORDER VERSION' if m in DAT or TRUC else ''), 9, True, GREEN)
    p.insert_image(pymupdf.Rect(RR - 113, 26, RR, 26 + 113 * 169 / 493), filename=LOGO)
    p.draw_line((L, 86), (RR, 86), color=GREEN, width=1)
    p.draw_line((L, 808), (RR, 808), color=GRID, width=0.7)
    t.txt(L, 821, f'AQUARIS  /  SP SERIES  /  {m}', 8, True, MUTE); t.txt(RR, 821, f'{n} / 2', 8, False, MUTE, 'r'); return p, t

def muc(t, x, y, s): t.txt(x, y, s, 10.5, True, GREEN); return y + 15

def hang(p, t, x, y, w, cot, ds, h=16.2, co=9, xb=None, dam=()):
    """bảng 2 cột kẻ ngang mảnh"""
    for i, (a, b) in enumerate(ds):
        if i % 2 == 0: p.draw_rect(pymupdf.Rect(x, y, x + w, y + h), color=None, fill=BG)
        t.txt(x + 7, y + h - 4.9, a, co, False, MUTE if i not in dam else DO); t.txt(x + cot, y + h - 4.9, b, co, True, TXT if i not in dam else DO); y += h
        p.draw_line((x, y), (x + w, y), color=GRID, width=0.5)
    return y

for m in QH:
    qh = QH[m]; Q = np.array([a for a, b in qh], float); Hh = np.array([b for a, b in qh], float); QM, HM = int(Q[-1]), int(Hh[0])
    kw, hp = MD[m][3], MD[m][4]; _, qd, hd, _, hb, _ = DLV[m]; tang = int(m.split('-')[1])
    f = lambda c, q: HM - c[0] * q - c[1] * (q / QM) ** c[2]
    ws = np.array([1, 1, 1, 1, 1, 60, 60.])
    if m in DAT:                                     # số mũ giữ như đường tiêu chuẩn của mã, a và b giải qua đúng 2 điểm còn lại
        n = 8.0159; c = np.append(np.linalg.solve([[q, (q / QM) ** n] for q in (100, QM)], [HM - hb, HM - Hh[-1]]), n)
    else: c = least_squares(lambda c: (f(c, Q) - Hh) * ws, [.8, 30, 6], bounds=([0, 0, 2], [9, 999, 14])).x
    lech = (f(c, Q) - Hh) / Hh * 100; assert max(abs(lech)) <= 1.5 and abs(f(c, 100) - hb) < 0.05 and abs(f(c, QM) - Hh[-1]) < 0.05, lech
    doc = pymupdf.open()
    # ---------------------------------------------------------------- trang 1
    p, t = dau(doc, m, 1)
    p.draw_rect(pymupdf.Rect(L, 100, RR, 150), color=None, fill=GREEN)
    o = [(f'{QM} m³/h', 'MAX. FLOW'), (f'{HM} m', 'MAX. HEAD'), (f'{kw:g} kW / {hp:g} HP', 'MOTOR POWER'), (f'{qd:g} m³/h – {hd:g} m', 'REQUIRED DUTY POINT')]
    xs = [L, L + 112, L + 212, L + 356, RR]
    for i, (a, b) in enumerate(o):
        cx = (xs[i] + xs[i + 1]) / 2; t.txt(cx, 124, a, 16, True, (1, 1, 1), 'c'); t.txt(cx, 140, b, 7.5, True, (1, 1, 1), 'c')
        if i: p.draw_line((xs[i], 110), (xs[i], 140), color=rgb('5E9A94'), width=0.6)
    aw = 98; ah = aw * 1812 / 282; t.anh(ANH, L + 6, 164, aw, ppi_min=200)
    x = 172; w = RR - x; y = 182
    for tt, a, b in [('APPLICATIONS', 'APPLICATIONS', 'OPERATING CONDITIONS'), ('OPERATING CONDITIONS', 'OPERATING CONDITIONS', 'MOTOR AND PUMP'), ('MOTOR AND PUMP', 'MOTOR AND PUMP', 'MODEL CODE')]:
        y = muc(t, x, y, tt)
        ds = KH(a, b)
        if tt == 'MOTOR AND PUMP': ds = [f'Motor: {kw:g} kW ({hp:g} HP), 3~ 380 V 50 Hz'] + ds
        for s in ds: t.txt(x, y, s, 9.2, False, TXT); y += 13.2
        y += 10
    y = muc(t, x, y, 'MODEL CODE'); t.txt(x, y + 1, f'8 SP 95 {tang}-{kw:g}', 11, True, TXT); y += 15
    for s in ('Well diameter / SP series / Capacity (m³/h) / Stage / Motor power (kW)', 'Well diameter: 200mm (8 in)'):
        assert [z for z in spans(g33) if z['text'].strip() == s], s
        t.txt(x, y, s, 9, False, TXT); y += 12.6
    y += 11; muc(t, x, y, 'COMPONENTS AND MATERIALS'); y += 7
    p.draw_rect(pymupdf.Rect(x, y, RR, y + 18), color=None, fill=GREEN); t.txt(x + 7, y + 12.4, 'COMPONENT', 8.5, True, (1, 1, 1)); t.txt(x + 150, y + 12.4, 'MATERIAL', 8.5, True, (1, 1, 1))
    y = hang(p, t, x, y + 18, w, 150, VL, h=16.9)
    assert y < 802, y
    # ---------------------------------------------------------------- trang 2
    p, t = dau(doc, m, 2)
    y = muc(t, L, 106, 'TECHNICAL DATA') - 7
    A = [('Model', m), ('Number of stages', str(tang)), ('Motor power P2', f'{kw:g} kW / {hp:g} HP'), ('Power supply', '3~ 380 V 50 Hz'), ('Speed', 'n ≈ 2850 /min'), ('Frequency converter', 'Suitable (VFD), rated 50 Hz'), ('Origin', 'Italy, imported as complete unit')]
    B = [('Max. flow', f'{QM} m³/h'), ('Max. head', f'{HM} m'), (f'Hydraulic efficiency', f'76 % at {qd:g} m³/h'), ('Outlet', '5 in'), ('Pump length', f'{dai(m)} mm'), ('Max. diameter', 'Ø175 mm'), ('Certificates', 'CO, CQ')]
    hang(p, t, L, y, 254, 104, A); yb = hang(p, t, L + 269, y, 254, 116, B)
    y = yb + 24; t.txt(L, y, 'PERFORMANCE CURVE', 10.5, True, GREEN)
    bx0, bx1, by0, by1 = L + 34, RR - 10, y + 32, y + 32 + 284
    buoc = 20 if HM < 150 else 40 if HM < 300 else 50; TOP = math.ceil(HM * 1.05 / buoc) * buoc
    X = lambda q: bx0 + (bx1 - bx0) * q / 120; Y = lambda h: by1 - (by1 - by0) * h / TOP
    for h in range(0, TOP + 1, buoc): p.draw_line((bx0, Y(h)), (bx1, Y(h)), color=GRID, width=0.5); t.txt(bx0 - 5, Y(h) + 2.9, str(h), 8, False, TXT, 'r')
    for q in range(0, 121, 10):
        p.draw_line((X(q), by0), (X(q), by1), color=GRID, width=0.5); t.txt(X(q), by1 + 12, str(q), 8, False, TXT, 'c')
        if q % 20 == 0: t.txt(X(q), by0 - 5, f'{q * 1000 / 60:.0f}', 8, False, MUTE, 'c')
    p.draw_line((bx0, by0), (bx0, by1), color=TXT, width=0.9); p.draw_line((bx0, by1), (bx1, by1), color=TXT, width=0.9)
    t.txt((bx0 + bx1) / 2, by1 + 25, 'Q (m³/h)', 8.5, True, GREEN, 'c'); t.txt((bx0 + bx1) / 2, by0 - 16, 'Q (l/min)', 8.5, True, MUTE, 'c')
    ty = (by0 + by1) / 2 + 14; p.insert_text((L + 8, ty), 'H (m)', fontname='LB', fontsize=8.5, color=GREEN, rotate=90)
    sh = p.new_shape(); sh.draw_polyline([pymupdf.Point(X(q), Y(f(c, q))) for q in np.linspace(0, QM, 221)]); sh.finish(color=XANH, width=2, closePath=False, lineCap=1, lineJoin=1); sh.commit()
    t.txt(X(24), Y(f(c, 24)) - 9, m, 9.5, True, XANH)
    pt = pymupdf.Point(X(qd), Y(hd))
    p.draw_line((X(qd), by1), pt, color=DO, width=0.8, dashes='[3 2] 0'); p.draw_line((bx0, Y(hd)), pt, color=DO, width=0.8, dashes='[3 2] 0')
    p.draw_circle(pt, 3.6, color=DO, fill=(1, 1, 1), width=1.4)
    s = f'Duty point: {qd:g} m³/h – {hd:g} m'; sw = t.F['LB'].text_length(s, 9); r = pymupdf.Rect(pt.x - sw - 22, pt.y + 16, pt.x - 10, pt.y + 32)
    p.draw_rect(r, color=DO, fill=(1, 1, 1), width=0.7); t.txt(r.x0 + 6, r.y1 - 4.8, s, 9, True, DO)
    y = by1 + 42; s = 'Curve at 50 Hz, n ≈ 2850 /min, clean water at 20 °C, kinematic viscosity 1 mm²/s. Curve tolerance according to ISO 9906. Typical values, not guaranteed.'
    if m in DAT: s = f'Made-to-order version designed for {qd:g} m³/h at {hd:g} m; curve and intermediate values calculated from the design points 0, {qd:g} and {QM} m³/h. ' + s
    for l in t.wrap(s, 9, RR - L): t.txt(L, y, l, 9, False, MUTE); y += 11.5
    y += 11; y0 = y; t.txt(L, y, 'PERFORMANCE DATA', 10.5, True, GREEN); t.txt(L + 269, y, 'DUTY POINT', 10.5, True, GREEN); y += 8
    p.draw_rect(pymupdf.Rect(L, y, L + 254, y + 17), color=None, fill=GREEN)
    cc = [L + 70, L + 150, L + 238]
    for a, s in zip(cc, ('Q (m³/h)', 'Q (l/min)', 'H (m)')): t.txt(a, y + 11.8, s, 8.5, True, (1, 1, 1), 'r')
    yy = y + 17
    for i, (q, h) in enumerate(qh):
        if i % 2 == 0: p.draw_rect(pymupdf.Rect(L, yy, L + 254, yy + 14.6), color=None, fill=BG)
        for a, s, b in zip(cc, (f'{q:g}', f'{q * 1000 / 60:.0f}', f'{h:g}'), (1, 0, 1)): t.txt(a, yy + 10.6, s, 9, bool(b), TXT if b else MUTE, 'r')
        yy += 14.6; p.draw_line((L, yy), (L + 254, yy), color=GRID, width=0.5)
    ye = hang(p, t, L + 269, y, 254, 146, [('Flow', f'{qd:g} m³/h'), ('Required head', f'{hd:g} m'), (f'Pump head at {qd:g} m³/h', f'{hb:g} m'), ('Hydraulic efficiency', '76 %'), ('Motor power P2', f'{kw:g} kW'), ('Power supply', '3~ 380 V 50 Hz')], h=17)
    assert max(yy, ye) < 803, (yy, ye)
    ten = f'{OUT}/AQUARIS - Bơm giếng {m}.pdf'
    luu(doc, ten, f'AQUARIS - SP SERIES {m}', 'AQUARIS', gop=False)
    print(ten, 'hệ số', np.round(c, 4), 'lệch % từng điểm', np.round(lech, 2), 'cuối trang', round(yy))
