---
name: sua-catalogue
description: Dùng cho MỌI việc dự án Sửa catalogue bơm công ty Trung Kiên (PEROTAC, REDPUMP, AQUARIS) - nhận lệnh mẫu 6 ô, sửa/tạo catalogue theo hồ sơ hãng, vẽ đường Q-H, kiểm tự động, nghiệm thu, nhận bản chính, ghi quyết định.
---

# Sửa catalogue — skill dự án (bản 2026.12.17, QĐ 202)

Skill này chỉ giữ CÁCH LÀM và lệnh. Quy tắc nội dung (số liệu, đường, bảng, chữ, ảnh, tệp, chữ cấm) ở `rules/` — không chép lại ở đây; tệp thật trong kho thắng skill khi lệch. Trả lời tiếng Việt, ngắn, kết luận trước; chữ tiếng Anh phải dịch. Không đoán số: thiếu thì ghi CHƯA THỂ XÁC MINH và hỏi. Duyệt cuối là của anh Trung.

**Quy tắc cứng (QĐ 202):** thấy chỗ không phù hợp hoặc đi ngược mục đích yêu cầu của anh thì, trong phạm vi việc, tự sửa và cải tiến kho (quy tắc, công cụ, mẫu, quy trình), ghi sổ, báo gọn ở báo cáo cuối; không bịa thông số hãng, không đổi số liệu gốc khi không có nguồn.

## 0. Kho, đầu phiên

Kho: GitHub riêng tư `trungvip01951-lgtm/sua-catalogue`, thư mục `kho/` (phiên đám mây đọc `CLAUDE.md` gốc repo; làm xong commit + push). Máy anh: `D:\ChatGPT\Sửa catalogue` (mount `$HOME/mnt/Sửa catalogue`). Lệnh chạy tại `kho/`, Python `$HOME/cfenv/bin/python -B -X utf8` (thiếu thì `bash claude/dau_phien.sh env`).

Đọc đầu phiên, theo thứ tự: `rules/QUY_TAC_HIEN_HANH.md` → `rules/HO_SO_HANG.md` → `rules/CHUAN_TRINH_BAY.md` → `claude/TRANG_THAI_CLAUDE.md`. KHÔNG đọc cả các sổ lớn — tra bằng lệnh:
- Một mã ở mọi nơi gốc (DU_LIEU, catalogue đã duyệt + trang, ảnh KHO_ANH, work/, QĐ): `python tools/tra_ma.py "<mã>" [--hang H] [--qh]`
- Quyết định của anh: `python tools/ghi_so.py qd-xem <số>` / `qd-tim "<từ khoá>"`
- Việc chờ anh: `python tools/ghi_so.py viec-xem [--muc D]`
- Lỗi đã gặp: `grep -n "<từ khoá nhóm>" rules/LOI_DA_GAP.md`; sổ `TIEN DO.md`, `state/CURRENT_CHECKPOINT.md`: chỉ grep.

## 1. Nhận lệnh — mẫu 6 ô

```
1. Việc: Tạo mới | Sửa | Đổi ảnh
2. Dòng bơm: (vd CM, SP 4 inch, WC)
3. Hãng: PEROTAC | REDPUMP | AQUARIS | Cả 3
4. Sửa gì: (model — thông số — cũ → mới; hoặc trang số …)
5. Tệp đính kèm: (catalogue nhà cung cấp, ảnh — ghi model cho từng ảnh)
6. Ghi chú:
```
Lệnh ngắn vẫn được ("Sửa CM PEROTAC: CM 32-160/2.2 cột áp tại 9 m³/h 28.5 → 29.5", "Duyệt …", "Trả lại …: …"). Thiếu ô nào hỏi đúng ô đó MỘT lần, lựa chọn đánh số. Lệnh trái quy tắc đã chốt: nêu điều + số QĐ, hỏi lại một lần. Báo giá + "làm catalogue con này" = catalogue riêng (QUY_TAC_HIEN_HANH 4.16–4.18).

## 2. Quy trình — chép danh sách ra và đánh dấu

