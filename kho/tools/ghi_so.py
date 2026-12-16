# -*- coding: utf-8 -*-
"""Ghi sổ dự án bằng một lệnh, AI KHÔNG phải đọc cả tệp sổ (QĐ 201, 16/12/2026).

Dùng (tại gốc kho):
  python tools/ghi_so.py qd "<lời anh nguyên văn + điều phối hiểu>" --phien CLAUDE_x [--ngay dd/mm/yyyy] [--thu]
        → thêm "N. [mới] ngày anh Trung (phiên …): …" với N = số lớn nhất + 1; in đúng 1 dòng đã ghi.
  python tools/ghi_so.py qd-xem 195 199-200       → in các QĐ đó (không in cả sổ)
  python tools/ghi_so.py qd-tim "2CDX" [--max 10] → in QĐ có từ khoá (cắt 300 ký tự/mục)
  python tools/ghi_so.py qd-kiem [--sua]          → kiểm số QĐ trùng/thiếu/sai thứ tự; --sua xếp lại khối QĐ số cuối
  python tools/ghi_so.py bang --thu-muc <work/...> --tep "<tệp mới nhất (ngày, QĐ)>" --hoi "<còn hỏi anh>" [--xoa] [--thu]
        → thêm/thay/xoá đúng 1 dòng bảng mục D claude/VIEC_CHO_ANH.md (khoá = thư mục work; nơi gốc duy nhất
          danh sách catalogue riêng chờ duyệt — anh duyệt xong thì --xoa)
  python tools/ghi_so.py viec --muc D "<nội dung>" [--thu] → thêm mục (số tiếp theo) vào cuối mục D… của claude/VIEC_CHO_ANH.md
  python tools/ghi_so.py viec-xem [--muc D]       → in tiêu đề + dòng đầu từng mục
  python tools/ghi_so.py ban-giao --phien P "<nội dung ≤ 2 KB>" → claude/BAN_GIAO_<UTC>.md
  python tools/ghi_so.py dong --viec V --phien P --ghi-chu "…" [--niem-phong "<lý do>"]
        → nhả khoá, (nếu có) niêm phong lại, chạy health và in đúng 1 dòng kết quả
Tệp ghi theo UTF-8, giữ nguyên kiểu xuống dòng của tệp (CRLF/LF), đọc lại sau khi ghi.
"""
import argparse, json, os, re, subprocess, sys
from datetime import datetime, timezone, timedelta
from pathlib import Path

K = Path(os.environ.get('GHI_SO_KHO') or Path(__file__).resolve().parents[1])
QD = K / 'rules' / 'QUYET_DINH_ANH.md'
TT = K / 'claude' / 'TRANG_THAI_CLAUDE.md'
VC = K / 'claude' / 'VIEC_CHO_ANH.md'
DUOI_QD = '## Bảng đối chiếu số cũ → số mới'
RE_QD = re.compile(r'^(\d+)\. ')


def doc(p):
    b = p.read_bytes().decode('utf-8')
    nl = '\r\n' if '\r\n' in b else '\n'
    return b.replace('\r\n', '\n'), nl


def ghi(p, text, nl, thu=False):
    if thu:
        return
    data = text.replace('\n', nl).encode('utf-8')
    tmp = p.with_suffix(p.suffix + '.tmp')
    tmp.write_bytes(data)
    os.replace(tmp, p)
    if p.read_bytes() != data:
        sys.exit(f'LỖI: đọc lại {p.name} không khớp')


def hom_nay():
    return datetime.now(timezone(timedelta(hours=7))).strftime('%d/%m/%Y')


# ---------- quyết định ----------
def cac_qd(lines):
    """[(chỉ số dòng, số)] của các dòng 'N. ' sau dòng 'Tổng' đầu tệp (bỏ danh sách 1–3 ở phần hướng dẫn)."""
    out = []
    for i, l in enumerate(lines):
        m = RE_QD.match(l)
        if m and ('[' in l[:20] or int(m.group(1)) > 3):
            out.append((i, int(m.group(1))))
    return out


def qd_them(a):
    t, nl = doc(QD)
    L = t.split('\n')
    qs = cac_qd(L)
    n = max(s for _, s in qs) + 1
    ngay = a.ngay or hom_nay()
    noi = ' '.join(a.noi_dung.split())
    dong = f'{n}. [mới] {ngay} anh Trung (phiên {a.phien}): {noi}'
    try:
        vt = L.index(DUOI_QD)
        while vt > 0 and L[vt - 1].strip() == '':
            vt -= 1
    except ValueError:
        vt = len(L)
        while vt > 0 and L[vt - 1].strip() == '':
            vt -= 1
    L.insert(vt, dong)
    ghi(QD, '\n'.join(L), nl, a.thu)
    print(('THỬ ' if a.thu else '') + f'ĐÃ GHI QĐ {n}: {dong[:160]}')


