# The programs of the *Gusuryak*

They stand here as they were used, with the paths taken out. They need Python 3.

- `tr/units.py` divides the typed columns into 758 paragraphs (`tr/units.json`) after the two lists `tr/divide_A.txt` and `tr/divide_B.txt`; `tr/point.py` prepares the punctuation and checks it; `tr/worn.py` has the worn signs with the reason for each.
- `gloss/terms.py` has the glossary, `gloss/quotes.py` finds and checks the sentences of the old books, `gloss/korean.py` writes the Korean readings.
- `tr/req.py` writes the requests for the translator, `tr/take.py` takes the answers in and checks them, `tr/read.py` prepares the reading with planted mistakes and counts what was found.
- `tr/hand.py` has the changes made by hand, `tr/edit.py` applies them with a few rules (`tr/final.json`, `tr/changes.tsv`).
- `book/draw.py` draws the boards, squares, and circles, as in the print and with the numerals of today; `figures/survey.py` draws the figures of surveying; `squares.py` reads the squares and tests their sums; `book/measures.py` sets the table of measures.
- `reader/own_gusuryak.py` puts the text, the tables, and the drawings together for the frame of our Chinese books; `reader/slips_gusuryak.py` has the faults of the print and the worn signs, `reader/terms_gusuryak.py` the places of the glossary, `reader/compare_gusuryak.py` the quotations with their English.

Programs by Claude Opus 5.6 (Anthropic) at effort max.
