# AQUARIS 8SP95-5, 8SP95-12, 8SP95-16 — 3 catalogue riêng, mỗi mã 1 PDF 2 trang A4 (23/12/2026, QĐ 215)
Báo giá A Nam 23/12/2026; điểm làm việc từ bản giải trình tr.1–2 (số trang in 11–12). KHÔNG phải đơn Thu Liên. Mã: mk_xlsx.py, build.py. DU_LIEU không đổi. Chưa vào CATALOGUE DA DUYET.
| Mã | Qmax / Hmax / kW (báo giá = hãng tr.34) | Điểm làm việc | Bơm cho tại 100 m³/h | Kết quả |
|---|---|---|---|---|
| 8SP95-5 | 110 / 102 / 22 | 100 – 50 (A.1) | 56 m | ĐẠT, dư 6 m |
| 8SP95-12 | 110 / 246 / 55 | 100 – 140 (A.2) | 135 m | CHƯA ĐẠT, thiếu 5 m (3,6 %); đạt 140 m tại khoảng 97,3 m³/h |
| 8SP95-16 | 110 / 326 / 75 | 100 – 175 (A.3) | 179 m | ĐẠT, dư 4 m |

Bằng chứng từng thông số:
- 21/21 ô Q–H, kW, HP, chiều dài, họng 5 in, n ≈ 2850, Ø175, nhiệt độ, cát: khớp bản đã duyệt AQUARIS - Bơm giếng SP tr.2, 33, 34 và tờ rơi gốc tr.25–26 — ĐẠT.
- 3~ 380 V 50 Hz: báo giá + giải trình (hãng không ghi điện áp ở trang 8SP95) — ĐẠT theo báo giá; khác chuỗi chuẩn 380–415 V của kho nên kiem_catalogue mục 2 báo ✗.
- Trục bơm: hãng ghi AISI 316ss (tờ rơi: AISI 316 / 304ss), báo giá ghi EN 1.4057 (trùng câu chữ E-HSMT) — giữ 316ss, CHƯA THỂ XÁC MINH, chờ anh (đổi ở biến TRUC trong build.py).
- Hiệu suất ≥ 72 %, chạy biến tần, xuất xứ/nhập nguyên bộ, áo làm mát: giải trình đòi, hồ sơ hãng không có → không ghi, CHƯA ĐẠT, chờ giấy hãng.
- Đường: H = H0 − a·Q − b·(Q/110)^n khớp số hãng, đúng tại 0/100/110; kiem_catalogue lệch lớn nhất 0,7 / 0,9 / 1,7 % — ĐẠT. Không kéo đường qua điểm làm việc.
- Ảnh bơm 207 ppi (kho chỉ có ảnh 282×1812 px của bản đã duyệt) < 300 ppi trang bìa — CHƯA ĐẠT, chờ ảnh nét hơn.
- AI khác kiểm độc lập: 70/71 mục mỗi mã khớp, mục lệch là trục EN 1.4057 → đã trả về 316ss sau khi kiểm.

## 23/12/2026 15:24 — anh: "8SP95-12 sửa cho đúng yêu cầu của khách cho a"
- KHÔNG nâng số 8SP95-12 lên 140 m: cả tờ rơi gốc và bản đã duyệt ghi 135 m tại 100 m³/h, bên mời thầu đang chấm dựa vào đúng số này. Có đường đặc tính hoặc giấy hãng xác nhận thì sửa ngay.
- Đã làm: thư hỏi hãng (anh gửi); thay_the/AQUARIS - Bơm giếng 8SP95-14.pdf (63 kW, 157 m tại 100 m³/h, dư 17 m; số hãng tr.34; kiểm tự động 5/5 mục ĐẠT).
- Quét mọi mã AQUARIS trong DU_LIEU/SP.xlsx: không có mã nào ≤ 55 kW đạt 140 m tại 100 m³/h; thấp nhất là 63 kW (8SP95-14: 157 m; 8SP120-10: 143 m).

## 23/12/2026 15:28 — anh báo hãng nhận làm bơm đặt đúng yêu cầu, trục AISI 316 (QĐ 216)
- 8SP95-12 bản đặt hàng (mk_dat_hang.py → 8SP95-12_dat_hang.xlsx → build.py): ghi "MADE-TO-ORDER VERSION". Bản tiêu chuẩn 135 m chuyển vào ban_tieu_chuan/.
- 0 m³/h – 246 m: báo giá — ĐẠT. 100 – 140 m: lời anh (hãng xác nhận với anh) — ĐẠT theo lời anh, chưa có giấy hãng. 110 – 111 m: số bản tiêu chuẩn — CHƯA THỂ XÁC MINH cho bản đặt.
- Đường giữa 3 điểm là SUY RA theo 4.16 (H = 246 − 0,8842·Q − 37,734·(Q/110)^8,0159); mốc giữa không đưa vào bảng (4.19). 55 kW, 1971 mm, 12 tầng theo bản tiêu chuẩn, chờ hãng.
- Trục 3 bản giữ AISI 316ss — ĐẠT; báo giá còn ghi EN 1.4057, cần sửa.

## 23/12/2026 15:32 — anh trả lời 7 câu (QĐ 217): cả 3 bản là bản sản xuất theo đặt hàng
Khác bản tiêu chuẩn của hãng (để chốt đơn với hãng):
| Mục | Tiêu chuẩn | Catalogue này | Nguồn |
|---|---|---|---|
| Trục bơm, 3 mã | AISI 316ss | EN 1.4057 | báo giá + lời anh |
| 8SP95-12 tại 100 m³/h | 135 m | 140 m | lời anh, giải trình |
| 8SP95-12 tại 60/80/90/95 | 187/165/151/144 | 193/172/159/150 | SUY RA từ đường qua 3 điểm — NGOẠI LỆ DO ANH CHỌN |
| Hiệu suất tại 100 m³/h, 3 mã | không ghi | 76 % | lời anh |
| Biến tần, xuất xứ Italy nhập nguyên bộ, CO/CQ | không ghi | có | lời anh |
- Tính kiểm 76 %: công suất trục 20,1 / 50,2 / 64,2 kW so với động cơ 22 / 55 / 75 kW — hợp lý.
- Áo làm mát: không ghi theo lời anh; giải trình ghi "Bao gồm áo làm mát" cả 3 bơm.
- kiem_catalogue mục 1, 4, 5, 7, 8 ĐẠT cả 3; đọc lại chữ trong PDF 25/25 mục mỗi mã. 111 m tại 110 m³/h, 1971 mm của 8SP95-12: số tiêu chuẩn, CHƯA THỂ XÁC MINH cho bản đặt.
