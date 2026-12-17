# -*- coding: utf-8 -*-
"""Tạo 2IVT-MHI.xlsx (17/12/2026): số SUY RA theo quy tắc anh Trung (1 bơm = MHI bơm đơn; 2 bơm song song = Q×2, cùng H).
Đường 1 bơm lấy mẫu từ PEROTAC - Bơm trục ngang MHI.pdf tr.2 (đã duyệt); Hmax/định mức/Qmax/DN theo DU_LIEU/MHI.xlsx;
áp cài đặt theo sheet IVT_MHI. Dùng: python tao_du_lieu.py <gốc kho> <thư mục việc>"""
import sys, pymupdf, numpy as np, openpyxl, hashlib
R, W = sys.argv[1], sys.argv[2]
SRC = R + '/CATALOG SUA/CATALOGUE DA DUYET/PEROTAC/PEROTAC - Bơm trục ngang MHI.pdf'
SHA = hashlib.sha256(open(SRC, 'rb').read()).hexdigest()[:12]
p = pymupdf.open(SRC)[1]
curves = [x for x in p.get_drawings() if (x.get('width') or 0) == 1.25 and len(x['items']) == 1 and x['items'][0][0] == 'c']
words = p.get_text('words')
CH = {'402-406': (300, 400, 570, 600, ['MHI-402', 'MHI-403', 'MHI-404', 'MHI-405', 'MHI-406']),
      '802-805': (20, 595, 300, 790, ['MHI-802', 'MHI-803', 'MHI-804', 'MHI-805']),
      '1602-1604': (300, 595, 570, 790, ['MHI-1602', 'MHI-1603', 'MHI-1604'])}
def num(s):
    try: return float(s)
    except ValueError: return None
def bez(c, t):
    P = c['items'][0][1:5]
    return [(1-t)**3*P[0][i] + 3*(1-t)**2*t*P[1][i] + 3*(1-t)*t**2*P[2][i] + t**3*P[3][i] for i in (0, 1)]
CUR = {}
for x0, y0, x1, y1, models in CH.values():
    cs = [c for c in curves if x0 < c['rect'].x0 < x1 and y0 < c['rect'].y0 < y1]
    qlab = [w for w in words if w[4] == '(m³/h)' and x0 < w[0] < x1 and y0 < w[1] < y1][0]
    xs = [((w[0]+w[2])/2, num(w[4])) for w in words if 15 < qlab[1]-w[1] < 25 and num(w[4]) is not None and x0 < w[0] < x1]
    xa = min(v for v, _ in xs)
    ys = [((w[1]+w[3])/2, num(w[4])) for w in words if num(w[4]) is not None and w[2] < xa - 1 and x0 < w[0] < x1 and y0 - 5 < w[1] < qlab[1] - 22]
    ax, bx = np.polyfit([v for _, v in xs], [q for q, _ in xs], 1); ay, by = np.polyfit([v for _, v in ys], [q for q, _ in ys], 1)
    cs.sort(key=lambda c: -bez(c, 0)[1])
    assert len(cs) == len(models)
    for m, c in zip(models, cs):
        P = np.array([bez(c, t) for t in np.linspace(0, 1, 4001)])
        CUR[m] = ((P[:, 0] - bx) / ax, (P[:, 1] - by) / ay)
du = openpyxl.load_workbook(R + '/DU_LIEU/MHI.xlsx', data_only=True)
MD = {r[2]: r for r in du['MODEL'].iter_rows(min_row=2, values_only=True) if r[0] == 'PEROTAC'}
QR = {}
for r in du['QH'].iter_rows(min_row=2, values_only=True):
    if r[0] == 'PEROTAC': QR.setdefault(r[1], []).append((r[2], r[3]))
PS = {r[1]: r for r in du['IVT_MHI'].iter_rows(min_row=2, values_only=True) if r[0] == 'PEROTAC'}
SETS = [('405', 1), ('803', 2), ('804', 2), ('1604', 4)]     # (mã, bước Q 1 bơm m³/h)
def kv(s):
    return dict(x.strip().split('=', 1) for x in s.split(';') if '=' in x and x.strip().split('=', 1)[0] in ('Hmax', 'H danh định', 'Qmax', 'Q danh định'))
