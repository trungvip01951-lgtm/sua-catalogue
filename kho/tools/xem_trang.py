# -*- coding: utf-8 -*-
"""Ảnh xem PDF gọn cho AI nhìn (QĐ 201, 16/12/2026): MỘT ảnh ghép thay cho nhiều ảnh rời.

  python tools/xem_trang.py <pdf> [<pdf2> <pdf3>] [--trang 1,2] [--ra claude/_xem/xem_1.png]
        → ghép các trang (cùng số trang của mỗi PDF, vd 3 hãng) vào 1 ảnh, cạnh dài ≤ 1568 px (cỡ AI đọc không bị thu nhỏ thêm)
  python tools/xem_trang.py <pdf> --trang 2 --vung x0,y0,x1,y1 [--dpi 250] [--ra …]
        → phóng 1 vùng (đơn vị pt của trang PDF) để soi biểu đồ, ảnh, chữ nhỏ — chỉ dùng cho vùng cần soi
In: tệp ảnh, cỡ px, số token ước = rộng × cao / 750 (công thức tính ảnh của Anthropic; là SUY RA, không phải số đo).
Thứ tự xem: 1 ảnh ghép toàn trang → chỉ phóng vùng mà kiem_catalogue.py báo hoặc vùng vừa sửa (biểu đồ, ảnh sản phẩm).
"""
import argparse, io
from pathlib import Path
import pymupdf
from PIL import Image, ImageDraw, ImageFont
PHONG = Path(__file__).resolve().parents[1] / 'vendor/fonts/LiberationSans-Regular.ttf'

MAX = 1568


def anh_trang(pdf, so, dpi):
    pg = pymupdf.open(pdf)[so - 1]
    pm = pg.get_pixmap(dpi=dpi)
    return Image.open(io.BytesIO(pm.tobytes('png'))).convert('RGB')


def ghep(cac_anh, nhan, cot):
    w = max(a.width for a in cac_anh); h = max(a.height for a in cac_anh) + 18
    hang = (len(cac_anh) + cot - 1) // cot
    out = Image.new('RGB', (w * cot + 6 * (cot - 1), h * hang + 6 * (hang - 1)), 'white')
    d = ImageDraw.Draw(out)
    ft = ImageFont.truetype(str(PHONG), 13) if PHONG.exists() else None
    for i, (a, n) in enumerate(zip(cac_anh, nhan)):
        x, y = (i % cot) * (w + 6), (i // cot) * (h + 6)
        d.text((x + 2, y + 1), n[:90], fill=(200, 0, 0), font=ft)
        out.paste(a, (x, y + 18))
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('pdf', nargs='+'); ap.add_argument('--trang', default='1'); ap.add_argument('--vung'); ap.add_argument('--dpi', type=float, default=250)
    ap.add_argument('--ra', default='claude/_xem/xem_1.png')
    a = ap.parse_args()
    trang = [int(x) for x in a.trang.split(',')]
    ra = Path(a.ra); ra.parent.mkdir(parents=True, exist_ok=True)
    if a.vung:
        x0, y0, x1, y1 = map(float, a.vung.split(','))
        pg = pymupdf.open(a.pdf[0])[trang[0] - 1]
        dpi = int(min(a.dpi, MAX / max(x1 - x0, y1 - y0) * 72))
        pm = pg.get_pixmap(dpi=dpi, clip=pymupdf.Rect(x0, y0, x1, y1))
        img = Image.open(io.BytesIO(pm.tobytes('png'))).convert('RGB')
    else:
        anh, nhan = [], []
        for t in trang:
            for f in a.pdf:
                anh.append(anh_trang(f, t, 110)); nhan.append(f'{Path(f).stem} — tr.{t}')
        ngang = anh[0].width >= anh[0].height
        n = len(anh)
        cot = 1 if (ngang and n <= 3) else min(n, 3)
        img = ghep(anh, nhan, cot)
        k = MAX / max(img.size)
        if k < 1:
            img = img.resize((int(img.width * k), int(img.height * k)), Image.LANCZOS)
    img.save(ra, optimize=True)
    print(f'{ra} · {img.width}×{img.height} px · ≈ {img.width * img.height / 750:,.0f} token (ước)')


if __name__ == '__main__':
    main()
