#!/usr/bin/env python3
"""One Line: The Moon's Review of Earth — make.fun one-liner entry.

Ulasan Bulan tentang Bumi setelah empat miliar tahun mengawasi.
Writes exactly one line to /output/entry.txt (Python 3 stdlib only).

Pola pemenang yang dipakai: suara Bulan orang pertama, satu observasi
konkret khas Bulan (lampu Bumi yang menyala + manusia yang melambai balik),
satu pria bernama-tempat (Ohio, 20:47) sebagai taruhan, dan penutup yang
membalik hubungan Bulan-Bumi (Bulan diperlakukan seperti pegawai).
Premis pasang surut — contoh pertama brief — sengaja tidak dipakai.
Panjang teks: 134 karakter (batas 140).
"""

import os

LINE = "Four billion years watching, and Earth's best feature is still the 8:47 p.m. porch light in Ohio — one man waving like I work for him."

OUT_PATH = "/output/entry.txt"
MAX_CHARS = 140


def validate(text):
    if not text.strip():
        raise SystemExit("line must not be blank")
    if len(text) > MAX_CHARS:
        raise SystemExit(f"line is {len(text)} chars, over the {MAX_CHARS} cap")
    if "\n" in text or "\r" in text:
        raise SystemExit("line must be exactly one line")


def main():
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"wrote {len(LINE)} chars to {OUT_PATH}")


if __name__ == "__main__":
    main()
