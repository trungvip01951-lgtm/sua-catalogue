# REDPUMP CM 40-200/5.5 — catalogue riêng 1 trang A4 ngang (19/12/2026, phiên CLAUDE_20261219, QĐ 209)
Dựng: `python mk_xlsx.py <kho>` → CM.xlsx; `tools/ve_duong_cong.py --du-lieu CM.xlsx --hang REDPUMP --kieu bieu_do --rong-pt 328 --cao-pt 250 --khong-tieu-de` và `--kieu bang --rong-pt 544 --khong-tieu-de` → qh/; `python build.py <kho> . CM "<tệp>"`. Giao diện như bản CM 40-200/7.5 (work/claude_redpump_le_20261214, QĐ 196–197). Giá 8.500.000 đ chưa VAT KHÔNG đưa vào catalogue (QUY_TAC 4.16).

| Mục | Giá trị | Nguồn |
|---|---|---|
| Điểm làm việc 1 | 45 m³/h – 25 m (dự án Olympic), đánh dấu đỏ | NGUỒN lời anh + ảnh 19/12 |
| Điểm làm việc 2 | 20 m³/h – 50 m | NGUỒN lời anh 19/12 |
| Đường | H = 54.58 − 0.004655·Q^2.3004; n theo dáng bản chuẩn REDPUMP CM 40-200/5.5 (DU_LIEU/CM.xlsx) | SUY RA |
| Shut-off head | 54.6 m (Q = 0) | SUY RA |
| Bảng H theo Q | 6:54.3 12:53.2 18:51 20:50 24:47.6 30:42.9 36:36.9 42:29.3 45:25 48:20.3 | SUY RA trừ 2 điểm anh cho |

- LỆCH so với số hãng (DU_LIEU/CM.xlsx, REDPUMP CM 40-200/5.5: 0:46 18:43.8 24:41.3 27:40.1 36:35 42:30): tại 20 m³/h hãng ≈ 43.0 m (anh cần 50 m, H max hãng chỉ 46 m); 45 m³/h ngoài dải hãng (Q max 42 m³/h, 30 m). Theo QUY_TAC 4.16 số anh thắng trong catalogue riêng. Phương án đúng số hãng: CM 40-200/7.5 (REDPUMP DU_LIEU: 20 m³/h ≈ 52.9 m, 45 m³/h ≈ 38.8 m) đạt cả 2 điểm.
- Kiểm: ve_duong_cong ĐẠT 2/2; kiem_catalogue ĐẠT 8/8 (bỏ qua 2); xem trang + vùng biểu đồ (nhãn điểm 1 lần đầu đè vạch đứt 20 m³/h → đổi nhãn 2 dòng).

## Anh trả lời 19/12/2026 (QĐ 210)
- "Giữ /5.5": dùng bản 1 như đã gửi; không làm bản /7.5.
