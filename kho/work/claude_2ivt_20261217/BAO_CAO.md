# PEROTAC — Cụm tăng áp biến tần 2IVT-MHI — 17/12/2026, phiên CLAUDE_20261217T0800Z

Lệnh anh (17/12): thêm mã bán hàng 2IVT-xxx cạnh MHI-xxxQ ở tr.1, bảng tr.2, tiêu đề đồ thị tr.3–4; bổ sung bản 1 pha 220–240 V (đuôi M) cho 2IVT-405M/803M/804M/1604M, thủy lực giống bản T; 1 bơm = MHI bơm đơn, 2 bơm = Q×2 cùng H.

Ứng viên: `PEROTAC - Cụm tăng áp biến tần 2IVT-MHI (UNG VIEN 01).pdf` — sha256 15c4904563b4, 4 trang A4 ngang.
- Tệp gốc anh nêu ("CATALOGUE DA DUYET/PEROTAC/PEROTAC - Cụm tăng áp biến tần 2IVT-MHI.pdf", 4 trang) KHÔNG có trong kho Git và Drive → dựng lại theo mẫu MHI-Q ứng viên 07 (build_mhiq.py), số liệu từ bản MHI đã duyệt.
- Mã: 8 mã đúng bảng giá tối thiểu v8 (Drive 18YaOPPt6XcZaxp2eu2Ij3AamcMli99Rx, sheet "Tăng áp biến tần IVT"): 2IVT-405/803/804/1604 T và M.
- tr.1 bảng MODEL RANGE (T, M, MHI-xxxQ); tr.2 bảng TECHNICAL DATA 8 hàng "2IVT-xxxT (MHI-xxxQ)" + biểu đồ chọn bơm 2 bơm + khóa mã; tr.3–4 đường 1 bơm/2 bơm, tiêu đề "2IVT-xxxT · 2IVT-xxxM (MHI-xxxQ)", bảng Q–H.

## Số suy ra
- Đường 1 bơm: lấy mẫu đường bezier MHI-405/803/804/1604 trong PEROTAC - Bơm trục ngang MHI.pdf tr.2 (đã duyệt), dịch 0,05–0,08 m để H(0)=Hmax; định mức đúng DU_LIEU/MHI.xlsx (405 4/38, 803 6/23, 804 6/30, 1604 16/27). Số: 2IVT-MHI.xlsx (tao_du_lieu.py).
- Áp cài đặt theo sheet IVT_MHI (405 4.0, 803 2.4, 804 3.0, 1604 3.0). DN theo MHI.
- Đối chiếu bảng anh gửi (kW, Qmax 1/2 bơm, Hmax, bar, DN): 8/8 hàng khớp, không lệch.

## Kiểm
- kiem_catalogue.py: ĐẠT 6 · CHƯA ĐẠT 0 · CHƯA THỂ XÁC MINH 2 (mục 2, 3: công cụ không đọc kiểu bảng 2 hàng 1 bơm/2 bơm, như MHI-Q UV07) · BỎ QUA 2.
- Kiểm bằng script: tr.2 8/8 hàng khớp bảng anh; bảng Q–H tr.3–4 80/80 ô khớp 2IVT-MHI.xlsx; mã 2IVT có ở cả 4 trang.
- Ảnh đại diện dùng img/MHI-Q_PEROTAC_v4.jpg (chưa vào KHO_ANH, vẫn chờ anh duyệt như UV07). Câu tính năng suy từ ảnh giữ như UV07.

Dựng lại: python tao_du_lieu.py <kho> <thư mục>; ve_duong_cong.py (chart_<mã>.pdf 380×300, chart_tong.pdf 470×280, --khong-tieu-de); python build_2ivt.py <kho> <thư mục> <tệp ra>.
