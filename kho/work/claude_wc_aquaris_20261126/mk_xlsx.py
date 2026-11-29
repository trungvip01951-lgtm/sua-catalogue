# WCA.xlsx — AQUARIS WC 6 mã, catalogue riêng theo lời anh 26/11/2026 (QĐ 192). KHÔNG sửa DU_LIEU/WC.xlsx.
# NGUỒN lời anh: Qmax, Hmax, kW, DN; điểm làm việc = hai số giữa mã (QĐ 177).
# SUY RA: H tại Qmax = nấc theo công suất trong dải chuẩn cùng cỡ họng (QĐ 19; DU_LIEU/WC.xlsx AQUARIS); HP theo DU_LIEU; tốc độ theo cỡ (65–100: 2900, 200: 1450);
#         mức giữa: H = Hmax − (Hmax − Hend)·(Q/Qmax)^n qua đúng 3 điểm (0/Hmax, điểm làm việc, Qmax/Hend).
# Dùng: python mk_xlsx.py <thư mục ra> [Hmax của 100WC100-15-5.5]
import sys, math, re, openpyxl
OUT = sys.argv[1]; H4 = float(sys.argv[2]) if len(sys.argv) > 2 else None
#        mã,                kW,  HP,  DN, Qmax, Hmax, Hend, lưới Q
M = [('65WC35-15-3',        3,   4,   65,  83,  20, 3, list(range(0, 81, 10)) + [35, 83]),
     ('80WC50-12-3',        3,   4,   80, 100,  20, 2, list(range(0, 101, 10))),
     ('100WC100-15-5.5',  5.5, 7.5,  100, 200,  H4, 2, list(range(0, 201, 20)) + [155]),
     ('100WC100-20-11',    11,  15,  100, 155,  40, 5, list(range(0, 141, 20)) + [155]),
     ('200WC300-15-18.5', 18.5, 25,  200, 620,  18, 3, list(range(0, 601, 50)) + [620]),
     ('200WC250-22-30',    30,  40,  200, 795,  28, 4, list(range(0, 751, 50)) + [620, 795])]
HD = ('hang', 'model_1pha', 'model_3pha', 'p2_kw', 'p2_hp', 'dong_A_1pha', 'dong_A_3pha', 'dien_ap_1pha', 'dien_ap_3pha', 'hong_hut', 'hong_xa', 'thong_so_khac', 'nguon', 'nghi_ngo')
def tep(ten, ms, n_rpm, cuc):
    wb = openpyxl.Workbook(); ws = wb.active; ws.title = 'THONG_TIN'
    for r in [('khoa', 'gia_tri', 'nguon'), ('nhom', 'WC (bơm cắt rác chìm)', 'lời anh 26/11/2026'), ('so_cuc', cuc, 'DU_LIEU/WC.xlsx'), ('toc_do_vg_ph', n_rpm, 'DU_LIEU/WC.xlsx')]: ws.append(r)
    m = wb.create_sheet('MODEL'); m.append(HD); qh = wb.create_sheet('QH'); qh.append(('hang', 'model', 'q_m3h', 'h_m', 'nguon'))
    for ma, kw, hp, dn, qm, hm, he, luoi in ms:
        if hm is None: continue
        qd, hd = map(float, re.match(r'\d+WC(\d+)-(\d+)-', ma).groups()); assert he < hd < hm and 0 < qd < qm, ma
        n = math.log((hm - hd) / (hm - he)) / math.log(qd / qm); assert n >= 1, (ma, n)
        f = lambda q: hm - (hm - he) * (q / qm) ** n
        m.append(('AQUARIS', None, ma, kw, hp, None, None, None, '380–415 V', None, dn, f'Qmax {qm} m³/h; Hmax {hm:g} m; H tại Qmax {he} m (nấc QĐ 19); điểm làm việc {qd:g} m³/h – {hd:g} m; n_mu {n:.4f}', 'lời anh 26/11/2026 (QĐ 192)', None))
        for q in sorted(set(luoi)):
            if q > qm: continue
            h, s = (hm, 'NGUỒN: Hmax lời anh') if q == 0 else (hd, 'NGUỒN: điểm làm việc theo mã (QĐ 177)') if q == qd else (he, 'NGUỒN: Qmax lời anh; H theo nấc QĐ 19 (SUY RA)') if q == qm else (round(f(q), 1), f'SUY RA: H = {hm:g} − {hm - he:g}·(Q/{qm})^{n:.4f} = {f(q):.3f}')
            qh.append(('AQUARIS', ma, q, h, s))
        print(ma, 'n', round(n, 3), [(r[2], r[3]) for r in qh.iter_rows(min_row=2, values_only=True) if r[1] == ma])
    wb.save(f'{OUT}/{ten}.xlsx')
tep('WCA_65', M[0:1], 2900, 2); tep('WCA_80', M[1:2], 2900, 2); tep('WCA_100', M[2:4], 2900, 2); tep('WCA_200', M[4:6], 1450, 4); tep('WCA_nho', M[0:4], 2900, 2)
