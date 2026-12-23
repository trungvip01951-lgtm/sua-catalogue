# 8SP95-12_dat_hang.xlsx — bản đặt hàng (QĐ 216): chỉ 3 điểm có nguồn, không chép mốc giữa của bản tiêu chuẩn. Dùng: python mk_dat_hang.py <8SP95.xlsx> <tệp ra>
import sys, openpyxl
wb = openpyxl.load_workbook(sys.argv[1]); M = '8SP95-12'
for s, c in (('MODEL', 3), ('QH', 2), ('DIEM_LAM_VIEC', 1)):
    w = wb[s]
    for i in range(w.max_row, 1, -1):
        if w.cell(i, c).value != M: w.delete_rows(i)
w = wb['QH']; w.delete_rows(2, w.max_row)
for q, h, n in [(0, 246, 'báo giá 23/12/2026: cột áp max'), (100, 140, 'lời anh 23/12/2026 15:28 (QĐ 216): hãng nhận làm đúng yêu cầu; giải trình A.2'), (110, 111, 'Qmax báo giá; H theo bản tiêu chuẩn tr.34 — chờ hãng xác nhận cho bản đặt hàng')]: w.append(('AQUARIS', M, q, h, n))
w = wb['DIEM_LAM_VIEC']; w.delete_rows(2, w.max_row); w.append((M, 100, 140, 'giải trình tr.1 mục A.2; lời anh QĐ 216', 140, 0))
wb['THONG_TIN'].append(('dat_hang', M, 'QĐ 216')); wb.save(sys.argv[2])
