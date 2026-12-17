# Kiểm số 3 bản 2IVT-MHI: mã 2IVT có ở trang nào, số bảng anh có ở tr.2, bảng Q–H tr.3–4 khớp 2IVT-MHI.xlsx (làm tròn 0,1)
import sys, re, pymupdf, openpyxl
ANH = {'405': ('1.1', '7.2', '14.4', '45', '4.0'), '803': ('1.1', '10', '20', '28', '2.4'), '804': ('1.5', '10', '20', '38', '3.0'), '1604': ('2.2', '26', '52', '36', '3.0')}
DN = {'405': ('32', '25'), '803': ('40', '32'), '804': ('40', '32'), '1604': ('50', '40')}
wb = openpyxl.load_workbook('2IVT-MHI.xlsx', data_only=True); QH = {}
for r in wb['QH'].iter_rows(min_row=2, values_only=True):
    if r[0] == 'PEROTAC': QH.setdefault(r[1], {})[r[2]] = r[3]
S = ' - Cụm tăng áp biến tần 2IVT-MHI (UNG VIEN 01).pdf'
for H in ('PEROTAC', 'REDPUMP', 'AQUARIS'):
    d = pymupdf.open(H + S); T = [p.get_text() for p in d]; loi = []
    codes = [f'2IVT-{c}{v}' for c in ANH for v in 'TM']
    for i in (0, 1):
        miss = [c for c in codes if c not in T[i]]
        if miss: loi.append(f'tr.{i+1} thiếu {miss}')
    toks = re.findall(r'[\d.]+', T[1])
    for c, vals in ANH.items():
        for v in vals + DN[c]:
            if v not in toks: loi.append(f'tr.2 thiếu số {v} ({c})')
        if f'MHI-{c}Q' not in T[1]: loi.append(f'tr.2 thiếu MHI-{c}Q')
    n = 0
    for c in ANH:
        pg = 2 if c in ('405', '803') else 3
        if f'2IVT-{c}T' not in T[pg] or f'2IVT-{c}M' not in T[pg]: loi.append(f'tr.{pg+1} thiếu tiêu đề {c}')
        tk = re.findall(r'[\d.]+', T[pg])
        for lab in ('1 pump', '2 pumps'):
            for q, h in QH[f'2IVT-{c} {lab}'].items():
                n += 1
                if '%g' % round(h, 1) not in tk: loi.append(f'Q–H {c} {lab} Q={q} H={round(h,1)} không thấy')
    print(H, 'ĐẠT' if not loi else 'LỖI', f'({n} ô Q–H)', loi[:6])
