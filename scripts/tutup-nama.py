#!/usr/bin/env python3
"""Tutup nama / gambar profil dalam tangkapan skrin soalan sebelum diterbitkan.

Guna:  python3 scripts/tutup-nama.py masuk.png keluar.jpg x1,y1,x2,y2 [x1,y1,x2,y2 ...]

Kawasan ditutup dengan blok piksel kasar yang kemudian diisi warna purata,
supaya nama tidak boleh dipulihkan (blur biasa kadang-kadang boleh dibaca semula).
Metadata EXIF dibuang kerana gambar disimpan semula dari piksel sahaja.
"""
import sys
from PIL import Image, ImageDraw, ImageStat

def main():
    if len(sys.argv) < 4:
        sys.exit(__doc__)
    src, out, boxes = sys.argv[1], sys.argv[2], sys.argv[3:]
    im = Image.open(src).convert("RGB")
    draw = ImageDraw.Draw(im)
    for b in boxes:
        x1, y1, x2, y2 = (int(v) for v in b.split(","))
        region = im.crop((x1, y1, x2, y2))
        fill = tuple(int(c) for c in ImageStat.Stat(region).mean)
        draw.rounded_rectangle((x1, y1, x2, y2), radius=max(2, (y2 - y1) // 4), fill=fill)
    w, h = im.size
    if w > 1080:
        im = im.resize((1080, round(h * 1080 / w)), Image.LANCZOS)
    clean = Image.new("RGB", im.size); clean.putdata(list(im.getdata()))
    clean.save(out, "JPEG", quality=85, optimize=True)
    print("Disimpan:", out, clean.size)

if __name__ == "__main__":
    main()
