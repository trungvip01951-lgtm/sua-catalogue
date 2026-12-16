# -*- coding: utf-8 -*-
"""Kiểm tools/dung_trang.py: dựng 3 catalogue bằng mã cũ (work/) và bằng mẫu dùng bộ chung (templates/catalogue/MAU_DUNG_TRANG),
so từng trang (điểm ảnh 110 dpi + chữ). Chạy: python tools/test_dung_trang.py — phải 3/3 GIỐNG. Ghi ra thư mục tạm, không ghi vào kho."""
import subprocess, sys, tempfile
from pathlib import Path
import pymupdf
K = Path(__file__).resolve().parents[1]; W = K / 'work'; M = K / 'templates/catalogue/MAU_DUNG_TRANG'; T = Path(tempfile.mkdtemp())
CA = [('2CDX PEROTAC', W / 'claude_2cdx_perotac_20261214/build.py', M / 'perotac_1trang_2cdx.py', W / 'claude_2cdx_perotac_20261214'),
      ('CM REDPUMP', W / 'claude_cm_redpump_20261123/build_cm.py', M / 'redpump_1trang_cm_diem_lam_viec.py', W / 'claude_cm_redpump_20261123'),
      ('WC AQUARIS', W / 'claude_wc200_aquaris_20261204/build.py', M / 'aquaris_va_trang_wc.py', W / 'claude_wc200_aquaris_20261204/WC200A.xlsx')]
dat = 0
for ten, cu, moi, arg in CA:
    a, b = T / 'cu.pdf', T / 'moi.pdf'
    for s, o in [(cu, a), (moi, b)]:
        r = subprocess.run([sys.executable, '-B', '-X', 'utf8', str(s), str(K), str(arg), str(o)], capture_output=True, text=True)
        assert r.returncode == 0, (s.name, r.stderr[-500:])
    da, db = pymupdf.open(a), pymupdf.open(b)
    ok = len(da) == len(db) and all(x.get_pixmap(dpi=110).samples == y.get_pixmap(dpi=110).samples and x.get_text() == y.get_text() for x, y in zip(da, db))
    print(('GIỐNG ' if ok else 'KHÁC ') + ten); dat += ok
print(f'TỔNG KẾT: {dat}/{len(CA)} GIỐNG'); sys.exit(0 if dat == len(CA) else 1)
