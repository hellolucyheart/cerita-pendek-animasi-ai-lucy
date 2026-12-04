"""Cerita Pendek Terbaik untuk Animasi AI — make.fun bounty entry.

Writes one short story (840 characters, under the 1000-character cap) to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).

The story: "Bintang yang Jatuh ke Sawah" — a nine-year-old girl finds a
fallen star in a rice field, nurses it back to light in a glass jar, and
must let it go on the night of the lantern festival. Written in Indonesian,
built shot by shot for AI animation: misty paddy, fireflies, a kite, a
shower of golden light.
"""

import os

STORY = (
    "Di malam bintang jatuh ke sawah, Sari yang berusia sembilan tahun "
    "menemukannya tergeletak di antara padi \u2014 kecil, hangat, dan "
    "berdenyut seperti jantung. Ia menyembunyikannya dalam toples kaca, "
    "memberinya makan kunang-kunang, dan setiap malam membacakan dongeng "
    "sampai cahayanya kembali berdenyut mengikuti suaranya. Tapi bintang "
    "redup: ia rindu langit. Pada malam festival lampion, Sari mengikat "
    "toples itu ke layang-layang terbesar yang pernah dibuat ayahnya, lalu "
    "berlari ke bukit sambil menahan tangis. \u201cTerbanglah,\u201d "
    "bisiknya, \u201caku tidak akan melupakanmu.\u201d Layang-layang naik, "
    "toples pecah di ketinggian, dan bintang itu meledak menjadi ribuan "
    "cahaya yang turun seperti hujan emas ke seluruh desa. Sejak malam itu, "
    "setiap anak yang menatap langit bisa melihat satu bintang yang "
    "berkedip dua kali \u2014 sekali untuk langit, sekali untuk Sari."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(STORY)
    print(f"wrote {len(STORY)} characters to {path}")


if __name__ == "__main__":
    main()
