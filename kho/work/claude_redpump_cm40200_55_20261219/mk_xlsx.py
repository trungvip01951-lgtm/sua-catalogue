# Catalogue riêng REDPUMP CM 40-200/5.5 (19/12/2026): 2 điểm làm việc theo lời anh (45 m³/h – 25 m dự án Olympic; 20 m³/h – 50 m).
# QUY_TAC 4.16: số anh cho thắng DU_LIEU trong catalogue riêng; KHÔNG sửa DU_LIEU. Dáng đường SUY RA theo bản chuẩn REDPUMP CM 40-200/5.5.
# Dùng: python mk_xlsx.py <gốc kho> → CM.xlsx cạnh tệp này
import sys, os, math, openpyxl, numpy as np
R = sys.argv[1]; D = os.path.dirname(os.path.abspath(__file__))
src = openpyxl.load_workbook(R + '/DU_LIEU/CM.xlsx', data_only=True)
m = {r[2]: r[3] for r in src['QH'].iter_rows(min_row=2, values_only=True) if r[0] == 'REDPUMP' and r[1] == 'CM 40-200/5.5'}
assert m == {0: 46, 18: 43.8, 24: 41.3, 27: 40.1, 36: 35, 42: 30}, m
qs = [q for q in m if q > 0]
n = float(np.polyfit(np.log(qs), np.log([m[0] - m[q] for q in qs]), 1)[0])   # dáng bản chuẩn: sụt(Q) ∝ Q^n
P = [(45, 25), (20, 50)]                                                       # lời anh 19/12/2026
k = (P[1][1] - P[0][1]) / (P[0][0] ** n - P[1][0] ** n); H0 = P[1][1] + k * P[1][0] ** n
f = lambda q: H0 - k * q ** n
assert all(abs(f(q) - h) < 1e-9 for q, h in P)
ct = f'H = {H0:.2f} − {k:.6f}·Q^{n:.4f} (n theo dáng đường bản chuẩn REDPUMP CM 40-200/5.5, qua 2 điểm làm việc anh cho)'
G = [6, 12, 18, 20, 24, 30, 36, 42, 45, 48]
wb = openpyxl.Workbook(); ws = wb.active; ws.title = 'THONG_TIN'
for row in [('khoa', 'gia_tri', 'nguon'), ('nhom', 'CM', 'lời anh 19/12/2026'), ('so_cuc', 2, 'SUY RA theo bản chuẩn REDPUMP CM'), ('toc_do_vg_ph', 2900, 'SUY RA theo bản chuẩn REDPUMP CM')]: ws.append(row)
mm = wb.create_sheet('MODEL'); mm.append(('hang', 'model_1pha', 'model_3pha', 'p2_kw', 'p2_hp', 'dong_A_1pha', 'dong_A_3pha', 'dien_ap_1pha', 'dien_ap_3pha', 'hong_hut', 'hong_xa', 'thong_so_khac', 'nguon', 'nghi_ngo'))
mm.append(('REDPUMP', None, 'CM 40-200/5.5', 5.5, 7.5, None, None, None, '380–415 V', 65, 40,
           f'H max {round(H0, 1)} m (SUY RA); điểm làm việc 45 m³/h – 25 m; điểm làm việc 2 20 m³/h – 50 m; {ct}', 'lời anh 19/12/2026 (ảnh dự án Olympic + tin nhắn)', 'H max SUY RA; bản chuẩn H max 46 m'))
qh = wb.create_sheet('QH'); qh.append(('hang', 'model', 'q_m3h', 'h_m', 'nguon'))
for q in G:
    h, ng = round(f(q), 1), 'SUY RA: ' + ct + f' = {f(q):.3f}'
    for qd, hd in P:
        if q == qd: h, ng = hd, 'NGUỒN lời anh (điểm làm việc)'
    qh.append(('REDPUMP', 'CM 40-200/5.5', q, h, ng))
wb.save(f'{D}/CM.xlsx'); print(f'n={n:.4f} H0={H0:.3f} k={k:.6f}', [(r[2], r[3]) for r in qh.iter_rows(min_row=2, values_only=True)])
