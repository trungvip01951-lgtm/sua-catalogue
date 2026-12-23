# -*- coding: utf-8 -*-
"""AQUARIS JBB12/10 — catalogue riêng 1 trang A4 dọc, 23/12/2026. Chép từ work/claude_tm_aquaris_20261130/build_tm.py (QĐ 194, dựng từ trang JBB tr.4 bản chính JLM-JBB).
NGUỒN lời anh 23/12/2026: "Bơm định lượng jbb / Model jbb12/10 / Lưu lượng 12l/h / Áp 10bar / Công suất 250w / Làm a catalogue con này aquarriss".
Điện áp / số pha: anh KHÔNG ghi → để TRỐNG ô (QUY_TAC 4.19, QĐ 212), không lấy theo mã JBB lân cận. Tần số 50 Hz theo QUY_TAC 1 + 5 (chỉ 50 Hz, bắt buộc ghi trang đầu). Không ghi SPM, màng, vật liệu, cỡ nối.
QUY ĐỔI (không phải ước tính): GPH = L/h ÷ 3.785; psi = bar × 14.5 (cùng hệ số trang JBB: 10 bar = 145 psi).
Không ghi SPM, đường kính màng, vật liệu, cỡ nối (chưa có nguồn). Định nghĩa + 2 đặc điểm chung + ảnh đầu bơm chép từ trang 2 bản chính (bỏ các đặc điểm riêng JBB: vỏ nhôm, màng 5 lớp, áp < 1.2 MPa). Ảnh: KHO_ANH/Bom_dinh_luong_JLM-JBB/99a72bebe53c.jpeg (ảnh JBB50–JBB321).
Dùng: python build_tm.py <gốc kho> <tệp ra>"""
import sys, pymupdf
R, OUT = sys.argv[1:3]
MA, Q, P, W_, DIEN = 'JBB12/10', 12, 10, 250, ''      # DIEN trống: anh chưa cho điện áp (QĐ 212)
GPH, PSI = round(Q / 3.785, 2), round(P * 14.5, 1)
def rgb(h): return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
GREEN, MUTE, TXT, BG, LINE = rgb('0d6159'), rgb('5c6e73'), rgb('1f3036'), rgb('f0f7f5'), rgb('d4e0de')
F = {k: R + '/vendor/fonts/' + v for k, v in dict(LB='Lato-Bold.ttf', LR='Lato-Regular.ttf', SB='LiberationSans-Bold.ttf', SR='LiberationSans-Regular.ttf').items()}
FO = {k: pymupdf.Font(fontfile=v) for k, v in F.items()}
goc = pymupdf.open(R + '/CATALOG SUA/CATALOGUE DA DUYET/AQUARIS/AQUARIS - Bơm định lượng JLM-JBB.pdf')
doc = pymupdf.open(); doc.insert_pdf(goc, from_page=3, to_page=3); p = doc[0]
# giữ dải cờ, logo, đường kẻ đầu trang, đường kẻ chân trang; xoá phần còn lại
p.add_redact_annot(pymupdf.Rect(30, 20, 566, 88)); p.add_redact_annot(pymupdf.Rect(30, 100, 566, 800)); p.add_redact_annot(pymupdf.Rect(30, 806, 566, 830))
p.apply_redactions(images=pymupdf.PDF_REDACT_IMAGE_REMOVE, graphics=pymupdf.PDF_REDACT_LINE_ART_REMOVE_IF_TOUCHED)
for k, v in F.items(): p.insert_font(fontname=k, fontfile=v)
def t(x, ytop, s, size, f='SR', col=TXT, al='l', gian=0):
    w = FO[f].text_length(s, size) + gian * (len(s) - 1); x = x - w if al == 'r' else x - w / 2 if al == 'c' else x
    asc = 0.987 if f[0] == 'L' else 0.905
    if gian:
        for ch in s: p.insert_text((x, ytop + size * asc), ch, fontname=f, fontsize=size, color=col); x += FO[f].text_length(ch, size) + gian
    else: p.insert_text((x, ytop + size * asc), s, fontname=f, fontsize=size, color=col)
    return w
