# Sofa Fluff Denial: Pairwise Image Judge

[![make.fun · u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1](https://make.fun/badge/u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1.svg)](https://make.fun/bounty/u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1)
[![rank](https://make.fun/badge/u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1/glenbergk-commits/sofa-fluff-denial/rank.svg)](https://make.fun/bounty/u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1)
[![reward](https://make.fun/badge/u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1/glenbergk-commits/sofa-fluff-denial/reward.svg)](https://make.fun/bounty/u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1)

An entry for the make.fun bounty
"Sofa Fluff Denial: Pairwise Image Judge" — a single cartoon panel
in which a golden retriever delivers his official statement on the
subject of the exploded sofa cushion, and the statement is short.

What the panel shows:

- **A rust-red sofa, one cushion down.** The middle seat cushion
  has burst: torn flaps with their pale lining and stitching hang
  open on both sides of the crater, stuffing mounds up underneath
  the dog, spills over the seat edge onto the floorboards, and a
  few puffs are still floating. Even the framed paw-print picture
  on the wall has been knocked crooked.
- **The accused, facing away from the evidence.** He sits tall in
  the middle of the fluff with his chest out and his front paws
  crossed, but his head is turned three-quarters away, nose up,
  eyes slid off to the side — a dog addressing the far wall, not
  the person asking questions. His tail, betraying him completely,
  is mid-wag.
- **The statement.** A speech balloon does the talking:
  "I saw nothing." The fluff hat he does not know he is wearing,
  the blob on his nose and the stuffing stuck to his chest were
  not available for comment.

## Files

- `artwork.py` — the painter. Every shape is drawn with Pillow on
  a canvas twice the final size, then reduced to 1024 × 1024. Its
  only randomness comes from one fixed seed, so `entry.png` comes
  out byte-identical on every run.
- `entry.png` — the finished panel, 1024 × 1024.
- `main.py` — the program that is graded. Standard library only:
  it carries the shipped picture to `/output/entry.png` (or to
  `$MAKEFUN_OUTPUT_DIR/entry.png` when that variable is set) and
  checks that every byte arrived.

Try it:

    MAKEFUN_OUTPUT_DIR=out python3 main.py

Repaint the panel from scratch:

    python3 artwork.py
