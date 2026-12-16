# -*- coding: utf-8 -*-
"""Tra một mã bơm ở mọi nơi gốc bằng MỘT lệnh, thay cho AI tự mở Excel/PDF/danh mục ảnh (QĐ 201, 16/12/2026).

Dùng (tại gốc kho):  python tools/tra_ma.py "<mã hoặc một phần mã>" [--hang PEROTAC] [--qh] [--max 15]
  vd: tra_ma.py "2CDX200/50"   tra_ma.py "CM 40-200" --hang REDPUMP --qh   tra_ma.py SFM6-22

In ra (ngắn):
  1. DU_LIEU/<NHÓM>.xlsx: hãng, mã 1 pha / 3 pha, kW, HP, A, họng (sheet MODEL) hoặc dòng sheet BANG;
     tóm tắt Q–H (số điểm, Q min–max, H max–min; --qh in đủ cặp Q:H).
  2. Catalogue đã duyệt (CATALOG SUA/CATALOGUE DA DUYET) có mã: tệp + trang.
  3. Ảnh trên các trang đó theo KHO_ANH/DANH_MUC.csv (tệp ảnh, trạng thái ĐẠT/CẦN THAY…).
  4. PDF catalogue riêng trong work/ có mã (tệp + trang; LOI_DA_GAP A24), BAO_CAO.md và số QĐ có nhắc mã.
So khớp: bỏ khoảng trắng, không phân biệt hoa/thường, "/" và "-" coi như nhau.
Chữ PDF đọc một lần rồi giữ ở bộ đệm ngoài kho ($HOME/.cache/sua_catalogue/), tự đọc lại khi PDF đổi.
Chỉ ĐỌC, không ghi gì vào kho. Số in ra là số trong tệp gốc — không suy ra.
"""
import argparse, csv, json, os, re, sys
from collections import defaultdict
from pathlib import Path

K = Path(os.environ.get('TRA_MA_KHO') or Path(__file__).resolve().parents[1])
DD = K / 'CATALOG SUA' / 'CATALOGUE DA DUYET'
CACHE = Path(os.environ.get('TRA_MA_CACHE') or Path.home() / '.cache' / 'sua_catalogue' / 'chu_pdf.json')


def chuan(s):
    s = str(s or '').lower().replace('–', '-').replace('—', '-').replace('/', '-').replace('×', 'x')
    return re.sub(r'\s+', '', s)


def so(v):
    if v is None or v == '':
        return '–'
    if isinstance(v, float) and v.is_integer():
        v = int(v)
    return str(v)


def tra_du_lieu(q, hang, in_qh):
    import openpyxl
    ra = []
    for f in sorted((K / 'DU_LIEU').glob('*.xlsx')):
        wb = openpyxl.load_workbook(f, read_only=True, data_only=True)
        nh = f.stem
        if 'MODEL' in wb.sheetnames:
            ws = wb['MODEL']; rows = ws.iter_rows(values_only=True); h = [str(x) for x in next(rows)]
            ix = {k: i for i, k in enumerate(h)}
            khop = []
            for r in rows:
                if not r or not r[0]:
                    continue
                m1, m3 = r[ix['model_1pha']], r[ix['model_3pha']]
                if (q in chuan(m1) or q in chuan(m3)) and (not hang or str(r[0]).upper() == hang):
                    khop.append(r)
            if khop:
                qh = defaultdict(list)
                if 'QH' in wb.sheetnames:
                    for r in wb['QH'].iter_rows(min_row=2, values_only=True):
                        if r and r[1] and q in chuan(r[1]) and (not hang or str(r[0]).upper() == hang):
                            qh[(str(r[0]), str(r[1]))].append((r[2], r[3]))
                for r in khop:
                    g = lambda k: r[ix[k]] if k in ix else None
                    ma = ' / '.join(x for x in [g('model_1pha'), g('model_3pha')] if x)
                    ra.append(f"  {nh}.xlsx MODEL · {r[0]} · {ma} · {so(g('p2_kw'))} kW · {so(g('p2_hp'))} HP · "
                              f"A 1~{so(g('dong_A_1pha'))}/3~{so(g('dong_A_3pha'))} · họng {so(g('hong_hut'))}/{so(g('hong_xa'))}"
                              + (f" · NGHI NGỜ: {g('nghi_ngo')}" if g('nghi_ngo') else ''))
                    for m in [g('model_3pha'), g('model_1pha')]:
                        d = qh.get((str(r[0]), str(m)))
                        if d:
                            qs = [x for x, _ in d]; hs = [y for _, y in d]
                            ra.append(f"      Q–H {m}: {len(d)} điểm, Q {so(min(qs))}–{so(max(qs))} m³/h, H {so(max(hs))}–{so(min(hs))} m"
                                      + ('  [' + ' '.join(f'{so(x)}:{so(y)}' for x, y in d) + ']' if in_qh else ''))
                            break
        if 'BANG' in wb.sheetnames:
            ws = wb['BANG']; rows = ws.iter_rows(values_only=True); h = [str(x) for x in next(rows)]
            for r in rows:
                if r and len(r) > 1 and r[1] and q in chuan(r[1]) and (not hang or str(r[0]).upper() == hang):
                    ra.append(f'  {nh}.xlsx BANG · ' + ' · '.join(f'{k}={so(v)}' for k, v in zip(h, r) if v not in (None, '')))
    return ra


