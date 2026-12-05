from pathlib import Path

STORY = """Awan Hitam Laras

Di kampungnya, awan disewa meneduhi jemuran. Laras, sembilan tahun, menggembala dua belas awan bertali layangan, berlari tanpa alas kaki di atap seng. Tiga hari lagi upahnya cukup untuk layangan merah pasar malam.

Sebelas patuh. Yang kedua belas, sekecil bantal, sehitam arang, menarik tali ke kebun cabai neneknya. Awan sewaan yang lepas diganti dari upahnya.

Sore itu angin mendorongnya. Tali melilit antena; Laras melompat antar-atap, melewati jemuran kemeja dan panci berdenting. Di bawah, nenek menyiram tanah retak dengan gayung terakhir; daun cabai menggulung seperti jari haus.

Laras membayangkan layangan merah itu, lalu menggigit tali sampai putus.

Awan itu meluncur, hujan hanya di atas kebun, seluas tikar pandan. Nenek mendongak tertawa, menampung air dengan tangannya. Tetangga berlari membawa ember.

Malamnya Laras pulang tanpa layangan. Di keranjangnya, cabai merah basah berkilau seperti lampion-lampion kecil yang baru dinyalakan.
"""


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(STORY, encoding="utf-8")


if __name__ == "__main__":
    main()