def muc(y, s): t(40, y, s, 10.4, 'LB', GREEN); p.draw_line((40, y + 16.8), (555.3, y + 16.8), color=GREEN, width=0.8)
# ---- logo: ảnh PNG RGB của kho ở đúng 300 ppi (logo trang JBB gốc là CMYK, 260 ppi — không đạt chuẩn trang 1)
LG = R + '/KHO_ANH/Bom_dinh_luong_JLM-JBB/cc29c86c8917.png'; lp = pymupdf.Pixmap(LG); lw, lh = lp.width / 300 * 72, lp.height / 300 * 72
p.insert_image(pymupdf.Rect(555.3 - lw, 48.5 - lh / 2, 555.3, 48.5 + lh / 2), filename=LG)
# ---- tiêu đề
w = t(40, 26.5, MA, 40, 'LB', GREEN); t(40 + w + 14, 39.9, 'MECHANICAL DIAPHRAGM', 10.2, 'LR', MUTE, gian=1.2); t(40 + w + 14, 54.9, 'METERING PUMP', 10.2, 'LR', MUTE, gian=1.2)
# ---- ảnh (≥ 300 ppi) + thông số chính
ANH = R + '/KHO_ANH/Bom_dinh_luong_JLM-JBB/99a72bebe53c.jpeg'; px = pymupdf.Pixmap(ANH); AW = 206; AH = AW * px.height / px.width; PPI = px.width / AW * 72; assert PPI >= 300
p.insert_image(pymupdf.Rect(40, 112, 40 + AW, 112 + AH), filename=ANH)
X = 272; t(X, 117.7, 'MAIN PARAMETERS', 10.4, 'LB', GREEN); p.draw_line((X, 134.5), (555.3, 134.5), color=GREEN, width=0.8)
y = 145.5
for a, b in [('Flow: ', f'{Q} L/h @ 50 Hz'), ('Max. pressure: ', f'{P} bar'), ('Power: ', f'{W_} W')] + ([('Power supply: ', DIEN)] if DIEN else []):
    p.draw_rect(pymupdf.Rect(X, y + 3.6, X + 3.2, y + 6.8), color=None, fill=GREEN); w = t(X + 11, y, a, 9.4, 'SB'); t(X + 11 + w, y, b, 9.4); y += 20.9
