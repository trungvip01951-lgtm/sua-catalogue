# Đổi "0–90 °C" -> "0–100 °C" tại chỗ trong 3 bản "Bơm trục ngang MHI" đã duyệt (anh Trung 17/12/2026).
# Giữ nguyên mọi thứ khác: chỉ xoá chữ (không xoá nền/hình), ghi lại bằng cùng phông Liberation Sans, cùng cỡ, màu, gióng lề.
import sys, pymupdf as fitz
K, OUT = sys.argv[1], sys.argv[2]
FONT = {'Regular': '/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf',
        'Bold': '/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf'}
CU, MOI = '0–90 °C', '0–100 °C'
for h in ['PEROTAC', 'REDPUMP', 'AQUARIS']:
    src = sys.argv[3].format(h=h) if len(sys.argv) > 3 else f"{K}/CATALOG SUA/CATALOGUE DA DUYET/{h}/{h} - Bơm trục ngang MHI.pdf"
    d = fitz.open(src); n = 0
    for p in d:
        spans = [s for b in p.get_text('dict')['blocks'] for l in b.get('lines', []) for s in l['spans'] if s['text'] == CU]
        if not spans: continue
        for s in spans:
            r = fitz.Rect(s['bbox']); p.add_redact_annot(fitz.Rect(r.x0 + .3, r.y0 + 1, r.x1 - .3, r.y1 - 1))
        p.apply_redactions(images=fitz.PDF_REDACT_IMAGE_NONE, graphics=fitz.PDF_REDACT_LINE_ART_NONE, text=fitz.PDF_REDACT_TEXT_REMOVE)
        for s in spans:
            kieu = 'Bold' if 'Bold' in s['font'] else 'Regular'
            f = fitz.Font(fontfile=FONT[kieu]); w = f.text_length(MOI, s['size'])
            x0, y = s['origin']
            # cột trái REDPUMP gióng phải (mép 160), còn lại gióng trái
            x = s['bbox'][2] - w if (h == 'REDPUMP' and x0 < 200) else x0
            c = s['color']; rgb = ((c >> 16) / 255, ((c >> 8) & 255) / 255, (c & 255) / 255)
            p.insert_text((x, y), MOI, fontname='LS' + kieu, fontfile=FONT[kieu], fontsize=s['size'], color=rgb)
            n += 1
    d.subset_fonts()
    d.save(f"{OUT}/{h} - Bơm trục ngang MHI.pdf", garbage=3, deflate=True)
    print(h, 'đã sửa', n, 'chỗ')
