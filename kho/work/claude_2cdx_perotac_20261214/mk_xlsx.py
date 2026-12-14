# 2CDX.xlsx — PEROTAC 2CDX200/50 catalogue riêng theo lời anh 14/12/2026 (QĐ 199). KHÔNG sửa DU_LIEU.
# NGUỒN anh: 5.5 kW 3~ 380 V 50 Hz, Q max 16 m³/h, H max 71.5 m. NGUỒN DU_LIEU/2CDX.xlsx (PEROTAC 2CDX200/50, bản chuẩn 3.7 kW): Q 3.6–12.6 / H 71.5–57.5.
# SUY RA: Q 14.4 và 16 kéo dài đường bản chuẩn bằng đa thức bậc 2 khớp 6 điểm nguồn (lệch ≤ 0.09 m).
import sys, openpyxl, numpy as np
R, OUT = sys.argv[1], sys.argv[2]
src = openpyxl.load_workbook(R + '/DU_LIEU/2CDX.xlsx', data_only=True)
P = [(r[2], r[3]) for r in src['QH'].iter_rows(min_row=2, values_only=True) if r[0] == 'PEROTAC' and r[1] == '2CDX200/50']
assert P == [(3.6, 71.5), (4.8, 70.1), (7.2, 67), (9, 64.3), (10.8, 61.2), (12.6, 57.5)], P
md = [r for r in src['MODEL'].iter_rows(min_row=2, values_only=True) if r[0] == 'PEROTAC' and r[2] == '2CDX200/50'][0]
f = np.poly1d(np.polyfit([q for q, _ in P], [h for _, h in P], 2))
wb = openpyxl.Workbook(); ws = wb.active; ws.title = 'THONG_TIN'
for row in [('khoa', 'gia_tri', 'nguon'), ('nhom', '2CDX', 'DU_LIEU/2CDX.xlsx'), ('so_cuc', 'KHÔNG GHI', '2 cực ghi ở chữ trang (DU_LIEU so_cuc 2); tốc độ PDF không ghi'), ('toc_do_vg_ph', 'KHÔNG GHI', 'PDF không ghi')]: ws.append(row)
m = wb.create_sheet('MODEL'); m.append(('hang', 'model_1pha', 'model_3pha', 'p2_kw', 'p2_hp', 'dong_A_1pha', 'dong_A_3pha', 'dien_ap_1pha', 'dien_ap_3pha', 'hong_hut', 'hong_xa', 'thong_so_khac', 'nguon', 'nghi_ngo'))
m.append(('PEROTAC', None, '2CDX200/50', 5.5, 7.5, None, None, None, '380–415 V', md[9], md[10], 'Q max 16 m³/h; H max 71.5 m (lời anh); dòng điện bản chuẩn 8.7 A là của 3.7 kW → bỏ', 'lời anh 14/12/2026 (QĐ 199)', None))
qh = wb.create_sheet('QH'); qh.append(('hang', 'model', 'q_m3h', 'h_m', 'nguon'))
for q, h in P: qh.append(('PEROTAC', '2CDX200/50', q, h, 'NGUỒN DU_LIEU/2CDX.xlsx (PEROTAC 2CDX200/50)' + (' = H max lời anh' if q == 3.6 else '')))
for q in (14.4, 16): qh.append(('PEROTAC', '2CDX200/50', q, round(f(q), 1), f'SUY RA: kéo dài bậc 2 = {f(q):.3f}' + (' (Q max lời anh)' if q == 16 else '')))
wb.save(OUT); print(md[9], md[10], [(r[2], r[3]) for r in qh.iter_rows(min_row=2, values_only=True)])
