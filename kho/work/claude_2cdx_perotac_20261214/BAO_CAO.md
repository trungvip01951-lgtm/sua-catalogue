# PEROTAC 2CDX200/50 5.5 kW — catalogue riêng 1 trang A4 ngang (14/12/2026, QĐ 199)
Dựng: `python mk_xlsx.py <kho> 2CDX.xlsx`; tools/ve_duong_cong.py → qh/bieu_do.pdf, qh/bang.pdf; `python build.py <kho> . <tệp>`.
| Q m³/h | 3.6 | 4.8 | 7.2 | 9 | 10.8 | 12.6 | 14.4 | 16 |
|---|---|---|---|---|---|---|---|---|
| H m | 71.5 NGUỒN (= H max anh) | 70.1 | 67 | 64.3 | 61.2 | 57.5 | 53.6 SUY RA | 49.8 SUY RA (Q max anh) |
- NGUỒN: DU_LIEU/2CDX.xlsx PEROTAC 2CDX200/50 (bản chuẩn 3.7 kW). Lời anh thắng: 5.5 kW / 7.5 HP (HP SUY RA = 5.5/0.7457 ≈ 7.4 → 7.5 theo bậc chuẩn), Q max 16. 14.4 / 16 SUY RA: đa thức bậc 2 khớp 6 điểm nguồn (lệch ≤ 0.09 m).
- Bỏ: dòng điện (8.7 A là của 3.7 kW), model 1 pha, câu tụ điện/1 pha/DNA của bản chuẩn. Họng G1½ / 1" theo DU_LIEU.
- Chữ (điều kiện, vật liệu, ứng dụng, TECHNICAL DATA): lấy bằng mã từ PEROTAC - Bơm trục ngang 2CDX.pdf tr.1. Ảnh KHO_ANH/Bom_truc_ngang_2CDX/da662f95a131.jpeg (486×314, "CẦN THAY KHI CÓ DỊP") đặt 116 pt = 302 ppi nên ảnh nhỏ; logo f05538b98e09.
- Kiểm: ve_duong_cong ĐẠT 2/2; kiem_catalogue ĐẠT 8/8 (bỏ qua 2); xem trang claude/_xem/xem_7.png.

## Bản 2 (QĐ 200)
- Họng hút / xả theo anh 49 / 34 mm → ghi 1½" / 1" (Ø 49 / 34 mm). kiem_catalogue ĐẠT 8/8.
