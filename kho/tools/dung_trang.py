# -*- coding: utf-8 -*-
"""Bộ mã dựng trang dùng chung cho catalogue riêng (QĐ 201, 16/12/2026) — thay cho chép lại khối mã ở mỗi build.py.

Gom đúng các khối đã chạy đạt trong work/claude_2cdx_perotac_20261214, claude_cm_redpump_20261123,
claude_wc200_aquaris_20261204 (đã dựng lại bằng bộ này: điểm ảnh và chữ GIỐNG bản cũ — tools/test_dung_trang.py).

Dùng trong build.py của việc:
    import sys; sys.path.insert(0, R + '/tools'); from dung_trang import *
    doc, tr = trang_moi(R, 842, 595)                  # trang mới, phông Liberation Sans 'LR' / 'LB'
    tr.txt(x, y, 'chữ', 9, bold=True, color=..., align='l'|'r'|'c')
    tr.wrap(chuoi, co, rong) → các dòng;  tr.bullets(x, y, ds, rong, cham=MAU)
    tr.head(x, y, 'TIÊU ĐỀ', rong, **KIEU_HEAD['PEROTAC'|'REDPUMP'])  → y dòng tiếp
    tr.anh(tep, x, y, rong, ppi_min=300) → (cao, ppi);  tr.chen_pdf(tep_pdf, Rect)  (biểu đồ/bảng của ve_duong_cong.py)
    tr.diem_lam_viec(tep_bieu_do, Rect, Q, H, mau_net, mau_vien, mau_nen)  — đánh dấu điểm làm việc trên biểu đồ đã chèn
    khoi_chu(tep_pdf, trang, 'TIÊU ĐỀ A', 'TIÊU ĐỀ B') → các dòng chữ giữa 2 tiêu đề (lấy chữ từ bản đã duyệt, không gõ tay)
    luu(doc, out, tieu_de, hang, phong=('LR', 'LB'))  — gộp phông trùng, nhúng tập con, garbage=4 + deflate
Vá trang có sẵn (kiểu AQUARIS WC): spans(page), tim(page, chu, y=None), xoa_chu(page, ds_rect), Trang(page, phong={...}).txt_tren(...)
Màu từng hãng: rules/HO_SO_HANG.json là nơi gốc; KIEU_HEAD chỉ là kiểu tiêu đề mục đã dùng ở bản đạt.
"""
import re
import pymupdf


def rgb(h):
    h = h.lstrip('#')
    return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))


def phong_mac_dinh(R):
    return {'LR': R + '/vendor/fonts/LiberationSans-Regular.ttf', 'LB': R + '/vendor/fonts/LiberationSans-Bold.ttf'}


# kiểu tiêu đề mục đã dùng ở bản đạt (cỡ, nét gạch, khoảng xuống dòng)
KIEU_HEAD = {
    'PEROTAC': dict(size=9.5, color=rgb('1A669E'), line=rgb('1A669E'), width=0.6, gach=4, buoc=17),   # 2CDX 14/12
    'REDPUMP': dict(size=10, color=rgb('2B2E33'), line=rgb('A31A1F'), width=1.2, gach=5, buoc=19),    # CM 40-250/11 23/11
}