- [ ] 1. Đọc lệnh và 4 tệp đầu phiên; `tra_ma.py` cho từng mã trong lệnh; grep LOI_DA_GAP theo nhóm.
- [ ] 2. Khoá: `python claude/khoa_viec.py xem` → `nhan <VIỆC> <PHIÊN> "<phạm vi>"`. Việc bên khác giữ: không đụng.
- [ ] 3. Thư mục việc `work/claude_<việc>_<ngày>/`: `mk_xlsx.py` (số lấy bằng mã từ DU_LIEU / lời anh, ghi NGUỒN; nguồn thiếu số thì để trống + báo anh, SUY RA chỉ khi anh chọn rõ cho bản đó — QUY_TAC 4.19, QĐ 212), `build.py` chép từ mẫu gần nhất ở `templates/catalogue/MAU_DUNG_TRANG/` (dùng `tools/dung_trang.py`, không chép lại khối phông/chữ/tiêu đề/ảnh/điểm làm việc/lưu), `BAO_CAO.md`. KHÔNG ghi `DU_LIEU/` gốc trước khi anh duyệt.
- [ ] 4. Dựng (mục 3) hoặc vá (mục 4).
- [ ] 5. Kiểm tự động (mục 5) → sửa → kiểm lại; một cách hỏng 2 lần thì đổi cách.
- [ ] 6. Nhìn PDF: `python tools/xem_trang.py <pdf AQ> <pdf PE> <pdf RE> [--trang n]` → MỘT ảnh ghép `claude/_xem/xem_1.png`; chỉ phóng vùng vừa sửa hoặc vùng công cụ báo: `--vung x0,y0,x1,y1`. Kiểm độc lập theo bậc (QUY_TAC_HIEN_HANH 8.6): ≤ 2 trang = tự kiểm đủ; ≥ 3 trang, ảnh đại diện mới, hoặc trước khi vào CATALOGUE DA DUYET = AI khác kiểm. Phiếu QA (CHUAN_TRINH_BAY 8.7) có mục riêng **KHÁC GIAO DIỆN GIỮA CÁC HÃNG**, **ĐƯỜNG CONG ĐỀU** (có ảnh đại diện mới thêm **ẢNH KHÔNG LẸM**); bốn kết quả riêng: kiểm số, hình thức, bảo toàn, kiểm tự động — mỗi yêu cầu ĐẠT / CHƯA ĐẠT / CHƯA THỂ XÁC MINH. Kèm bằng chứng TỪNG thông số: giá trị → nguồn (tệp/trang/dòng) → ĐẠT / CHƯA ĐẠT; chưa đủ bằng chứng thì không báo xong (QUY_TAC 8.15, QĐ 213).
- [ ] 7. Gửi theo mẫu trả lời (CHUAN_TRINH_BAY mục 7); chờ "Duyệt".
- [ ] 8. Duyệt → `nhan_ban_chinh.py` (mục 8); khi đó mới cập nhật `DU_LIEU/` gốc và lưu mã dựng.
- [ ] 9. Ghi sổ bằng `tools/ghi_so.py` (không mở cả tệp sổ): `qd "<nguyên văn + điều phối hiểu>" --phien P`; `bang --thu-muc <work/…> --tep "<tệp (ngày, QĐ)>" --hoi "<còn hỏi>"` (anh duyệt xong: `--xoa`); `viec --muc E "<việc chờ anh trả lời>"`; `ban-giao --phien P "<≤ 2 KB>"`; `dong --viec V --phien P --ghi-chu "…" [--niem-phong "<lý do>"]`. Phiên đám mây: commit + push.

## 3. Dựng mới

- Khổ: AQUARIS A4 dọc 595×842; PEROTAC, REDPUMP A4 ngang 842×595. Bố cục, màu, phông, kiểu bảng/biểu đồ theo `rules/HO_SO_HANG.md`. Mẫu nhìn theo: CM và MIX đã duyệt; mẫu mã: `templates/catalogue/MAU_DUNG_TRANG/`.
- Biểu đồ + bảng: `python tools/ve_duong_cong.py --du-lieu <xlsx> --hang <HÃNG> --ra <pdf> [--model …] [--kieu bieu_do|bang|ca_hai] [--so-voi DU_LIEU/<NHÓM>.xlsx]`, chèn bằng `Trang.chen_pdf` (pymupdf `show_pdf_page`); điểm làm việc: `Trang.diem_lam_viec`. Mã thoát 2 = số sai hoặc số SỬA tạo gợn (chỉnh điểm kề, ghi cũ → mới, hoặc hỏi); 3 = không vừa khổ / thiếu phông. Đọc hết `<pdf>.canh_bao.txt` (vd "THIẾU DÒNG ĐIỆN A" → để trống + báo anh theo QUY_TAC 4.19; chỉ điền số suy ra theo 4.6 khi anh chọn rõ cho bản đó).
- Ba hãng cùng dòng khác ≥ 5/6 trục; cấm chung khuôn rồi chỉ đổi màu, lật trái-phải, đảo khối.
- Mặc định CÓ biểu đồ Q–H (QĐ 145), trừ IRG (QĐ 149). Thiếu bảng số thì vẽ đường chỉ qua thông số nguồn có; thiếu điểm nào thì để trống + báo anh, không tự suy điểm (QUY_TAC 4.19, QĐ 212). KTZ-LH chưa có bảng Q–H (đường là hình) — sửa đường thì hỏi.
- Phông: `vendor/fonts/` (Lato, Liberation Sans bản 2 — bản 1 làm gạch trong mã model thành gạch mềm, tìm chữ không thấy).

## 4. Vá catalogue đã duyệt

