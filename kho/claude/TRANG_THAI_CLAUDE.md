# Trạng thái ngắn cho AI — cập nhật 16/12/2026

Mốc đọc nhanh đầu phiên, không phải sổ tiến độ. Thẩm quyền: rules/, tệp thật, sổ TIEN DO.md gốc. Giữ tệp ≤ 6 KB; mỗi phiên GHI ĐÈ mục 4 (không nối thêm dòng). Bản cũ: archive/claude/TRANG_THAI_CLAUDE_20261114_cu.md, …_20261013_cu.md (chỉ tra theo từ khoá).

## 1. Đầu phiên

- Đọc: rules/QUY_TAC_HIEN_HANH.md → rules/HO_SO_HANG.md → rules/CHUAN_TRINH_BAY.md → tệp này. Khi cần: rules/QUYET_DINH_ANH.md (nhật ký, số QĐ — nơi DUY NHẤT ghi quyết định), rules/LOI_DA_GAP.md, claude/VIEC_CHO_ANH.md, claude/LOI_ANH_BAO.md.
- Đám mây (từ 23/10, QĐ 183): kho ở GitHub riêng tư trungvip01951-lgtm/sua-catalogue, thư mục kho/; xem CLAUDE.md ở gốc repo. Hook .claude/hooks/session-start.sh tự cài tesseract + qpdf, nối `$HOME/mnt/Sửa catalogue` → kho/, cài thư viện. Làm xong phải commit + push; máy anh `git pull` trước khi làm. Giữ `.gitattributes` `* -text`. Tệp rác không đưa lên: xem .gitignore.
- Python: `$HOME/cfenv/bin/python -B -X utf8`, chạy tại kho/. Lệnh dự án: `claude/cat.py health|status|context|claim…` ("changed" phải rỗng; "missing_paths: python" là lỗi sẵn có, bỏ qua). `bash claude/dau_phien.sh test` (43/43) CHỈ bắt buộc khi dùng catfix.
- Tra một mã ở mọi nơi gốc (DU_LIEU, bản đã duyệt + trang, ảnh, work/, QĐ): `python tools/tra_ma.py "<mã>" [--hang H] [--qh]` — không tự mở Excel/PDF/DANH_MUC.csv.
- Ghi sổ: `python tools/ghi_so.py qd|qd-xem|qd-tim|bang|viec|viec-xem|ban-giao|dong` — không đọc cả QUYET_DINH_ANH.md.
- Khoá việc: `claude/khoa_viec.py xem` → `nhan <VIỆC> <PHIÊN> "<phạm vi>"` → `nha <VIỆC> <PHIÊN> "<ghi chú>"` (đủ 3 tham số).
- Mỗi lệnh shell ≤ 170 giây. Sổ TIEN DO.md và state/CURRENT_CHECKPOINT.md: chỉ grep theo từ khoá.
- Xem PDF: `python tools/xem_trang.py <pdf…> [--trang n]` → 1 ảnh ghép claude/_xem/xem_1.png (3 hãng cùng ảnh); soi vùng: `--vung x0,y0,x1,y1` (250 dpi). Thư mục _xem không lên GitHub. Nháp: `$HOME/claude_work/<việc>` (ngoài kho, mất khi máy đám mây bị thu hồi — chép mã dựng + xlsx vào work/<việc>/ trước khi commit).

## 2. Nơi gốc dữ liệu

| Gì | Ở đâu |
|---|---|
| Quy tắc, hồ sơ hãng, chuẩn trình bày, nhật ký quyết định, lỗi đã gặp | rules/ |
| Số liệu từng nhóm (một nguồn cho bảng + đường) | DU_LIEU/<nhóm>.xlsx (đọc DU_LIEU/README.md) |
| Ảnh tách từ bản đã duyệt | KHO_ANH/<nhóm>/<mã băm>.<đuôi> + KHO_ANH/DANH_MUC.csv |
| 62 PDF anh đã duyệt | CATALOG SUA/CATALOGUE DA DUYET/<HÃNG>/ + DANH SACH.txt (mã kiểm khớp 62/62, đo 16/11) |
| Catalogue riêng theo báo giá (mã dựng, xlsx, báo cáo, PDF) | work/claude_<việc>_<ngày>/ |
| Bản chính 25 catalogue gốc / nguồn bất biến | CATALOG SUA/BẢN MỚI 03-10-2026 (ChatGPT)/ ; BẢN MỚI 01-10-2026, NGUON BO SUNG … |
| Công cụ | tools/ (ve_duong_cong.py, kiem_catalogue.py, nhan_ban_chinh.py, niem_phong.py; từ 16/12: ghi_so.py, tra_ma.py, dung_trang.py, xem_trang.py) |
| Skill dự án | claude/skill/sua-catalogue/SKILL.md (+ .zip để tải lên tài khoản) |