class Trang:
    def __init__(self, page, phong):
        """phong: {tên: tệp ttf}; 'LR' thường, 'LB' đậm (txt dùng bold=True/False)."""
        self.p = page
        self.phong = phong
        for k, v in phong.items():
            page.insert_font(fontname=k, fontfile=v)
        self.F = {k: pymupdf.Font(fontfile=v) for k, v in phong.items()}

    def _ten(self, bold, font):
        return font or ('LB' if bold else 'LR')

    def txt(self, x, y, s, size, bold=False, color=(0, 0, 0), align='l', font=None):
        f = self._ten(bold, font)
        w = self.F[f].text_length(s, size)
        x = x - w if align == 'r' else x - w / 2 if align == 'c' else x
        self.p.insert_text((x, y), s, fontname=f, fontsize=size, color=color)
        return w

    def txt_tren(self, x, ytop, s, size, font='LR', color=(0, 0, 0), align='l', asc=0.905):
        """Đặt chữ theo MÉP TRÊN (dùng khi vá chữ vào đúng chỗ span cũ); asc Liberation 0.905, Lato 0.987."""
        return self.txt(x, ytop + size * asc, s, size, color=color, align=align, font=font)

    def wrap(self, s, size, width, bold=False, font=None):
        F = self.F[self._ten(bold, font)]
        out, cur = [], ''
        for w in s.split():
            c = (cur + ' ' + w).strip()
            if F.text_length(c, size) <= width:
                cur = c
            else:
                out.append(cur); cur = w
        return out + [cur]

    def head(self, x, y, s, w, size=9.5, color=(0, 0, 0), line=None, width=0.6, gach=4, buoc=17):
        self.txt(x, y, s, size, True, color)
        self.p.draw_line((x, y + gach), (x + w, y + gach), color=line or color, width=width)
        return y + buoc

    def bullets(self, x, y, items, w, size=9, cham=(0, 0, 0), color=(0, 0, 0), buoc=11.5, cach=1.5, kieu='vuong'):
        for s in items:
            if kieu == 'vuong':
                self.p.draw_rect(pymupdf.Rect(x, y - 5.5, x + 3, y - 2.5), color=None, fill=cham)
            else:
                self.p.draw_circle((x + 2.5, y - 3), 1.3, color=None, fill=cham)
            for l in self.wrap(s, size, w - 10):
                self.txt(x + 9, y, l, size, color=color); y += buoc
            y += cach
        return y

    def anh(self, tep, x, y, rong, ppi_min=None):
        pi = pymupdf.Pixmap(tep)
        cao = rong * pi.height / pi.width
        ppi = pi.width / rong * 72
        if ppi_min:
            assert ppi >= ppi_min, f'ảnh {tep} chỉ {ppi:.0f} ppi < {ppi_min}'
        self.p.insert_image(pymupdf.Rect(x, y, x + rong, y + cao), filename=tep)
        return cao, ppi

    def chen_pdf(self, tep, rect, trang=0):
        d = pymupdf.open(tep)
        self.p.show_pdf_page(rect, d, trang)
        return d

    def diem_lam_viec(self, tep_bieu_do, CR, Q, H, net, vien, nen=(1, 1, 1), nhan=None, co=8, mau_nen_bd=0xF4):
        """Đánh dấu điểm làm việc (Q, H) trên biểu đồ ve_duong_cong.py đã chèn ở Rect CR (cách làm CM 40-250/11)."""
        bp = pymupdf.open(tep_bieu_do)[0]
        sc = CR.width / bp.rect.width
        nen_bd = max([d['rect'] for d in bp.get_drawings() if d.get('fill') and all(abs(c - mau_nen_bd / 255) < 0.01 for c in d['fill'][:3])],
                     key=lambda r: r.width * r.height)
        sp = [(s['text'].strip(), pymupdf.Rect(s['bbox'])) for b in bp.get_text('dict')['blocks'] for l in b.get('lines', []) for s in l['spans']]
        so = lambda t: re.fullmatch(r'\d+(\.\d+)?', t)
        q1 = max(float(t) for t, r in sp if so(t) and nen_bd.y1 < r.y0 < nen_bd.y1 + 14)
        h1 = max(float(t) for t, r in sp if so(t) and r.x0 > nen_bd.x1)
        X = lambda q: CR.x0 + (nen_bd.x0 + nen_bd.width * q / q1) * sc
        Y = lambda h: CR.y0 + (nen_bd.y1 - nen_bd.height * h / h1) * sc
        pt = pymupdf.Point(X(Q), Y(H))
        self.p.draw_line((X(Q), Y(0)), pt, color=net, width=0.6, dashes='[2 2] 0')
        self.p.draw_line((X(0), Y(H)), pt, color=net, width=0.6, dashes='[2 2] 0')
        self.p.draw_circle(pt, 3.4, color=vien, fill=nen, width=1.1)
        lab = nhan if nhan is not None else f'Duty point {Q:g} m³/h – {H:g} m'
        if lab:
            w = self.F['LB'].text_length(lab, co)
            bx = pymupdf.Rect(pt.x - w - 12, pt.y + 7, pt.x - 4, pt.y + 19)
            self.p.draw_rect(bx, color=vien, fill=nen, width=0.5)
            self.txt(bx.x0 + 4, bx.y1 - 3, lab, co, True, vien)
        return pt