BOX = [(f'{Q} L/h', 'FLOW · 50 Hz'), (f'{P} bar', 'MAX. PRESSURE'), (f'{W_} W', 'POWER')] + ([(DIEN, 'POWER SUPPLY')] if DIEN else [])
NB = 2 if len(BOX) == 4 else 3; bw = (555.3 - X - 10 * (NB - 1)) / NB
for i, (a, b) in enumerate(BOX):
    x0 = X + (i % NB) * (bw + 10); y0 = 236 + (i // NB) * 60
    p.draw_rect(pymupdf.Rect(x0, y0, x0 + bw, y0 + 50), color=None, fill=BG); p.draw_rect(pymupdf.Rect(x0, y0, x0 + bw, y0 + 1.8), color=None, fill=GREEN)
    t(x0 + bw / 2, y0 + 10.7, a, 14.5, 'LB', GREEN, 'c'); t(x0 + bw / 2, y0 + 33.1, b, 7, 'LR', MUTE, 'c', gian=1.0)
assert 112 + AH < 330
# ---- bảng thông số
muc(357, f'PARAMETER TABLE  ·  {MA}')
cot = [('Model', None, 130), ('Flow', '(L/h)', 60), ('Flow', '(GPH)', 60), ('Pressure', '(bar)', 65), ('Pressure', '(psi)', 65), ('Power', '(W)', 55), ('Power supply', '50 Hz', 80.3)]
assert abs(sum(c[2] for c in cot) - 515.3) < 0.5
y0 = 387; p.draw_rect(pymupdf.Rect(40, y0, 555.3, y0 + 30), color=None, fill=BG); p.draw_line((40, y0), (555.3, y0), color=GREEN, width=1.1); p.draw_line((40, y0 + 30), (555.3, y0 + 30), color=GREEN, width=0.8)
x = 40; hang = [MA, f'{Q}', f'{GPH:g}', f'{P}', f'{PSI:g}', f'{W_}', DIEN]
for j, (a, b, cw) in enumerate(cot):
    cx = x + 8 if j == 0 else x + cw / 2; al = 'l' if j == 0 else 'c'
    if b: t(cx, y0 + 5.3, a, 8.6, 'LB', GREEN, al); t(cx, y0 + 17.1, b, 7.4, 'LR', MUTE, al)
    else: t(cx, y0 + 9.7, a, 8.6, 'LB', GREEN, al)
    t(cx, y0 + 35.8, hang[j], 8.6, 'SB' if j == 0 else 'SR', TXT, al); x += cw
p.draw_line((40, y0 + 51), (555.3, y0 + 51), color=GREEN, width=0.8)
t(40, y0 + 64, 'GPH and psi converted from L/h and bar. Connection on request.', 9, 'SR', MUTE)
# ---- định nghĩa (chữ chung của dòng màng cơ khí, chép từ trang 2 bản chính JLM-JBB) + 2 đặc điểm chung
L2 = [l.strip() for l in goc[1].get_text().splitlines() if l.strip()]
DEF = ' '.join(L2[L2.index('DEFINITION') + 1:L2.index('FEATURES')]); FEAT = L2[L2.index('FEATURES') + 1:]
assert DEF.startswith('A diaphragm metering pump') and FEAT[0] == 'No moving seal, no leakage.'
FEAT2 = ['No moving seal, no leakage.', ' '.join(FEAT[1:3])]; assert FEAT2[1] == 'Can transport high-viscosity media, abrasive pastes and hazardous chemicals.', FEAT2
muc(483, 'DEFINITION'); y = 512
def boc(s, size, w, f='SR'):
    out, cur = [], ''
    for tu in s.split():
        c = (cur + ' ' + tu).strip()
        if FO[f].text_length(c, size) <= w: cur = c
        else: out.append(cur); cur = tu
    return out + [cur]
for l in boc(DEF, 9.4, 515): t(40, y, l, 9.4); y += 14
y += 6
for s_ in FEAT2:
    p.draw_rect(pymupdf.Rect(40, y + 3.6, 43.2, y + 6.8), color=None, fill=GREEN); t(51, y, s_, 9.4); y += 16
assert y < 597, y
# ---- cấu hình đầu bơm (ảnh trang 2 bản chính, ≥ 300 ppi)
muc(607, 'PUMP HEAD CONFIGURATION  ·  ON REQUEST'); cw = 515.3 / 3
for i, (f_, nh) in enumerate([('5a6d074543c6.jpeg', 'PVC'), ('3101027e33ac.jpeg', 'SS304 / 316'), ('44da487fa220.jpeg', 'PVDF / PTFE')]):
    fn = R + '/KHO_ANH/Bom_dinh_luong_JLM-JBB/' + f_; px_ = pymupdf.Pixmap(fn); ih = px_.height / 300 * 72; iw = px_.width / 300 * 72
    x0 = 40 + i * cw; p.insert_image(pymupdf.Rect(x0 + cw / 2 - iw / 2, 639, x0 + cw / 2 + iw / 2, 639 + ih), filename=fn)
    p.draw_rect(pymupdf.Rect(x0 + 4, 721, x0 + cw - 4, 743), color=None, fill=BG); p.draw_line((x0 + 4, 721), (x0 + cw - 4, 721), color=GREEN, width=0.8)
    t(x0 + cw / 2, 727, nh, 9.6, 'LB', GREEN, 'c', gian=1.0)
# ---- chân trang
t(40, 813.1, f'AQUARIS  /  METERING PUMP  ·  {MA}', 7.0, 'LR', MUTE, gian=1.3); t(555.3, 812.1, '1', 8.0, 'LB', GREEN, 'r')
doc.set_metadata({'title': f'AQUARIS - Metering pump {MA}', 'author': 'AQUARIS'}); doc.subset_fonts(); doc.save(OUT, garbage=4, deflate=True)
print('saved', OUT, 'ảnh %.0f ppi' % PPI, 'GPH', GPH, 'psi', PSI)