def chu_pdf():
    import pymupdf
    cache = {}
    if CACHE.exists():
        try:
            cache = json.loads(CACHE.read_text(encoding='utf-8'))
        except Exception:
            cache = {}
    doi = False
    out = {}
    for p in sorted(DD.glob('*/*.pdf')) + sorted((K / 'work').glob('*/*.pdf')):
        rel = str(p.relative_to(DD)) if DD in p.parents else 'work/' + str(p.relative_to(K / 'work')); st = p.stat(); key = f'{st.st_size}:{int(st.st_mtime)}'
        c = cache.get(rel)
        if not c or c['key'] != key:
            with pymupdf.open(p) as d:
                c = {'key': key, 'trang': [chuan(pg.get_text()) for pg in d]}
            doi = True
        out[rel] = c
    if doi:
        CACHE.parent.mkdir(parents=True, exist_ok=True)
        CACHE.write_text(json.dumps(out, ensure_ascii=False), encoding='utf-8')
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('ma'); ap.add_argument('--hang'); ap.add_argument('--qh', action='store_true'); ap.add_argument('--max', type=int, default=15)
    a = ap.parse_args()
    q = chuan(a.ma); hang = a.hang.upper() if a.hang else None
    if len(q) < 3:
        sys.exit('Mã quá ngắn (≥ 3 ký tự)')
    print(f'TRA MÃ "{a.ma}"' + (f' · hãng {hang}' if hang else ''))
    dl = tra_du_lieu(q, hang, a.qh)
    print(f'1. DU_LIEU: {len([x for x in dl if not x.startswith("      ")])} dòng')
    for x in dl[: a.max * 2]:
        print(x)
    if len(dl) > a.max * 2:
        print(f'  … còn {len(dl) - a.max * 2} dòng (thêm --hang hoặc gõ mã đầy đủ hơn)')
    trang, trang_wk = {}, {}
    for rel, c in chu_pdf().items():
        ten = rel.split('/')[-1].upper()
        if hang and not ten.startswith(hang):
            continue
        tr = [i + 1 for i, t in enumerate(c['trang']) if q in t]
        if tr:
            (trang_wk if rel.startswith('work/') else trang)[rel] = tr
    print(f'2. Catalogue đã duyệt có mã: {len(trang)} tệp')
    for rel, tr in list(trang.items())[: a.max]:
        print(f'  {rel} — tr. {",".join(map(str, tr))}')
    anh = []
    dm = K / 'KHO_ANH' / 'DANH_MUC.csv'
    if dm.exists() and trang:
        with open(dm, encoding='utf-8-sig') as f:
            for r in csv.DictReader(f):
                tr = trang.get(r['tep_pdf'])
                if tr and int(r['trang']) in tr and r['trang_thai'] not in ('LOGO?',):
                    anh.append((r['tep_pdf'].split('/')[0], r['tep_anh'], r['trang_thai'], r['w_px'], r['h_px']))
    anh = sorted(set(anh))
    print(f'3. Ảnh trên các trang đó (KHO_ANH): {len(anh)}')
    for h, t, s, w, hh in anh[: a.max]:
        print(f'  {h} · {t} · {w}×{hh} px · {s}')
    wk = []
    for b in sorted((K / 'work').glob('*/BAO_CAO.md')):
        if q in chuan(b.read_text(encoding='utf-8', errors='replace')):
            wk.append(b.parent.name)
    qd = []
    for l in (K / 'rules' / 'QUYET_DINH_ANH.md').read_text(encoding='utf-8').splitlines():
        m = re.match(r'^(\d+)\. \[', l)
        if m and q in chuan(l):
            qd.append(m.group(1))
    print(f'4. PDF trong work/ (catalogue riêng, CHƯA duyệt) có mã: {len(trang_wk)} tệp')
    for rel, tr in list(trang_wk.items())[: a.max]:
        print(f'  {rel} — tr. {",".join(map(str, tr))}')
    print(f'   BAO_CAO.md trong work/ có nhắc mã: {", ".join(wk) or "không"}')
    print(f'   QĐ có nhắc mã: {", ".join(qd) or "không"} (đọc: python tools/ghi_so.py qd-xem <số>)')


if __name__ == '__main__':
    main()