- VÁ đúng chỗ, giữ khổ/bố cục bản đã duyệt (QĐ 152); dựng lại cả catalogue chỉ khi anh ra lệnh riêng.
- Tìm MỌI chỗ chứa số cần đổi (`page.search_for`, `dung_trang.tim`; một số có thể lặp nhiều chỗ), xoá bằng `dung_trang.xoa_chu` (redaction) rồi ghi lại đúng phông, cỡ, màu, căn lề cũ (`Trang.txt_tren`). Đổi số Q–H thì vẽ lại cả biểu đồ của trang đó bằng `ve_duong_cong.py`, cùng khung cũ. Mẫu: `MAU_DUNG_TRANG/aquaris_va_trang_wc.py`.
- Thiết bị không có Q–H (GB, RL, MIX, 4MIX, JLM-JBB, đĩa khí): số ở sheet BANG; biểu đồ đặc thù giữ kiểu bản đã duyệt.
- Kiểm bản vá: `kiem_catalogue.py <pdf vá> --goc <pdf đã duyệt> --trang <các trang đổi>` — chỉ lỗi MỚI mới tính.

## 5. Kiểm tự động

`python tools/kiem_catalogue.py <pdf|thư mục> [--bo3 <AQ> <PE> <RE>] [--du-lieu <xlsx>] [--goc <pdf> --trang 2,3] [--khong-qh] [--tieng-viet] [--json out.json]` — 10 mục (danh sách: CHUAN_TRINH_BAY 8.2). CHƯA THỂ XÁC MINH thì kiểm tay mục đó và ghi rõ.

## 6. Ảnh đại diện từ ảnh anh gửi (kinh nghiệm công cụ; quy tắc: QUY_TAC_HIEN_HANH mục 7, CHUAN_TRINH_BAY mục 1)

Tách nền bằng `rembg` isnet-general-use (tốt); SAM theo điểm làm mất tai móc, lỗ bích; BiRefNet tràn bộ nhớ 8 GB — đừng thử lại. Mặt nạ tay đo toạ độ trên ảnh phóng to có lưới; vẽ lại cáp bằng `cv2.polylines` phóng 4 lần; lỗi nhỏ thì chỉnh màu/vẽ bù, không cắt thêm vào thân. Lưu cạnh ứng viên: PNG nền trong suốt + JPG nền trắng; ảnh gốc giữ nguyên.

## 7. Nhận bản chính (sau khi được duyệt)

`python tools/nhan_ban_chinh.py --ung-vien <pdf> --dich "<HÃNG>/<HÃNG> - <tên dòng>.pdf" --ly-do "<câu>" [--thu]`: sao lưu bản cũ sang `history/`, chép đúng byte, đọc lại mã kiểm, cập nhật DANH SACH.txt và sổ TIEN DO. Chạy `--thu` trước.

Tệp xuất cho anh (gửi tải về, /mnt/project-files, tên trong work/): đúng tên "HÃNG - Tên dòng.pdf", nhiều bản thêm " 1", " 2"; không bao giờ ghi "(UNG VIEN 0x)"/"ứng viên" (QĐ 163, 208).

## 8. Quyết định mới và cập nhật quy tắc

`ghi_so.py qd …` (nguyên văn) → QĐ là điều CHUNG thì cùng lượt sửa QUY_TAC_HIEN_HANH / HO_SO_HANG (.md + .json) / CHUAN_TRINH_BAY; QĐ chỉ cho một catalogue thì không gộp (QUY_TAC 9.2) → lỗi mới: dòng `LOI_DA_GAP.md` + phép kiểm trong `kiem_catalogue.py` (chạy `tools/test_cong_cu_moi.py`) → `ghi_so.py dong … --niem-phong "<lý do>"` (health phải "changed": []) → sửa skill này ở `claude/skill/sua-catalogue/SKILL.md` nếu chạm tới → báo anh một dòng.

## 9. Làm nhanh, ít token

- Việc cơ học (tra số, `mk_xlsx`, chạy `ve_duong_cong` / `kiem_catalogue`, ghi sổ, xuất ảnh): giao AI rẻ, suy nghĩ thấp. Dựng theo mẫu có sẵn: mức vừa. Bố cục mới cho 3 hãng, đường cong phải suy ra, đọc báo giá mơ hồ, nghiệm thu thẩm mỹ: AI mạnh, suy nghĩ cao.
- Song song theo hãng/nhóm/trang: mỗi AI một khoá, một thư mục, một tệp ra. Chỉ kiểm phần vừa làm và phần bị ảnh hưởng.
- Không cài gì lên máy anh. Không chạy lại mã lịch sử có số/toạ độ/mã kiểm cố định. Không xoá tệp: `mv` sang `archive/` + `archive/DA_CHUYEN_<ngày>.csv`; không dọn `rules/`, `DU_LIEU/`, `KHO_ANH/`, `templates/`, `CATALOG SUA/`, `vendor/`.
