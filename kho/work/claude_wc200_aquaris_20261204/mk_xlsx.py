# WC200A.xlsx — AQUARIS 200WC600-15-45, 200WC600-20-55: catalogue riêng theo lời anh 04/12/2026 (QĐ 195). KHÔNG sửa DU_LIEU/WC.xlsx.
# NGUỒN lời anh: Qmax 1100 m³/h cả 2 mã ("11003.h" hiểu là 1100 m³/h); Hmax 25 m / 30 m; điểm làm việc theo mã (QĐ 177): 600 m³/h – 15 m / 600 m³/h – 20 m.
# SUY RA: H tại Qmax = 5 m (như mọi mã 200WC 37–132 kW, QĐ 179); HP 60 / 75 (quy đổi kW như DU_LIEU, 1 HP = 0.746 kW); 4 cực n ≈ 1450 (dải 200WC, DU_LIEU/WC.xlsx);
#         mức giữa: H = Hmax − (Hmax − 5)·(Q/1100)^n qua đúng 3 điểm.
import sys, math, openpyxl
OUT = sys.argv[1]
M = [('200WC600-15-45', 45, 60, 25), ('200WC600-20-55', 55, 75, 30)]; QM, HE = 1100, 5
wb = openpyxl.Workbook(); ws = wb.active; ws.title = 'THONG_TIN'
for r in [('khoa', 'gia_tri', 'nguon'), ('nhom', 'WC (bơm cắt rác chìm)', 'lời anh 04/12/2026'), ('so_cuc', 4, 'dải 200WC DU_LIEU/WC.xlsx'), ('toc_do_vg_ph', 1450, 'dải 200WC DU_LIEU/WC.xlsx')]: ws.append(r)
m = wb.create_sheet('MODEL'); m.append(('hang', 'model_1pha', 'model_3pha', 'p2_kw', 'p2_hp', 'dong_A_1pha', 'dong_A_3pha', 'dien_ap_1pha', 'dien_ap_3pha', 'hong_hut', 'hong_xa', 'thong_so_khac', 'nguon', 'nghi_ngo'))
qh = wb.create_sheet('QH'); qh.append(('hang', 'model', 'q_m3h', 'h_m', 'nguon'))
for ma, kw, hp, hm in M:
    qd, hd = map(float, ma[5:].split('-')[:2]); n = math.log((hm - hd) / (hm - HE)) / math.log(qd / QM); f = lambda q: hm - (hm - HE) * (q / QM) ** n
    assert n >= 1 and abs(f(qd) - hd) < 1e-9
    m.append(('AQUARIS', None, ma, kw, hp, None, None, None, '380–415 V', None, 200, f'Qmax {QM} m³/h; Hmax {hm} m; H tại Qmax {HE} m (QĐ 179); điểm làm việc {qd:g} m³/h – {hd:g} m; n_mu {n:.4f}', 'lời anh 04/12/2026 (QĐ 195)', None))
    for q in range(0, QM + 1, 100):
        h, s = (hm, 'NGUỒN: Hmax lời anh') if q == 0 else (hd, 'NGUỒN: điểm làm việc theo mã') if q == qd else (HE, 'NGUỒN: Qmax lời anh; H 5 m SUY RA (QĐ 179)') if q == QM else (round(f(q), 1), f'SUY RA: H = {hm} − {hm - HE}·(Q/{QM})^{n:.4f} = {f(q):.3f}')
        qh.append(('AQUARIS', ma, q, h, s))
    print(ma, 'n', round(n, 4), [(r[2], r[3]) for r in qh.iter_rows(min_row=2, values_only=True) if r[1] == ma])
wb.save(OUT)