def trang_moi(R, rong, cao, phong=None):
    doc = pymupdf.open()
    p = doc.new_page(width=rong, height=cao)
    return doc, Trang(p, phong or phong_mac_dinh(R))


def khoi_chu(tep_pdf, trang, a, b):
    """Các dòng chữ giữa tiêu đề a và b ở trang (0 = trang 1) của PDF đã duyệt; dòng bắt đầu bằng số/chữ thường nối vào dòng trước."""
    L = [s.strip() for s in pymupdf.open(tep_pdf)[trang].get_text().splitlines() if s.strip()]
    i = L.index(a); out = []
    for s in L[i + 1:L.index(b, i + 1)]:
        if out and (s[0].isdigit() or s[0].islower()):
            out[-1] += ' ' + s
        else:
            out.append(s)
    return out


def dong_chu(tep_pdf, trang=0):
    return [s.strip() for s in pymupdf.open(tep_pdf)[trang].get_text().splitlines() if s.strip()]


def spans(page):
    return [s for b in page.get_text('dict')['blocks'] for l in b.get('lines', []) for s in l['spans'] if s['text'].strip()]


def tim(page, chu, y=None, sai=1.5):
    return [s for s in spans(page) if s['text'].strip() == chu and (y is None or abs(s['bbox'][1] - y) < sai)]


def xoa_chu(page, ds, chi_chu=True):
    """Xoá vùng: ds là các (chữ, y) tìm đúng 1 span (nới 0.5 pt) hoặc Rect; chi_chu=True giữ hình vẽ."""
    for x in ds:
        if isinstance(x, tuple) and isinstance(x[0], str):
            f = tim(page, x[0], x[1]); assert len(f) == 1, (x[0], len(f))
            page.add_redact_annot(pymupdf.Rect(f[0]['bbox']) + (-0.5, 0.5, 0.5, -0.5))
        else:
            page.add_redact_annot(pymupdf.Rect(x))
    page.apply_redactions(images=0, graphics=0 if chi_chu else 1)


def gop_phong(doc, page, ten=('LR', 'LB')):
    """Các trang chèn từ PDF khác (biểu đồ, bảng) mang bản phông riêng — trỏ về cùng một bản để nhúng một lần."""
    canon = {}
    for f in page.get_fonts(full=True):
        if f[4] in ten:
            canon[f[3].split('+')[-1]] = f[0]
    for x in range(1, doc.xref_length()):
        for key in ('Resources/Font', 'Font'):
            try:
                t, v = doc.xref_get_key(x, key)
            except Exception:
                continue
            if t != 'dict':
                continue

            def rep(mm):
                fx = int(mm.group(2)); base = doc.xref_get_key(fx, 'BaseFont')[1].lstrip('/').split('+')[-1]
                return f'/{mm.group(1)} {canon.get(base, fx)} 0 R'
            nv = re.sub(r'/([\w.-]+)\s+(\d+)\s+0\s+R', rep, v)
            if nv != v:
                doc.xref_set_key(x, key, nv)


def luu(doc, out, tieu_de, hang, gop=True, page=None):
    if gop:
        gop_phong(doc, page or doc[0])
    doc.set_metadata({'title': tieu_de, 'author': hang})
    doc.subset_fonts()
    doc.save(out, garbage=4, deflate=True)
