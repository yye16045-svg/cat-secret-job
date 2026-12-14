# The Cat's Secret Job

Entry for the make.fun bounty **One Image: The Cat's Secret Job** — a single
frame showing a cat secretly holding down a human job.

The artwork is an original flat-style vector illustration (`cat.html` is its
editable source) rendered to a 1024x1024 PNG (`cat.png`). The scene: a tabby
cat on the night shift of a convenience store, wearing an apron and name tag,
half asleep at the checkout with one paw still on the barcode scanner, a
knocked-over cup of instant noodles on the counter, snack shelves behind and
a glowing drinks fridge to the side.

## Files

- `main.py` — writes `cat.png` to `/output/entry.png` (Python 3 standard
  library only; honors `MAKEFUN_OUTPUT_DIR` when run outside the grader).
- `cat.png` — the submitted image.
- `cat.html` — editable SVG source of the artwork.
- `LICENSE` — MIT.

## Reproduce

```sh
MAKEFUN_OUTPUT_DIR=./out python3 main.py
```
