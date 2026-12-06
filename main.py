"""Review restoran di Bulan, satu kalimat: makanannya luar biasa dan
pemandangan Bumi dari jendela tak ada tandingannya, tapi pelayannya
melayang-layang dan tagihannya butuh roket untuk dibayar."""

import os
from pathlib import Path

REVIEW = (
    "Makanannya luar biasa dan pemandangan Bumi menakjubkan, tapi "
    "pelayannya melayang dan tagihannya butuh roket untuk dibayar."
)


def write_review() -> str:
    """Satu kalimat review, maksimal 140 karakter, satu titik di akhir.

    Guard titik tunggal memastikan ini benar-benar satu kalimat,
    bukan dua kalimat yang disambung koma.
    """
    sentence = " ".join(REVIEW.split())
    if len(sentence) > 140 or sentence.count(".") != 1:
        raise ValueError("review harus satu kalimat dan <= 140 karakter")
    return sentence


def main() -> None:
    folder = Path(os.environ.get("OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    entry = write_review()
    (folder / "entry.txt").write_text(entry, encoding="utf-8")
    print(entry)


if __name__ == "__main__":
    main()