## 3. Trạng thái

- Claude là người điều phối (QĐ 1). 62 PDF đã duyệt: AQUARIS 20, PEROTAC 21, REDPUMP 21 — không làm lại (QĐ 147).
- Từ 13/10 việc chính là CATALOGUE RIÊNG theo báo giá (QTH 4.16–4.18): mỗi việc một thư mục work/, PDF đặt tên "HÃNG - Tên … <số bản>.pdf" (QĐ 163). Chưa bản nào trong số này vào CATALOGUE DA DUYET.
- Rà soát toàn dự án 14/11 (QĐ 184): kết quả + đề xuất chờ anh duyệt ở claude/RA_SOAT_20261114.html.
- DU_LIEU/CM.xlsx hàng AQUARIS 3 mã (CM 32-160/3, CM 40-250/11, CM 65-200/22) đang mang số báo giá (QĐ 165) trong khi bản AQUARIS CM đã duyệt còn số cũ — chờ anh duyệt bản vá "AQUARIS - Bơm trục ngang CM 1.pdf" (khoá CM_AQUARIS_BG đang giữ). Bản cũ: history/DU_LIEU_CM_truoc_QD165_20261030.xlsx.
- Lỗi công cụ đã biết: xem claude/RA_SOAT_20261114.html mục công cụ.

## 4. Đang ở đâu (16/12/2026, phiên CLAUDE_20261216)

- Danh sách catalogue riêng chờ anh duyệt + câu hỏi còn mở: CHỈ ở claude/VIEC_CHO_ANH.md mục D (bảng) và E — xem nhanh `python tools/ghi_so.py viec-xem --muc D`. Tệp này không chép lại bảng đó (trước 16/12 chép ở đây, hai nơi lệch nhau).
- Đã nhận bản chính sau 14/11: CDLF thêm dải 65–200 (QĐ 187–189), WC chuẩn thêm 200WC350-22-37 (QĐ 190). Đã xong trước đó: REDPUMP 6SP30 (QĐ 157); đánh giá V250/V450F/V750 so với SS (work/claude_v_ss_20261103/DANH_GIA.md).
- 16/12 (QĐ 201): thêm tools/ghi_so.py, tools/tra_ma.py, tools/dung_trang.py (+ templates/catalogue/MAU_DUNG_TRANG/), tools/xem_trang.py; gộp QĐ chung 184–200 vào quy tắc; kiểm độc lập theo bậc.
- Mẫu mã dựng nên chép khi làm việc mới: templates/catalogue/MAU_DUNG_TRANG/ (PEROTAC 1 trang, REDPUMP 1 trang có điểm làm việc, AQUARIS vá trang). Nhiều trang, 2 thứ tiếng: work/claude_wc_redpump_20261113/build_wcl.py (chưa chuyển sang bộ chung).

## 5. Giữ kho gọn

- Không xoá tệp có nội dung: tệp bỏ thì mv sang archive/ và ghi archive/DA_CHUYEN_<ngày>.csv. Không bao giờ dọn rules/, DU_LIEU/, KHO_ANH/, templates/, CATALOG SUA/.
- Cuối phiên: `ghi_so.py bang`/`viec` cho việc chờ anh, `ghi_so.py ban-giao` (≤ 2 KB), `ghi_so.py dong` (nhả khoá + niêm phong + health); sửa mục 4 tệp này chỉ khi trạng thái chung đổi; commit + push.
