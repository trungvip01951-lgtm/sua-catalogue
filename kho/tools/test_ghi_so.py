# -*- coding: utf-8 -*-
"""Kiểm thử tools/ghi_so.py trên BẢN SAO sổ (không đụng sổ thật). Chạy: python tools/test_ghi_so.py"""
import os, re, shutil, subprocess, sys, tempfile
from pathlib import Path
K = Path(__file__).resolve().parents[1]
T = Path(tempfile.mkdtemp())
for r in ['rules/QUYET_DINH_ANH.md', 'claude/VIEC_CHO_ANH.md', 'claude/TRANG_THAI_CLAUDE.md']:
    (T / r).parent.mkdir(parents=True, exist_ok=True); shutil.copy(K / r, T / r)
env = dict(os.environ, GHI_SO_KHO=str(T))
def chay(*a):
    r = subprocess.run([sys.executable, '-B', '-X', 'utf8', str(K / 'tools/ghi_so.py'), *a], capture_output=True, text=True, env=env)
    assert r.returncode == 0, r.stderr; return r.stdout
dat = 0
def ok(dk, ten):
    global dat
    print(('ĐẠT ' if dk else 'HỎNG ') + ten); dat += bool(dk)
    if not dk: sys.exit(1)
qd = (T / 'rules/QUYET_DINH_ANH.md')
truoc = qd.read_bytes()
nmax = max(int(m) for m in re.findall(r'^(\d+)\. \[', truoc.decode(), re.M))
o = chay('qd', 'thử "xyzkhoa"', '--phien', 'TEST', '--ngay', '01/01/2027')
ok(f'QĐ {nmax+1}' in o, 'qd: số = lớn nhất + 1')
sau = qd.read_bytes().decode()
ok(sau.index(f'{nmax+1}. [mới] 01/01/2027') < sau.index('## Bảng đối chiếu'), 'qd: chèn trước bảng đối chiếu')
ok(len(qd.read_bytes()) - len(truoc) < 200 and qd.read_bytes().startswith(truoc[:5000]), 'qd: chỉ thêm 1 dòng, phần đầu giữ nguyên byte')
ok(('\r\n' in truoc.decode()) == ('\r\n' in sau), 'qd: giữ kiểu xuống dòng')
o = chay('qd-xem', str(nmax+1)); ok('xyzkhoa' in o and o.count('\n') == 1, 'qd-xem: in đúng 1 mục')
o = chay('qd-tim', 'xyzkhoa'); ok(f'{nmax+1}.' in o, 'qd-tim')
chay('qd-kiem', '--sua'); o = chay('qd-kiem'); ok('sai thứ tự 0 chỗ' in o, 'qd-kiem --sua: hết sai thứ tự')
ok(sorted(sau.split('\n')) == sorted(qd.read_bytes().decode().split('\n')), 'qd-kiem --sua: không mất/thêm dòng')
vc = T / 'claude/VIEC_CHO_ANH.md'; n0 = vc.read_text().count('\n')
o = chay('bang', '--thu-muc', 'work/claude_test_20270101/', '--tep', 'T.pdf', '--hoi', 'duyệt'); ok('THÊM' in o, 'bang: thêm dòng')
o = chay('bang', '--thu-muc', 'claude_test_20270101', '--tep', 'T 2.pdf', '--hoi', 'x'); ok('THAY' in o and vc.read_text().count('claude_test_20270101') == 1, 'bang: thay đúng dòng cũ')
o = chay('bang', '--thu-muc', 'claude_test_20270101', '--xoa'); ok('XOÁ' in o and vc.read_text().count('\n') == n0, 'bang --xoa')
o = chay('viec', '--muc', 'E', 'việc thử'); ok('vào mục E' in o and 'việc thử' in vc.read_text(), 'viec: thêm mục')
print(f'TỔNG KẾT: {dat}/{dat} ĐẠT'); shutil.rmtree(T)
