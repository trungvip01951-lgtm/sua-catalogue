# Lỗi đã gặp — bài học để không lặp lại

Mỗi dòng là lỗi THẬT: anh Trung báo (A), thấy khi rà 13/10/2026 trên 62 bản đã duyệt (B — claude/PHUONG_AN_HOAN_THIEN_20261013.md mục 2), hoặc lỗi cách làm (C). Lỗi trên 62 bản đã duyệt KHÔNG sửa lại trừ khi anh ra lệnh (QĐ 147); chúng là bài học cho bản dựng mới.
Cột "Kiểm tự động" = số mục của tools/kiem_catalogue.py (đánh số như phương án 13/10): 1 chữ cấm + 50 Hz · 2 điện/pha · 3 bảng (Q tăng H giảm, dấu "–", thứ tự công suất, số model = số nhãn) · 4 đường (≤5%, điểm uốn, móc, ≤8 đường) · 5 chữ chồng, cỡ chữ · 6 ảnh (ppi, tràn mép, chồng 2 lần, 1 ảnh nhiều cỡ) · 7 tương phản · 8 tệp (A4, dung lượng, phông lặp, RGB, khoảng trống) · 9 khác giao diện 3 hãng · 10 mã kiểm khớp DANH SACH. "mắt" = chưa có phép kiểm tự động, phải nhìn PDF thật.
QTH = rules/QUY_TAC_HIEN_HANH.md; CTB = rules/CHUAN_TRINH_BAY.md; QĐ = rules/QUYET_DINH_ANH.md.

