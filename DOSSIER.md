# Dossier: golf by the third landing

The submitted line runs to eighty characters:

> By your third landing, you were playing golf. So that's what the flags were for.

## Reading of the brief

One line, spoken by the Moon, reviewing Earth. The strongest
entries in this family anchor the joke in something the Moon
genuinely witnessed rather than in stock space poetry. Apollo 14
was the third crewed landing, and its crew really did hit golf
balls across the regolith while the flags from earlier landings
stood nearby. The closing clause re-reads those flags as
golf-course markers, which gives the line a delayed turn: the
setup is history, the punchline is a reinterpretation.

Angles deliberately avoided, because the field is crowded with
them: star ratings, plastic in the oceans, floodlights and light
pollution, ghosting, bad tenants, and generic longing.

## How the program behaves

main.py uses only the Python standard library. It writes the line
byte-exact, with no trailing newline, to entry.txt under
MAKEFUN_OUTPUT_DIR or /output, reads the file back, checks the
sha256 against a pinned value, and exits zero only when the bytes
match. No inputs, no randomness, no network.
