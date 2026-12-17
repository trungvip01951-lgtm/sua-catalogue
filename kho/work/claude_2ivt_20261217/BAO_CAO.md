# PEROTAC — Cụm tăng áp biến tần 2IVT-MHI — 17/12/2026, phiên CLAUDE_20261217T0800Z

Lệnh anh (17/12): thêm mã bán hàng 2IVT-xxx cạnh MHI-xxxQ ở tr.1, bảng tr.2, tiêu đề đồ thị tr.3–4; bổ sung bản 1 pha 220–240 V (đuôi M) cho 2IVT-405M/803M/804M/1604M, thủy lực giống bản T; 1 bơm = MHI bơm đơn, 2 bơm = Q×2 cùng H.

Ứng viên (bản dựng 17/12 lần 2): PEROTAC 77fa032bf188, REDPUMP 3932fe71c617 (A4 ngang), AQUARIS 19a9a0c972de (A4 dọc) — `<HÃNG> - Cụm tăng áp biến tần 2IVT-MHI (UNG VIEN 01).pdf`, 4 trang mỗi bản.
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

## Lần 2 (17/12, anh: "cho a cả redpump và aquaris để cập nhật bản cũ")
- Thêm REDPUMP (build_hang.py, A4 ngang, cột tối trái, biểu đồ đỏ/xám nền xám trục H phải, bảng đầu tối sọc xám, logo lấy từ bản MHI đã duyệt) và AQUARIS (A4 dọc, Lato, dải cờ Ý, ô số liệu, bảng model theo cột kẻ ngang, biểu đồ mỗi đường một màu số khoanh tròn). Số 3 hãng giống nhau (DU_LIEU/MHI.xlsx 3 hãng cùng số 405/803/804/1604).
- Kho không có catalogue cụm 2IVT cũ của REDPUMP/AQUARIS (chỉ có "Bơm trục ngang MHI" đơn bơm + bảng IVT-MHI) → dựng mới, chưa ghi đè gì.
- Sửa chung cả 3 bản: lưu H 2 số lẻ (bảng in làm tròn 0,1) để đường trơn; 803/804 bước Q 2 m³/h; PEROTAC tr.2 đổi biểu đồ chọn bơm sang "1 pump running" để khác AQUARIS (bản 2 bơm) — cửa kiểm "khác giao diện" ĐẠT.
- AQUARIS: phông Lato làm chữ "-" đọc ra U+2010 (tìm "2IVT-405T" trong PDF không thấy) → sua_tounicode() đổi đích ToUnicode về "-"/dấu cách, chữ hiển thị không đổi.
- Kiểm: kiem_catalogue --bo3: mục 9 khác giao diện ĐẠT (trùng nét biểu đồ 0.39 / 0.15 / 0.13 < 0.6); PEROTAC ĐẠT 7·CTXM 2; REDPUMP ĐẠT 6·CHƯA ĐẠT 1 (mục 4 "gãy góc 41° đầu đường" ở đường 2IVT-405 2 bơm trên biểu đồ chọn bơm tr.2: đã phóng to xem, đường trơn — trục Q của REDPUMP tới 80 nên đoạn đầu dốc nhanh, bộ kiểm báo nhầm); AQUARIS ĐẠT 6·CHƯA ĐẠT 1 (mục 4: bộ kiểm không gán được tên đường kiểu số khoanh tròn nên so nhầm trang; chạy riêng mục 4 không kèm số liệu: hình dạng ĐẠT). kiem_so.py: 3/3 bản ĐẠT (8 mã ở tr.1–2, số bảng anh ở tr.2, 62 ô Q–H tr.3–4).
- Dựng lại cả 3: bash dung_tat_ca.sh <gốc kho> (AQ_TONG="527 312").

## Lần 3 — 17/12/2026 (QĐ 207, 208)
- Nhiệt độ chất lỏng "0–90 °C" → "0–100 °C" (anh Trung): 3 bản 2IVT-MHI tr.1 (PEROTAC 1 ô, REDPUMP 2 ô, AQUARIS 1 ô) dựng lại; so chữ và ảnh với bản trước: chỉ ô nhiệt độ đổi; kiem_so 3/3 ĐẠT (62 ô Q–H). Cùng lượt sửa 3 bản "Bơm trục ngang MHI" đã duyệt (work/claude_mhi_nhietdo_20261217) và DU_LIEU/MHI.xlsx THONG_TIN B8.
- Tên tệp bỏ "(UNG VIEN 01)" (QĐ 163/208); bản cũ chuyển vào archive_ungvien/.
