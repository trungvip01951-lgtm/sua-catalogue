# Catalogue riêng REDPUMP 14/12/2026 (QĐ 196): 4 mã, số theo lời anh; mức giữa SUY RA. KHÔNG sửa DU_LIEU.
# Dùng: python mk_xlsx.py <gốc kho> → <MÃ>.xlsx cạnh tệp này
import sys, os, math, openpyxl
R = sys.argv[1]; D = os.path.dirname(os.path.abspath(__file__))
src = openpyxl.load_workbook(R + '/DU_LIEU/CM.xlsx', data_only=True)
m = {r[2]: r[3] for r in src['QH'].iter_rows(min_row=2, values_only=True) if r[0] == 'REDPUMP' and r[1] == 'CM 40-200/7.5'}
assert m == {0: 57, 18: 53.6, 24: 51.5, 27: 50, 36: 45, 42: 41, 48: 36.5}, m
d30 = 57 - (m[27] + (m[36] - m[27]) * 3 / 9)                # độ sụt bản chuẩn tại 30 m³/h = 8.667
nCM = math.log((57 - m[42]) / d30) / math.log(42 / 30)        # dáng đường bản chuẩn: sụt(Q) ∝ Q^n
M = [  # tệp, model, kW, HP, Hmax, Qmax, Hend, (Qd, Hd), lưới Q, 1 pha?, công thức
 ('CM', 'CM 40-200/7.5', 7.5, 10, 60, 42, None, (30, 55), list(range(6, 43, 6)), False),  # anh 14/12: trục ngang đường bắt đầu từ 6 m³/h
 ('SFM', 'SFM6-22-0.75F', 0.75, 1, 25, 12, 0, (10, 10), list(range(0, 13, 2)), True),
 ('SSM', 'SSM-250F', 0.25, 0.33, 7, 6, 0, (2, 5), list(range(0, 7)), True),
 ('PR', 'PR2506', 0.1, 0.13, 2.5, 2.5, 0, (1.2, 1.5), [0, 0.5, 1, 1.2, 1.5, 2, 2.5], True)]
for tep, mod, kw, hp, H0, Q1, HE, (QD, HD), G, mot in M:
    if HE is None:   # CM: H = 60 − 5·(Q/30)^n, n theo dáng bản chuẩn REDPUMP CM 40-200/7.5
        n = nCM; f = lambda q: H0 - (H0 - HD) * (q / QD) ** n; ct = f'H = {H0} − {H0 - HD}·(Q/{QD})^{n:.4f} (n theo dáng đường bản chuẩn REDPUMP CM 40-200/7.5)'
    else:            # bơm chìm: Q max tại H = 0 (quy ước SS); H = Hmax·(1 − (Q/Qmax)^n) qua điểm làm việc
        n = math.log(1 - HD / H0) / math.log(QD / Q1); f = lambda q: H0 * (1 - (q / Q1) ** n); ct = f'H = {H0}·(1 − (Q/{Q1})^{n:.4f})'
    assert n > 1 and abs(f(QD) - HD) < 1e-9
    wb = openpyxl.Workbook(); ws = wb.active; ws.title = 'THONG_TIN'
    for row in [('khoa', 'gia_tri', 'nguon'), ('nhom', 'CM' if tep == 'CM' else 'bơm chìm', 'lời anh 14/12/2026 (QĐ 196)'),
                ('so_cuc', 'KHÔNG GHI' if tep == 'PR' else 2, 'SUY RA' if tep != 'PR' else 'CHƯA CÓ: anh không cho tốc độ'), ('toc_do_vg_ph', 'KHÔNG GHI' if tep == 'PR' else 2900 if tep == 'CM' else 2850, 'SUY RA theo bản chuẩn REDPUMP CM / SS')]: ws.append(row)
    mm = wb.create_sheet('MODEL'); mm.append(('hang', 'model_1pha', 'model_3pha', 'p2_kw', 'p2_hp', 'dong_A_1pha', 'dong_A_3pha', 'dien_ap_1pha', 'dien_ap_3pha', 'hong_hut', 'hong_xa', 'thong_so_khac', 'nguon', 'nghi_ngo'))
    mm.append(('REDPUMP', mod if mot else None, None if mot else mod, kw, hp, None, None, '220–240 V' if mot else None, None if mot else '380–415 V', 65 if tep == 'CM' else None, 40 if tep == 'CM' else None,
               f'H max {H0} m; Q max {Q1} m³/h' + ('' if HE is None else ' (tại H = 0)') + f'; điểm làm việc {QD} m³/h – {HD} m; {ct}', 'lời anh 14/12/2026 (QĐ 196)', None))
    qh = wb.create_sheet('QH'); qh.append(('hang', 'model', 'q_m3h', 'h_m', 'nguon'))
    for q in G:
        h = round(f(q), 2 if H0 < 5 else 1); ng = 'SUY RA: ' + ct + f' = {f(q):.3f}'
        if q == 0: h, ng = H0, 'NGUỒN lời anh (áp max)'
        if q == QD: h, ng = HD, 'NGUỒN lời anh (điểm làm việc)'
        if q == Q1: h, ng = round(f(q), 2 if H0 < 5 else 1), ('NGUỒN lời anh (lưu lượng max, H = 0)' if HE == 0 else 'NGUỒN lời anh (lưu lượng max); H SUY RA: ' + ct + f' = {f(q):.3f}')
        qh.append(('REDPUMP', mod, q, h, ng))
    wb.save(f'{D}/{tep}.xlsx'); print(mod, f'n={n:.4f}', [(r[2], r[3]) for r in qh.iter_rows(min_row=2, values_only=True)])
