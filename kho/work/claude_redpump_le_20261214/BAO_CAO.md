# REDPUMP 4 catalogue riêng 1 trang A4 ngang (14/12/2026, phiên CLAUDE_20261214, QĐ 196)
Dựng: `python mk_xlsx.py <kho>` → CM/SFM/SSM/PR.xlsx; `tools/ve_duong_cong.py` → qh/<MÃ>_bieu_do.pdf, _bang.pdf; `python build.py <kho> . <MÃ> <tệp>`. Giao diện REDPUMP như CM 40-250/11 (QĐ 191). Bình 200 L: anh bảo không làm. Giá không đưa vào catalogue.

| Mã | Điểm làm việc (NGUỒN) | H max / Q max (NGUỒN) | Đường (SUY RA) | Bảng H theo Q |
|---|---|---|---|---|
| CM 40-200/7.5, 7.5 kW 3~ | 30 m³/h – 55 m | 60 m / 42 m³/h | H = 60 − 5·(Q/30)^1.8222, n theo dáng bản chuẩn REDPUMP CM 40-200/7.5; H(42) = 50.8 SUY RA | 0:60 6:59.7 12:59.1 18:58 24:56.7 30:55 36:53 42:50.8 |
| SFM6-22-0.75F, 0.75 kW 1~ | 10 – 10 | 25 / 12 (H = 0) | H = 25·(1 − (Q/12)^2.8018) | 0:25 2:24.8 4:23.8 6:21.4 8:17 10:10 12:0 |
| SSM-250F, 0.25 kW 1~ | 2 – 5 | 7 / 6 (H = 0) | H = 7·(1 − (Q/6)^1.1403) | 0:7 1:6.1 2:5 3:3.8 4:2.6 5:1.3 6:0 |
| PR2506, 100 W 1~ | 1.2 – 1.5 | 2.5 / 2.5 (H = 0) | H = 2.5·(1 − (Q/2.5)^1.2484), làm tròn 0.01 m | 0:2.5 0.5:2.16 1:1.7 1.2:1.5 1.5:1.18 2:0.61 2.5:0 |

- SUY RA khác: CM DN65/DN40, 2900 /min, vật liệu theo DU_LIEU/CM.xlsx + bản chính CM REDPUMP; SFM/SSM: 2850 /min, vật liệu, +50 °C, ứng dụng theo bản chính SS REDPUMP (anh: "loại ss"); SFM coi là 1 pha có phao (đuôi F như SSM…F). PR2506: không ghi tốc độ, vật liệu (nguồn không có); ứng dụng/đặc điểm theo ảnh anh gửi (có phao, đầu nối ống).
- Ảnh: CM b5925cb132f7 (349 ppi); SFM, SSM KHO_ANH/Bom_chim_nuoc_thai_SS/330209ae11be (ảnh SSM có phao, 301 ppi, đặt nhỏ 76 pt để đủ 300 ppi); PR anh_PR2506.jpg từ ảnh anh gửi 14/12 (602 ppi).
- Kiểm độc lập (AI khác, 14/12): 4 tệp ĐẠT số, đường, chữ, mâu thuẫn.
- Kiểm: ve_duong_cong ĐẠT 8/8 tệp; kiem_catalogue ĐẠT 8/8 (bỏ qua 2) cả 4 tệp (PR lần 1 CHƯA ĐẠT 2 điểm uốn do làm tròn 0.1 m → làm tròn 0.01 m).

## Bản 2 (14/12/2026, QĐ 197)
- PR2506, SFM6-22-0.75F, SSM-250F: thêm khung PUMP PROTECTION ở cột tối (phao báo cạn – chống chạy khô; rơ le nhiệt trong động cơ – ngắt khi quá nhiệt/quá tải) + 2 dòng MAIN DATA. Số không đổi.
- CM 40-200/7.5: đường và bảng bắt đầu Q 6 m³/h (59.7 m … 42 m³/h 50.8 m); MAIN DATA "Shut-off head 60 m (Q = 0)", Flow range 6 – 42, Head range 59.7 – 50.8.
- Kiểm: kiem_catalogue ĐẠT 8/8 (bỏ qua 2) cả 4 tệp; xem trang CM và SSM (claude/_xem/xem_3.png). Lần đầu khung bảo vệ chữ 8.5 pt + tương phản 4.04 → sửa 9 pt, nền DARK.

## Bản 3 SFM6-22-0.75F (14/12/2026, QĐ 198)
- Anh báo lấy nhầm ảnh SS. Mã thuộc dòng SF áp cao inox (REDPUMP - Bơm chìm nước thải SF áp cao.pdf, work/claude_sf_20261014, tr.1: SFm6-22-0.75F, Q max 12, H max 24.4). Thay ảnh (xref 96 + mặt nạ trong suốt → anh_SF_redpump.png, 463×932, 476 ppi), vật liệu, ứng dụng, +40 °C, cát 0.1 %, giải mã SF/M/6/22/0.75/F. Số Q–H giữ theo anh (H max 25). SSM-250F bản 3 = chữ giống hệt bản 2 (không gửi).
- Kiểm: kiem_catalogue ĐẠT 8/8 (bỏ qua 2); xem trang claude/_xem/xem_5.png.
