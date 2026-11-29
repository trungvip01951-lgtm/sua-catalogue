"""Đổi WC → WCD trong catalogue REDPUMP - Bơm cắt rác WC (QĐ 193). Dùng: python doi_wcd.py <pdf gốc> <pdf ra>"""
import sys, re, pymupdf
sys.path.insert(0, '/home/user/sua-catalogue/kho/work/claude_cdlf_them_dai_20261116'); import lib
FR, FB = lib.KHO + '/vendor/fonts/LiberationSans-Regular.ttf', lib.KHO + '/vendor/fonts/LiberationSans-Bold.ttf'
class Chu2(lib.Chu):      # trang 200WC đã vá 16/11 có sẵn phông tên NR/NB (đã cắt bớt ký tự) → dùng tên phông riêng
    def dam_bao(s):
        co = {f[4] for f in s.p.get_fonts()}
        if 'WR' not in co: s.p.insert_font(fontname='WR', fontfile=s.reg)
        if 'WB' not in co: s.p.insert_font(fontname='WB', fontfile=s.bold)
    def __call__(s, x, ytop, t, size, bold=False, color=(0, 0, 0), align='l', gian=0):
        w = s.w(t, size, bold) + gian * (len(t) - 1); s.dam_bao(); x = x - w if align == 'r' else x - w / 2 if align == 'c' else x
        for ch in (t if gian else [t]):
            s.p.insert_text((x, ytop + size * s.asc), ch, fontname='WB' if bold else 'WR', fontsize=size, color=color); x += s.w(ch, size, bold) + gian
def moi(t):
    if t == 'W C S E R I E S': return 'W C D S E R I E S'
    if t.startswith('WC: three-phase'): return 'WCD: three-phase 3~ and single-phase 1~'
    return re.sub(r'WC(?!D)', 'WCD', t)
doc = pymupdf.open(sys.argv[1]); n = 0
for pg in doc:
    S = [s for b in pg.get_text('dict')['blocks'] for l in b.get('lines', []) for s in l['spans'] if re.search(r'WC(?!D)|W C S', s['text'])]
    lib.xoa(pg, chu=[pymupdf.Rect(s['bbox']) + (-0.5, 0.5, 0.5, -0.5) for s in S]); c = Chu2(pg, FR, FB)
    for s in S:
        t = s['text'].strip(); m = moi(t); assert m != t, t; x0, y0, x1, y1 = s['bbox']; sz = s['size']; dam = 'Bold' in s['font']
        col = s['color']; col = ((col >> 16) / 255, (col >> 8 & 255) / 255, (col & 255) / 255)
        nhan = bool(re.fullmatch(r'\d+WC\d+-\d+-[\d.]+', t)) and abs(sz - 7.8) < 0.01      # nhãn trên biểu đồ: canh phải
        giua = t == 'WC'                                                                   # ô cách đọc mã: canh giữa
        gian = (x1 - x0 - c.w(t, sz, dam)) / (len(t) - 1) if t.startswith('REDPUMP') else 0
        if t == 'W C S E R I E S': m = 'WCD SERIES'; gian = (x1 - x0 - c.w('WC SERIES', sz, dam)) / 8      # chữ gốc là "WC SERIES" giãn ký tự
        gian = gian if abs(gian) > 0.02 else 0
        c(x1 if nhan else (x0 + x1) / 2 if giua else x0, y0 + (y1 - y0 - sz * 1.117) / 2, m, sz, dam, col, 'r' if nhan else 'c' if giua else 'l', gian=gian); n += 1
doc.set_metadata({**doc.metadata, 'title': (doc.metadata.get('title') or '').replace('WC', 'WCD')})
doc.subset_fonts(); doc.save(sys.argv[2], garbage=3, deflate=True); print('đã đổi', n, 'cụm chữ;', len(doc), 'trang')
