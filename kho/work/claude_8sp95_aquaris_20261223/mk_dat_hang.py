# 8SP95-12_dat_hang.xlsx — bản đặt hàng (QĐ 216): 3 điểm có nguồn; mốc giữa tính từ đường qua 3 điểm — NGOẠI LỆ DO ANH CHỌN (QĐ 217: "e vẽ lại cho a"). Dùng: python mk_dat_hang.py <8SP95.xlsx> <tệp ra>
import sys, openpyxl, numpy as np
wb = openpyxl.load_workbook(sys.argv[1]); M = '8SP95-12'
for s, c in (('MODEL', 3), ('QH', 2), ('DIEM_LAM_VIEC', 1)):
    w = wb[s]
    for i in range(w.max_row, 1, -1):
        if w.cell(i, c).value != M: w.delete_rows(i)
w = wb['QH']; w.delete_rows(2, w.max_row)
n_ = 8.0159; a_, b_ = np.linalg.solve([[100, (100 / 110) ** n_], [110, 1]], [246 - 140, 246 - 111]); f = lambda q: 246 - a_ * q - b_ * (q / 110) ** n_
DS = [(0, 246, 'báo giá 23/12/2026: cột áp max'), (100, 140, 'lời anh 23/12/2026 15:28 (QĐ 216): hãng nhận làm đúng yêu cầu; giải trình A.2'), (110, 111, 'Qmax báo giá; H theo bản tiêu chuẩn tr.34 — chờ hãng xác nhận cho bản đặt hàng')]
DS += [(q, round(f(q)), f'SUY RA: đường qua 3 điểm = {f(q):.2f}; NGOẠI LỆ DO ANH CHỌN (QĐ 217)') for q in (60, 80, 90, 95)]
for q, h, n in sorted(DS): w.append(('AQUARIS', M, q, h, n))
w = wb['DIEM_LAM_VIEC']; w.delete_rows(2, w.max_row); w.append((M, 100, 140, 'giải trình tr.1 mục A.2; lời anh QĐ 216', 140, 0))
wb['THONG_TIN'].append(('dat_hang', M, 'QĐ 216')); wb.save(sys.argv[2])
