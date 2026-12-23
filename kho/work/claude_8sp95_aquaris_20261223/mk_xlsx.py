# 8SP95.xlsx — 3 mã AQUARIS cho catalogue riêng theo báo giá A Nam 23/12/2026. Số chép bằng mã từ DU_LIEU/SP.xlsx (KHÔNG sửa DU_LIEU).
# Điểm làm việc: bản giải trình tr.1–2 (cột "Thông số kỹ thuật của E-HSMT"). Dùng: python mk_xlsx.py <gốc kho> <tệp ra>
import sys, openpyxl
R, OUT = sys.argv[1:3]
MA = sys.argv[3].split(',') if len(sys.argv) > 3 else ['8SP95-5', '8SP95-12', '8SP95-16']   # thêm mã thay thế: tham số 3, vd 8SP95-14
BG = {'8SP95-5': (110, 102, 22), '8SP95-12': (110, 246, 55), '8SP95-16': (110, 326, 75)}   # báo giá: Qmax, Hmax, kW
DLV = {'8SP95-5': (100, 50, 'giải trình tr.1 mục A.1'), '8SP95-12': (100, 140, 'giải trình tr.1 mục A.2'), '8SP95-16': (100, 175, 'giải trình tr.2 mục A.3'),
       '8SP95-14': (100, 140, 'giải trình tr.1 mục A.2 (mã thay cho 8SP95-12, chưa có báo giá)')}
g = openpyxl.load_workbook(R + '/DU_LIEU/SP.xlsx', data_only=True); wb = openpyxl.Workbook(); wb.remove(wb.active)
for s in ('THONG_TIN', 'MODEL', 'QH'):
    w = wb.create_sheet(s)
    for i, r in enumerate(g[s].iter_rows(values_only=True)):
        r = list(r)
        if i and s == 'MODEL':
            if r[0] != 'AQUARIS' or r[2] not in MA: continue
            r[8], r[13] = '380 V', None; r[12] += '; điện áp: báo giá 23/12/2026'
        if i and s == 'QH' and (r[0] != 'AQUARIS' or r[1] not in MA): continue
        w.append(r)
w = wb.create_sheet('DIEM_LAM_VIEC'); w.append(('model', 'q_m3h', 'h_m', 'nguon', 'h_bom_tai_q', 'chenh_m'))
for m in MA:
    qh = {r[2]: r[3] for r in wb['QH'].iter_rows(min_row=2, values_only=True) if r[1] == m}
    kw = [r[3] for r in wb['MODEL'].iter_rows(min_row=2, values_only=True) if r[2] == m][0]
    assert m not in BG or (max(qh), qh[0], kw) == BG[m], m       # max báo giá = số hãng
    q, h, n = DLV[m]; w.append((m, q, h, n, qh[q], qh[q] - h)); print(m, 'max khớp báo giá', BG.get(m), '| điểm', q, h, '| bơm cho', qh[q], '| chênh', qh[q] - h)
wb.save(OUT)