def qd_xem(a):
    t, _ = doc(QD)
    L = t.split('\n')
    can = set()
    for x in a.so:
        if '-' in x:
            u, v = x.split('-'); can |= set(range(int(u), int(v) + 1))
        else:
            can.add(int(x))
    for i, s in cac_qd(L):
        if s in can:
            print(L[i])


def qd_tim(a):
    t, _ = doc(QD)
    L = t.split('\n')
    k = a.tu_khoa.lower(); dem = 0
    for i, s in cac_qd(L):
        if k in L[i].lower():
            print(L[i][:a.cat]); dem += 1
            if dem >= a.max:
                print(f'… (dừng ở {a.max} mục, thêm --max)'); break
    if dem == 0:
        print('Không có QĐ nào chứa từ khoá này')


def qd_kiem(a):
    t, nl = doc(QD)
    L = t.split('\n')
    qs = cac_qd(L)
    so = [s for _, s in qs]
    trung = sorted({s for s in so if so.count(s) > 1})
    thieu = sorted(set(range(1, max(so) + 1)) - set(so))
    sai = [(so[i], so[i + 1]) for i in range(len(so) - 1) if so[i + 1] < so[i]]
    print(f'{len(so)} mục, lớn nhất {max(so)}; trùng {trung or "không"}; thiếu {thieu or "không"}; sai thứ tự {len(sai)} chỗ {sai[:6]}')
    if a.sua and sai:
        # chỉ xếp lại khối liền nhau các dòng QĐ ở cuối sổ (không đụng phần có tiêu đề ##)
        cuoi = qs[-1][0]; dau = cuoi
        while dau - 1 >= 0 and RE_QD.match(L[dau - 1]):
            dau -= 1
        khoi = L[dau:cuoi + 1]
        khoi2 = sorted(khoi, key=lambda l: int(RE_QD.match(l).group(1)))
        if khoi2 != khoi:
            L[dau:cuoi + 1] = khoi2
            ghi(QD, '\n'.join(L), nl)
            print(f'ĐÃ XẾP LẠI dòng {dau + 1}–{cuoi + 1} theo số (nội dung giữ nguyên byte từng dòng)')


# ---------- bảng mục D VIEC_CHO_ANH (một nơi gốc cho catalogue riêng chờ duyệt) ----------
def bang(a):
    t, nl = doc(VC)
    L = t.split('\n')
    h = next(i for i, l in enumerate(L) if l.startswith('## D.'))
    hdr = next(i for i in range(h, len(L)) if L[i].startswith('| #'))
    end = hdr + 2
    while end < len(L) and L[end].startswith('|'):
        end += 1
    tm = a.thu_muc.replace('work/', '').strip('/')
    cu = [i for i in range(hdr + 2, end) if len(L[i].split('|')) > 3 and L[i].split('|')[3].strip() == tm]
    if a.xoa:
        if not cu:
            sys.exit(f'Không có dòng thư mục {tm}')
        dong = L.pop(cu[0]); kq = 'XOÁ'
    elif cu:
        so = L[cu[0]].split('|')[1].strip()
        dong = f'| {so} | {a.tep} | {tm} | {a.hoi} |'; L[cu[0]] = dong; kq = 'THAY'
    else:
        so = [int(m.group(1)) for l in L[hdr + 2:end] for m in [re.match(r'^\| D(\d+) ', l)] if m]
        dong = f'| D{max(so, default=0) + 1} | {a.tep} | {tm} | {a.hoi} |'
        L.insert(end, dong); kq = 'THÊM'
    ghi(VC, '\n'.join(L), nl, a.thu)
    print(('THỬ ' if a.thu else '') + f'{kq} dòng mục D: {dong[:150]}')


# ---------- việc chờ anh ----------
def viec_cac_muc(L):
    return [(i, l) for i, l in enumerate(L) if l.startswith('## ')]


