# CM.xlsx — REDPUMP CM 40-250/11, catalogue riêng theo lời anh 23/11/2026 (QĐ 191). KHÔNG sửa DU_LIEU/CM.xlsx (ở đó mã này H 72–47 m).
# NGUỒN lời anh: Hmax 68 m; 18 m³/h – 64 m; điểm làm việc 30 m³/h – 60 m; Qmax 42 m³/h – 50 m.
# SUY RA: mức giữa (6, 12, 24, 36 m³/h) theo H = 68 − a·Q − b·Q^r qua đúng 4 điểm nguồn (lõm xuống đều, Q tăng H giảm); 11 kW/15 HP, DN65×40, 2900 /min theo DU_LIEU/CM.xlsx.
import sys, openpyxl
from scipy.optimize import brentq
OUT = sys.argv[1]; H0 = 68.0; P = [(18.0, 64.0), (30.0, 60.0), (42.0, 50.0)]
def ab(r):
    (q1, h1), (q2, h2) = P[0], P[1]; d = q1 * q2 ** r - q2 * q1 ** r
    return ((H0 - h1) * q2 ** r - (H0 - h2) * q1 ** r) / d, (q1 * (H0 - h2) - q2 * (H0 - h1)) / d
def lech(r): a, b = ab(r); return a * P[2][0] + b * P[2][0] ** r - (H0 - P[2][1])
r = brentq(lech, 2, 12); a, b = ab(r); f = lambda q: H0 - a * q - b * q ** r
assert a > 0 and b > 0 and all(abs(f(q) - h) < 1e-9 for q, h in P)
wb = openpyxl.Workbook(); ws = wb.active; ws.title = 'THONG_TIN'
for row in [('khoa', 'gia_tri', 'nguon'), ('nhom', 'CM (bơm ly tâm trục ngang liền trục)', 'lời anh 23/11/2026'), ('so_cuc', 2, 'DU_LIEU/CM.xlsx: n ≈ 2900 /min'), ('toc_do_vg_ph', 2900, 'DU_LIEU/CM.xlsx')]: ws.append(row)
m = wb.create_sheet('MODEL'); m.append(('hang', 'model_1pha', 'model_3pha', 'p2_kw', 'p2_hp', 'dong_A_1pha', 'dong_A_3pha', 'dien_ap_1pha', 'dien_ap_3pha', 'hong_hut', 'hong_xa', 'thong_so_khac', 'nguon', 'nghi_ngo'))
m.append(('REDPUMP', None, 'CM 40-250/11', 11, 15, None, None, None, '380–415 V', 'DN65', 'DN40', f'Q 0–42 m³/h; H 68–50 m; điểm làm việc 30 m³/h – 60 m; a {a:.5f}; b {b:.4e}; r {r:.4f}', 'lời anh 23/11/2026 (QĐ 191)', None))
qh = wb.create_sheet('QH'); qh.append(('hang', 'model', 'q_m3h', 'h_m', 'nguon')); ng = {0: 'NGUỒN lời anh (áp max)', 18: 'NGUỒN lời anh', 30: 'NGUỒN lời anh (điểm làm việc)', 42: 'NGUỒN lời anh (lưu lượng max)'}
for q in range(0, 43, 6): qh.append(('REDPUMP', 'CM 40-250/11', q, round(f(q), 1), ng.get(q, f'SUY RA: H = 68 − {a:.5f}·Q − {b:.4e}·Q^{r:.4f} = {f(q):.3f}')))
wb.save(OUT); print(round(a, 5), f'{b:.4e}', round(r, 4), [(x[2], x[3]) for x in qh.iter_rows(min_row=2, values_only=True)])