wb = openpyxl.Workbook(); ws = wb.active; ws.title = 'THONG_TIN'
for r in [('khoa', 'gia_tri', 'nguon'), ('nhom', '2IVT-MHI', 'anh Trung 17/12/2026'),
          ('ten_dong_EN', '2IVT-MHI - TWIN-PUMP BOOSTER SET WITH FREQUENCY INVERTER', 'anh Trung 17/12/2026'),
          ('hang_co', 'PEROTAC,REDPUMP,AQUARIS', 'anh Trung 17/12/2026: "cho a cả redpump và aquaris"'), ('tan_so', '50 Hz', 'MHI'), ('so_cuc', 'KHÔNG GHI', 'MHI không ghi'),
          ('toc_do_vg_ph', 'KHÔNG GHI', 'MHI không ghi'),
          ('dieu_kien', 'Approved fluids Clean water · Fluid temperature 0–100 °C · Max. suction lift 8 m · Max. pressure 10 bar · Protection class IP54', 'DU_LIEU/MHI.xlsx'),
          ('dien_ap_1pha', '1~ 220–240 V (mã đuôi M)', 'anh Trung 17/12/2026; bảng giá tối thiểu v8 (2IVT-xxxM)'),
          ('dien_ap_3pha', '3~ 380–415 V (mã đuôi T)', 'anh Trung 17/12/2026'),
          ('ghi_chu', f'Số SUY RA: đường 1 bơm lấy mẫu từ PEROTAC - Bơm trục ngang MHI.pdf tr.2 (đã duyệt, mã kiểm {SHA}), dịch nhẹ để H(0)=Hmax; Hmax, định mức, Qmax, DN theo DU_LIEU/MHI.xlsx; 2 bơm song song: Q×2 tại cùng H; bản M thủy lực giống bản T.', 'tự tính')]:
    ws.append(r)
mo = wb.create_sheet('MODEL'); qh = wb.create_sheet('QH'); sv = wb.create_sheet('BO')
mo.append(('hang', 'model_1pha', 'model_3pha', 'p2_kw', 'p2_hp', 'dong_A_1pha', 'dong_A_3pha', 'dien_ap_1pha', 'dien_ap_3pha', 'hong_hut', 'hong_xa', 'thong_so_khac', 'nguon', 'nghi_ngo'))
qh.append(('hang', 'model', 'q_m3h', 'h_m', 'nguon'))
sv.append(('ma_ban_T', 'ma_ban_M', 'ma_cum', 'bom', 'p2_kw_1bom', 'hmax', 'q_dm', 'h_dm', 'qmax_1', 'qmax_2', 'hut', 'xa', 'ap_cai_dat_bar', 'lech_dich_m'))
for code, step in SETS:
    m = 'MHI-' + code; r = MD[m]; k = kv(r[11]); hmax, qmax = float(k['Hmax'].split()[0]), float(k['Qmax'].split()[0])
    qd, hd = QR[m][0]; Q, Hh = CUR[m]; i = np.argsort(Q); Q, Hh = Q[i], Hh[i]
    off = float(np.interp(0, Q, Hh)) - hmax
    f = lambda q: round(float(np.interp(q, Q, Hh)) - off, 2)   # lưu 2 số lẻ cho đường trơn; bảng in làm tròn 0,1
    assert abs(qmax - Q.max()) < 0.05, (m, qmax, Q.max())
    assert abs(f(qd) - hd) <= 0.1, (m, f(qd), hd)
    q1 = [float(x) for x in np.arange(0, qmax + 1e-9, step)]
    if q1[-1] != qmax: q1.append(qmax)
    one = [(q, hmax if q == 0 else f(q)) for q in q1]
    assert abs(round(f(qd), 1) - hd) < 1e-9, (m, f(qd), hd)          # điểm định mức làm tròn 0,1 = số đã duyệt
    two = [(2 * q, h) for q, h in one]
    if qmax not in [q for q, _ in two]: two.append((qmax, f(qmax / 2))); two.sort()
    for lab, pts, src in [('1 pump', one, 'suy ra: đường bơm đơn đã duyệt'), ('2 pumps', two, 'suy ra: đường bơm đơn đã duyệt ×2 lưu lượng')]:
        name = f'2IVT-{code} {lab}'
        for HG in ('PEROTAC', 'REDPUMP', 'AQUARIS'):
          mo.append((HG, None, name, r[3], None, None, None, None, '380–415 V', r[9], r[10],
                   f'2 × {m}; Hmax {hmax:g} m; định mức 1 bơm {qd:g} m³/h @ {hd:g} m; Qmax 1 bơm {qmax:g}, 2 bơm {2*qmax:g} m³/h; áp cài đặt {PS["IVT-MHI"+code][4]:g} bar (theo IVT-MHI{code})', 'anh Trung 17/12/2026 — số suy ra (3 hãng cùng số MHI, DU_LIEU/MHI.xlsx)', None))
          for q, h in pts: qh.append((HG, name, q, h, src))
    sv.append((f'2IVT-{code}T', f'2IVT-{code}M', f'MHI-{code}Q', f'2 × {m}', r[3], hmax, qd, hd, qmax, 2 * qmax, r[9], r[10], PS['IVT-MHI' + code][4], round(off, 3)))
    print(code, 'lệch dịch %.3f m' % off, '1 bơm', one, '\n     2 bơm', two)
wb.save(W + '/2IVT-MHI.xlsx')
