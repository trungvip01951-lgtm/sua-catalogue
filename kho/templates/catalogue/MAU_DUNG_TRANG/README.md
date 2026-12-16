# Mẫu mã dựng dùng bộ chung tools/dung_trang.py (16/12/2026, QĐ 201)

Làm catalogue riêng mới: chép mẫu gần nhất vào work/claude_<việc>_<ngày>/build.py, chỉ sửa phần nội dung (số, chữ, toạ độ).
Các khối chung (phông, chữ, xuống dòng, tiêu đề mục, gạch đầu dòng, ảnh + kiểm ppi, chèn biểu đồ/bảng, điểm làm việc,
lấy chữ từ bản đã duyệt, xoá chữ để vá, gộp phông + lưu) lấy từ tools/dung_trang.py — không chép lại.

| Mẫu | Kiểu | Dựng lại từ | Kết quả so bản cũ |
|---|---|---|---|
| perotac_1trang_2cdx.py | PEROTAC A4 ngang, dựng mới | work/claude_2cdx_perotac_20261214/build.py | điểm ảnh + chữ GIỐNG |
| redpump_1trang_cm_diem_lam_viec.py | REDPUMP A4 ngang, cột tối, điểm làm việc | work/claude_cm_redpump_20261123/build_cm.py | điểm ảnh + chữ GIỐNG |
| aquaris_va_trang_wc.py | AQUARIS, vá từ trang bản đã duyệt | work/claude_wc200_aquaris_20261204/build.py | điểm ảnh + chữ GIỐNG |

Dùng như bản gốc: `python <mẫu> <gốc kho> <thư mục việc | tệp xlsx> <tệp ra>`. Kiểm lại cả 3: `python tools/test_dung_trang.py`.