def viec(a):
    t, nl = doc(VC)
    L = t.split('\n')
    mucs = viec_cac_muc(L)
    try:
        i0 = next(i for i, l in mucs if l.startswith(f'## {a.muc}.'))
    except StopIteration:
        sys.exit(f'Không có mục "## {a.muc}." trong VIEC_CHO_ANH.md')
    i1 = next((i for i, _ in mucs if i > i0), len(L))
    so = [int(m.group(1)) for l in L for m in [re.match(r'^(\d+)[a-z]?\. ', l)] if m]
    n = max(so) + 1 if so else 1
    vt = i1
    while vt > i0 + 1 and L[vt - 1].strip() == '':
        vt -= 1
    moi = [f'{n}. ' + ' '.join(a.noi_dung.split())]
    L[vt:vt] = ([''] if L[vt - 1].strip() else []) + moi
    ghi(VC, '\n'.join(L), nl, a.thu)
    print(('THỬ ' if a.thu else '') + f'ĐÃ THÊM việc {n} vào mục {a.muc}: {moi[0][:150]}')


def viec_xem(a):
    t, _ = doc(VC)
    trong = not a.muc
    for l in t.split('\n'):
        if l.startswith('## '):
            trong = (not a.muc) or l.startswith(f'## {a.muc}.')
        if trong and (l.startswith('## ') or re.match(r'^\d+[a-z]?\. |^\| ', l)):
            print(l[:130])


def ban_giao(a):
    tag = datetime.now(timezone.utc).strftime('%Y%m%dT%H%MZ')
    p = K / 'claude' / f'BAN_GIAO_{tag}.md'
    s = f'# Bàn giao {tag} — phiên {a.phien}\n\n{a.noi_dung.strip()}\n'
    if len(s.encode()) > 2048:
        sys.exit(f'Bàn giao dài {len(s.encode())} byte > 2 KB — rút gọn')
    p.write_text(s, encoding='utf-8')
    print(f'ĐÃ GHI claude/{p.name} ({len(s.encode())} byte)')


def dong(a):
    py = sys.executable
    r = subprocess.run([py, '-B', '-X', 'utf8', str(K / 'claude' / 'khoa_viec.py'), 'nha', a.viec, a.phien, a.ghi_chu],
                       capture_output=True, text=True, cwd=K)
    print((r.stdout or r.stderr).strip().splitlines()[-1])
    if a.niem_phong:
        r = subprocess.run([py, '-B', '-X', 'utf8', str(K / 'tools' / 'niem_phong.py'), a.niem_phong],
                           capture_output=True, text=True, cwd=K)
        print('Niêm phong:', (r.stdout or r.stderr).strip()[-160:])
    r = subprocess.run([py, '-B', '-X', 'utf8', str(K / 'claude' / 'cat.py'), 'health'], capture_output=True, text=True, cwd=K)
    try:
        h = json.loads(r.stdout)
        ch = [c['file'] for c in h['controls']['changed']] if isinstance(h.get('controls'), dict) else '?'
        print(f"health: {h.get('result')} · changed {ch} · missing {h.get('missing_paths')}")
    except Exception:
        print('health: không đọc được kết quả —', (r.stdout or r.stderr)[-200:])


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest='lenh', required=True)
    p = sp.add_parser('qd'); p.add_argument('noi_dung'); p.add_argument('--phien', required=True); p.add_argument('--ngay'); p.add_argument('--thu', action='store_true'); p.set_defaults(f=qd_them)
    p = sp.add_parser('qd-xem'); p.add_argument('so', nargs='+'); p.set_defaults(f=qd_xem)
    p = sp.add_parser('qd-tim'); p.add_argument('tu_khoa'); p.add_argument('--max', type=int, default=10); p.add_argument('--cat', type=int, default=300); p.set_defaults(f=qd_tim)
    p = sp.add_parser('qd-kiem'); p.add_argument('--sua', action='store_true'); p.set_defaults(f=qd_kiem)
    p = sp.add_parser('bang'); p.add_argument('--thu-muc', required=True); p.add_argument('--tep', default=''); p.add_argument('--hoi', default='—'); p.add_argument('--xoa', action='store_true'); p.add_argument('--thu', action='store_true'); p.set_defaults(f=bang)
    p = sp.add_parser('viec'); p.add_argument('noi_dung'); p.add_argument('--muc', required=True); p.add_argument('--thu', action='store_true'); p.set_defaults(f=viec)
    p = sp.add_parser('viec-xem'); p.add_argument('--muc'); p.set_defaults(f=viec_xem)
    p = sp.add_parser('ban-giao'); p.add_argument('noi_dung'); p.add_argument('--phien', required=True); p.set_defaults(f=ban_giao)
    p = sp.add_parser('dong'); p.add_argument('--viec', required=True); p.add_argument('--phien', required=True); p.add_argument('--ghi-chu', required=True); p.add_argument('--niem-phong'); p.set_defaults(f=dong)
    a = ap.parse_args()
    a.f(a)


if __name__ == '__main__':
    main()
