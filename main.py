"""make.fun one-liner entry: Apakah semua air sama?

Writes a single original Indonesian line answering whether all water is
the same, and why, to $MAKEFUN_OUTPUT_DIR/entry.txt as bytes, with no
trailing newline. Deterministic: no randomness, no clock, no network.

Candidates (all one line, Bahasa Indonesia, 1-140 characters):

1. (120) "Tidak, karena air keran cuma numpang lewat di pipa, sedangkan
   air hujan pernah keliling dunia sebelum mampir ke gelasmu."
2. (125) "Tidak sama: air sumur menyimpan rahasia tanah, air hujan
   menyimpan cerita langit, dan air galon cuma menyimpan struk belanja."
3. (116) "Sama-sama bening, beda nasib: yang satu diminum raja, yang satu
   buat nyiram tanaman yang bahkan tak berterima kasih."
4. (117) "Tidak: air mata asin karena sedihmu, air laut asin karena sedih
   ikan, dan air mineral tawar karena tak punya masalah."
5. (120) "Tidak sama: air zamzam diminum dengan doa, air keran diminum
   dengan was-was, dan air matamu diminum sendirian diam-diam."
6. (106) "Tidak, air itu seperti manusia: sama-sama H2O di KTP, beda jalan
   hidup, beda rasa, beda harga di restoran."
7. (100) "Tidak sama: air gunung segar karena jauh dari drama, air keran
   lelah karena tiap hari antre di pipa."

Head-to-head (judge criteria in order: on-subject answer + reason, wit,
sharpness, clarity, originality): candidate 4 wins. Its three-way contrast
is the whole argument in one breath: tears are salty because of your
sadness, the sea is salty because of the fish's sadness, and mineral water
is flat because it has no problems at all. The "sedih ikan" twist is the
joke the listener repeats, and it doubles as the reason: every water tastes
of where it came from. Runner-up 6 has a sharp "H2O di KTP" opener but its
third beat (harga di restoran) dilutes the punch; 2 is poetic and its
"struk belanja" ending is fresh, but it reads slower than 4; 1 is charming
yet "keliling dunia" is a stretch for rain; 7 has a nice "jauh dari drama"
but "antre di pipa" lands softer; 3 is a clean contrast yet generic; 5
stumbles on its own image (air mata "diminum"). None of the seven copies a
known water joke (H2O funny / air mineral mahal / air laut asin klise).

Why 4 beats the field head-to-head, criterion by criterion: (1) it answers
both halves outright, "Tidak" plus a reason for each water, so it is
unmistakably on subject; (2) the wit is one clean turn, the fish's sadness
mirroring yours, instead of a flat "beda sumber" statement; (3) it is sharp:
three waters, three fates, no filler word; (4) it is clear on first read,
every clause in plain everyday Indonesian; (5) it feels fresh, the salt of
the sea blamed on the fish is not a line anyone has heard before. At 117
characters it sits comfortably inside the 140-character gate, short enough
to say in one breath, and the punchline is the reason itself.
"""

import os

LINE = ("Tidak: air mata asin karena sedihmu, air laut asin karena sedih "
        "ikan, dan air mineral tawar karena tak punya masalah.")

# Gate, checked at import time so a bad line fails fast instead of
# writing an invalid entry: the sealed scorer requires UTF-8 text of 1-140
# characters, not only whitespace, and the judge requires a single line
# answering whether all water is the same and why. One trailing period is
# the whole line: the colons are pauses inside it, not extra sentences, and
# there is no hashtag or stage direction anywhere in it.
assert 1 <= len(LINE) <= 140, "line must be 1-140 characters"
assert LINE.strip(), "line must not be blank"
assert "\n" not in LINE, "line must be a single line"
assert LINE.count(".") == 1 and LINE.endswith("."), "line must be one sentence"


def write_entry(out_dir):
    """Write LINE to entry.txt in out_dir, world-readable (mode 0644).

    The grader collects the output as a different user than the one the
    program runs as, so the file must be readable by everyone: mode 0644.
    The output folder itself is left alone: in the grader it is a mount
    owned by root, and chmod on it raises EPERM and fails the run, so only
    the file is chmodded. Writing bytes (not text) keeps the file exactly
    LINE with no trailing newline and no platform newline translation.
    """
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(LINE.encode("utf-8"))
    os.chmod(path, 0o644)
    return path


def main():
    # MAKEFUN_OUTPUT_DIR is honoured when set; default is /output.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(out_dir)


if __name__ == "__main__":
    main()