| # | Lỗi | Ví dụ (tệp / trang) | Quy tắc chặn | Kiểm tự động |
|---|---|---|---|---|
| A1 | Đường Q–H uốn gợn, ngoằn nghèo dù khớp số | AQUARIS SP 3SP1, 5SP15; SP V2 PEROTAC/REDPUMP bị anh trả lại (06/10) | QTH 4.2; CTB 2.2 (PCHIP, không điểm uốn) | 4 + mắt |
| A2 | 3 hãng cùng loại quá giống, chỉ đổi màu/logo | SP V2 ba hãng (06/10) | QTH 6; HO_SO_HANG (≥5/6 trục) | 9 |
| A3 | Ảnh còn chữ/logo/tem hãng khác | SP ba hãng chữ SUMOTO (06/10); CDX PEROTAC logo "THT maybomnuochcm.vn" (LOI_ANH_BAO 2); REDPUMP WC chữ "7.5KW/11KW" (QĐ 11); AQUARIS WC tem nắp động cơ (QĐ 114); ảnh SA tem đỏ (QĐ 129) | QTH 7; CTB 1.6 | mắt |
| A4 | Ô "–" nằm giữa dãy H | CM AQUARIS tr.3 (CM 40-125/1.1, /1.5, /2.2), tr.9; CM PEROTAC/REDPUMP tr.5, tr.10; 3M cả 3 hãng tr.4–5 (LOI_ANH_BAO 4) | QTH 4.7; CTB 3.2 | 3 |
| A5 | Vật liệu ghi sai | CM PEROTAC + AQUARIS trục "AISI 304" phải là 316 (LOI_ANH_BAO 3) | QTH 3 | mắt (đối chiếu DU_LIEU) |
| A6 | Bảng/đường có đoạn Q tăng mà H không giảm | nguồn 6SL25 Q 0→3 (03/10); CM 65-200 tại Q 54, CM 80-160/11 tại Q 90 (QĐ 93) | QTH 4.1 | 3, 4 |
| A7 | Đường công suất lớn chạm/cắt đường nhỏ hơn | CM 32-200/5.5 chạm /4 tại Q 24 (QĐ 67, 71); AQUARIS 4SA8/5 chạm 4SA8/6 (QĐ 92) | QTH 4.4 | 3 |
| A8 | Logo xấu/sai, đặt trong ô nền to khác màu | PEROTAC SP trang 6 mẫu (06/10) | QTH 5 | mắt |
| A9 | Kẻ bảng đậm/mờ không đều; nhãn đường chỉ ghi hậu tố (-30, -28) | SP6 mẫu V1 (06/10) | CTB 3.6, 2.6 | 5 + mắt |
| A10 | Ghi bảo hành | WC, SP, SS, SA nguồn; bìa SP AQUARIS "2 năm" (QĐ 34, 40) | QTH 5 | 1 |
| A11 | Ghi cân nặng | mọi catalogue trước 08/10 (QĐ 114); Root RL P/R còn "Weight … kg" (B11) | QTH 5 | 1 |
| A12 | Tên model sai | GB-9000S → GB-9500S (QĐ 90); CM 32-125/0.7 → /0.75 (QĐ 114) | QTH 2 | mắt (đối chiếu DU_LIEU) |
| A13 | Catalogue mới không có đường đặc tính; ảnh để nguyên nền kho/hộp/túi | PEROTAC 80WQX40-15-5.5 ứng viên 01b (13/10 09:26, QĐ 145) | QTH 6, 7 | mắt |
| A14 | Ảnh đại diện bị cắt xén, lẹm vào thân bơm | PEROTAC 80WQX40-15-5.5 ứng viên 02 (13/10 09:38, QĐ 146) | QTH 7; CTB 1.3, 1.8 | 6 + mắt |
| A15 | Bảng chỉ 3 mức Q (0/6/7) và đường gấp tại điểm thưa — anh: "chia nhiều mức như catalogue khác", "vẽ công mềm mại" | work/claude_ss150_20261023 ứng viên 01 (PEROTAC SS-150, 23/10/2026) | QTH 4.14–4.15; CTB 2.2, 3.7 (QĐ 158) | tools/ve_duong_cong.py nối spline bậc 3 chỉ khi không đổi dáng (PCHIP dự phòng); test_ve_duong_cong ca 13 |
| A16 | Khối điều kiện ghi "2850 poles": ve_duong_cong lấy số trong ô so_cuc dạng chữ ("PDF không ghi số cực (chỉ ghi n ≈ 2850 /min)") làm số cực | DU_LIEU/SS.xlsx THONG_TIN.so_cuc; SS-150 ứng viên 01 bản nháp | so_cuc/toc_do_vg_ph trong THONG_TIN phải là SỐ; chữ giải thích để ở cột nguồn | đã sửa 14/11: ve_duong_cong chỉ nhận số cực 2–12, tốc độ 300–3600 (ngoài khoảng: bỏ qua + cảnh báo); test_ve_duong_cong ca 15 |
| A17 | Ô H ngoài dải chạy của model để trống thay vì "–" | AQUARIS CM 32-250/7.5 + CM 40-160/4 ứng viên 01 (Q 6 / Q 39), 24/10/2026 | QTH 4.7; CTB 3.2 | tools/ve_duong_cong.py _o_h ghi "–"; test_ve_duong_cong ca 14 + kiểm "–" giữa dãy |
| A18 | Lớp chữ PDF lưu "-" thành U+2010, "·" thành U+2219 (tìm "32-250" ra 0) khi chèn phông Lato bằng insert_font rồi gộp phông | build_cm2.py ứng viên 01 bản nháp | sau subset_fonts sửa ToUnicode <2010>→<002D>, <2219>→<00B7> (xem work/claude_cm2_aquaris_20261024/build_cm2.py) | đọc lại get_text() tìm đúng tên model |
| B1 | Ảnh bơm + ống mờ, viền răng cưa, đế bị cắt, vệt trắng | PEROTAC WC tr.2; REDPUMP WC tr.1 | CTB 1.2, 1.3, 1.7 | 6 |
| B2 | Nền ảnh trang trí (nước bắn) mờ, vỡ hạt | REDPUMP WC tr.1 | CTB 1.1 | 6 + mắt |
| B3 | Ảnh còn phông xám, đế trưng bày, cuộn cáp | AQUARIS WC tr.1 | CTB 1.1 | mắt |
| B4 | Một ảnh dùng cho nhiều cỡ; ảnh lệch tông, không bóng, viền xanh mép trái | AQUARIS SP tr.1 (6"/8"/10"; 4"/5") | CTB 1.4, 1.5 | 6 |
| B5 | Hai hãng chỉ lật trái-phải, đổi màu | SP PEROTAC vs REDPUMP | HO_SO_HANG mục 3 | 9 |
| B6 | Biểu đồ hai hãng giống hệt; đường có móc gãy, gần thẳng | CDX PEROTAC vs REDPUMP tr.2; AQUARIS CDX tr.2 đường ② (CDX70/07) | CTB 2.2; HO_SO_HANG | 4, 9 |
| B7 | Ảnh/bản vẽ dưới 150 ppi | GB 3 hãng (83–89 ppi), CDLF PEROTAC (92), Root RL tr.1 P/R (85–91), CDX tr.1 + bản vẽ nổ (97–124), SA AQUARIS (136) | CTB 1.2 (≥ 200 ppi) | 6 |
| B8 | Khoảng trống lớn trên trang | REDPUMP CM tr.1, REDPUMP CDX tr.1, PEROTAC CM tr.1, AQUARIS/PEROTAC CDX tr.1, AQUARIS WC tr.1 | CTB 4.4 (≤ 10%) | 8 |
| B9 | Chữ quá nhỏ (dưới 6 pt) | SP PEROTAC ~8.000 ký tự, SP REDPUMP ~6.600, Root RL P/R ~900 (nhỏ nhất 4,5 pt) | CTB 4.1 | 5 |
| B10 | Thiếu "50 Hz" | FS/FC inox 3 hãng; Root RL P/R | CTB 4.6 | 1 |
| B11 | Còn khối lượng "Weight … kg" | Root RL PEROTAC, REDPUMP | QTH 5 | 1 |
| B12 | Ảnh đặt 2 lần chồng nhau, tràn mép | REDPUMP SP: ảnh 1732×1240 ở tr.1/10/16/19 | CTB 1, 5 | 6 |
| B13 | Tệp quá nặng (phông nhúng lặp, ảnh trùng) | SP AQUARIS 14,7 MB; SP REDPUMP 14,2 MB | CTB 5.1–5.2 | 8 |
| B14 | Khổ trang lẻ, khác nhau giữa các tệp | nhiều tệp trong 62 bản (rà 13/10 mục 1) | QTH 6 (chỉ A4) | 8 |
| B15 | DANH SACH.txt lặp dòng, còn mã kiểm cũ, nhắc thư mục _BAN CU đã xoá | CATALOGUE DA DUYET/DANH SACH.txt (30 dòng DWO lặp; đã dọn 13/10) | QTH 8.9 | 10 |
| B16 | Tách nền chỉ loang từ mép ảnh → còn nền trắng kẹt trong vòng cáp/khung tay cầm, lộ rõ khi đặt trên nền tối | REDPUMP SF (LOI_ANH_BAO 5, 14/10) | CTB 1.7 (soi nền tối/xám) | mắt + 6 |
| C1 | Mã dựng các nhóm để trong work/ bị xoá đợt dọn kho 12/10 (đánh giá sai là nháp) → lần sửa sau phải dựng lại từ PDF | toàn bộ nhóm đã dựng 07–09/10 | QTH 8.4, 8.12 (mã dựng ở templates/<nhóm>/; không dọn rules/, DU_LIEU/, KHO_ANH/, templates/) | — |
| C2 | Nhận ĐẠT chỉ vì số khớp / đường liên tục, không nhìn PDF thật | SP V2 (06/10) | CTB 8.6–8.7 | 4 + mắt |
| C3 | Nhiều phiên ghi trùng số quyết định (19, 20, 25, 26, 96–97, 111–115) | archive/claude/QUYET_DINH_ANH_20261006_PHIEN_CLAUDE.md (đã đánh số lại 13/10 thành rules/QUYET_DINH_ANH.md) | QTH 9.1 (đọc lại số cuối ngay trước khi ghi) | — |
| C4 | Quy tắc rải ở nhiều tệp, mâu thuẫn, lỗi thời (Desktop, python Codex, "chỉ catfix", DWO cũ, bảo hành) | rules/ và AGENTS/START_HERE trước 13/10 | QTH là tệp hiện hành duy nhất; QTH 9 | — |
| C5 | Quyết định của anh ghi rải ở claude/QUYET_DINH_ANH_<ngày>.md (15/10, 16/10, 23/10) không có số QĐ; QTH không được cập nhật sau QĐ 159–180; TRANG_THAI và VIEC_CHO_ANH không cập nhật từ 27/10; không ghi bàn giao từ 23/10 | rà soát 14/11/2026 (claude/RA_SOAT_20261114.html) | QTH 9.1–9.2; QTH 8.11 | — |
| C6 | Sửa DU_LIEU gốc TRƯỚC khi anh duyệt bản vá → DU_LIEU lệch bản đã duyệt | DU_LIEU/CM.xlsx hàng AQUARIS 3 mã (QĐ 165, 30/10) trong khi AQUARIS - Bơm trục ngang CM.pdf đã duyệt còn số cũ | sửa trên BẢN SAO trong thư mục việc; chỉ ghi DU_LIEU gốc sau khi anh duyệt (skill mục 2 bước 3, 8) | — |
| C7 | Đưa tệp rác kỹ thuật lên GitHub: 290 tệp state/.fuse_hidden*, __pycache__, ảnh xem tạm claude/_xem (67 phiên bản ảnh trong lịch sử), tệp khoá LibreOffice | rà soát 14/11/2026 | .gitignore ở gốc repo | `git status` trước khi commit |
| A19 | Khối điều kiện in "2 poles (≈ 2900 min⁻¹)" dù nguồn không có số cực / tốc độ (số mặc định của hồ sơ hãng) | REDPUMP TKP600/TKP800 (03/11) — phải dùng bản sao HO_SO_HANG để bỏ cụm này | QTH 3; CTB 2.8: ghi "KHÔNG GHI" vào so_cuc và toc_do_vg_ph | đã sửa 14/11 (test_ve_duong_cong ca 15); ô trống thì công cụ cảnh báo đang in số mặc định |
| A20 | REDPUMP: nhiều đường cùng kết thúc tại một điểm (cùng Qmax) → nhãn cuối đường đè nhau, công cụ báo "KHÔNG VỪA" | 6SP60 (03/11); WC 150WC/200WC 37–132 kW (13/11) | chia biểu đồ thành nhóm xen kẽ (không xếp các đường trùng điểm cuối vào một biểu đồ), ≤ 4 đường/biểu đồ khi các đường hội tụ | tools/ve_duong_cong.py mã thoát 3 |
| A21 | Ghi hiệu suất / thông số "cho đạt" khi nguồn cho số thấp hơn | 6SP60-8 tại 66 m³/h: đường η đã duyệt cho 69,2 % — không ghi 71 % (QĐ 169); dời điểm làm việc về 64 m³/h (QĐ 170) | QTH 4.11 | mắt (đối chiếu đường η nguồn) |
| A22 | kiem_catalogue báo sai ở catalogue riêng: QĐ 19 đếm nấc chỉ trong PDF (1 mã luôn thành nấc 1), "04 / 04" + chữ "V…" thành điện áp, chân trang dài bị coi là chữ thân, bản tiếng Việt anh yêu cầu bị tính lỗi | PEROTAC 200WC450-32-55 (16/10); REDPUMP WC 37–132 kW bản EN/VI (13/11) | — | đã sửa 14/11: nấc tính cả dải hãng trong DU_LIEU/WC.xlsx + ngoại lệ QĐ 179; cờ `--tieng-viet`; bỏ số trang và chân trang |
| A23 | Hình cắt từ trang nguồn bị lẹm mép (mất nửa chữ "D2", cắt sát đáy đế) vì dùng một khung cắt cho mọi trang trong khi vị trí hình mỗi trang lệch vài điểm | CDLF thêm dải 85–200, bản 1 (16/11) — AI nghiệm thu độc lập phát hiện | CTB 1.3 (không cắt/lẹm) | mắt: phóng 4 mép từng hình cắt trước khi chèn; nới khung rồi xoá phần thừa |
| A24 | Catalogue riêng SFM6-22-0.75F (14/12) lấy ảnh + vật liệu + ứng dụng của dòng SS (bơm nước thải) trong khi mã này thuộc dòng SF áp cao inox đã có catalogue (work/claude_sf_20261014). Nguyên nhân: chỉ tìm mã trong DU_LIEU/ và CATALOGUE DA DUYET, không tìm trong work/. Cách tránh: tìm mã (cả biến thể hoa/thường, vd "SFm") trong chữ của MỌI PDF của kho, kể cả work/, trước khi chọn dòng và ảnh. |
| A25 | Sổ ghi tay bị lệch: QĐ 195–200 chèn ngược thứ tự trong QUYET_DINH_ANH.md; danh sách catalogue chờ duyệt chép ở 2 nơi (TRANG_THAI mục 4 và VIEC_CHO_ANH mục D) nên VIEC thiếu WCD REDPUMP và WC AQUARIS 6 mã; LOI_DA_GAP.md sửa 14/12 mà chưa niêm phong lại | Phát hiện khi soát tối ưu token 16/12. Cách tránh: ghi sổ bằng `tools/ghi_so.py` (tự đánh số, một nơi gốc cho việc chờ duyệt, `dong --niem-phong`); `ghi_so.py qd-kiem` báo số trùng/thiếu/sai thứ tự |
| A26 | Xuất 3 bản 2IVT-MHI (17/12) tên "… (UNG VIEN 01).pdf" gửi anh tải về, trái QĐ 163 (anh nhắc lại thành QĐ 208). Nguyên nhân: chép mẫu dựng từ work/ cũ (claude_mhi2_20261014) còn hậu tố ứng viên; skill chưa nhắc quy tắc đặt tên | Cách tránh: đặt tên "HÃNG - Tên dòng.pdf" ngay trong tệp dựng; skill mục 7 đã thêm dòng nhắc |

Lỗi kỹ thuật thời catfix (phông, ảnh quét, đo vùng…): knowledge/LOI_VA_CACH_TRANH.md — chỉ tra khi dùng catfix.
