# DOSSIER — The Moon's Review of Earth: Golf by the Third Landing

Entry: "By your third landing, you were playing golf. So that's what the flags were for." (80 characters, 80 bytes, one line)

## Why this line

The brief asks for one line in the Moon's voice, with a concrete thing the Moon would actually notice beating generic poetry. This is exact history the Moon witnessed: by Apollo 14, the third landing, humans were hitting golf balls in the dust, while flags from the landings still stand there. The closing re-reads those flags as golf-course markers — a delayed, quotable punchline. It avoids the field's seen angles (star ratings, plastic, floodlights, ghosting, leaving, terrible tenants) and needs no generic space poetry.

## Program

`main.py` is stdlib-only and deterministic. It writes the line to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`),
byte-exact with no trailing newline, reads it back, and verifies the
sha256 before exiting 0. No network, no inputs, no randomness — every
run produces the identical 80-byte entry.
