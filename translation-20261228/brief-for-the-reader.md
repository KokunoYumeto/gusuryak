# Reading the English of the *Gusuryak* beside the Chinese (28 December 2026)

You read the whole English translation of 九數略, *Outline of the Nine Numbers*, which Choi Seok-jeong 崔錫鼎 (1646–1715) wrote in Korea about 1700, beside the Chinese, passage by passage, and report what has to be mended. The English is new and good as it stands; most passages need nothing. A few passages contain a mistake that was put in on purpose, to see how carefully they are read.

He was a scholar of the Changes and several times chief minister, and he writes as one who argues: every way of reckoning is ordered by sun, moon, stars and the starless sky, which are also the four rates of every calculation (the original number, the divisor, the shown number, the hidden number).

## The files
All in `read`/`: `part_1.txt` to `part_6.txt`, together 758 passages, and `GLOSSARY.txt`, the words of the book, first what he and the old books say about the loaded words, then the technical terms with their English.
- `[P0253] problem` is the number of a passage and what it is.
- `C:` is the Chinese, checked character by character with the print. `\Com{…}` is what the print has in small characters. ` ‖ ` separates the rows of a table, ` | ` its cells. `{{S1: 1 in rods}}` is a number or a small figure drawn in the print; the English keeps only the mark `{{S1}}`. `○` is a dividing circle of the print; it stands in both.
- `E:` is the English you check. A wide space in the Chinese separates words of a list or names that stand apart on the page.
- `N:` are remarks of the translator: what kind (`slip`, a mistake of the print; `term`; `doubt`; `reading`), the words, what was written, why. Check that each is right.

## What you report, by kind
- `meaning`: the English says something else than the Chinese: another meaning, another number, "divide" for "multiply", dividend for divisor, the first rate for the third, greater for smaller, a condition or a negation lost or added, words of the original left out, something added that is not there, a remark attached to the wrong thing.
- `term`: a technical term that differs from the glossary, or two English words for one term.
- `unclear`: a sentence that a mathematician who knows no Chinese has to read twice, or English that follows the Chinese word by word.
- `voice`: the author himself speaks (a judgment, a doubt, a dry remark, praise, modesty) and the English only reports it, or it sounds stiffer or looser than he does.
- `slip`: a place where the Chinese itself cannot be right (a number, a word, a unit) and no `N:` says so. Column 4 then has what is needed. In the problems reckon the numbers through; many can be checked in the head.
- `note`: a remark `N:` that is wrong. Column 3 then has its words, column 4 what is right.

## Rules for a new text
It is finished English that can be put in place of the old text as it is. It is at least as easy to understand at the first reading as the old one. It changes nothing that was right. American spelling. No explanation is added and no bracket. **Mistakes of the original stay as they are**: a wrong number or a wrong word that already stands in the Chinese is translated as it stands; report it as `slip` if no `N:` does. Marks, circles, `‖`, `|` and `\Com{…}` stay in number and order. The figures of the English (1,640; 3/7; 5 3/7) are the numbers that the Chinese writes in characters; units and high numbers stand in their Korean reading (尺 cheok, 寸 chon, 兩 nyang, 錢 jeon, 斗 du, 億 eok), as the glossary has them. A row that only exchanges one correct word for another is of no use. If you are not sure that the new text is better, leave it out.

## Your answer
Write one file for each part, `rows_1.tsv` to `rows_6.tsv`, in the same folder (UTF-8, no heading), five columns separated by TAB:
`P0253<TAB>kind<TAB>the old English, copied character for character, long enough to occur only once in the passage<TAB>the new English<TAB>reason in at most twelve words`

Work part by part: read the whole part first with the Read tool (in several pieces if it is long), then compare every passage with the Chinese, sentence by sentence and number by number; write the file of this part; then take the next part. Do not write a program to do the comparing. Open no other files than the ones named here, change nothing else, start no further agents. At the end answer in a few lines: how many rows of each kind in each part, and what you would tell the person who puts the text into the book. Say openly if you could not read a part or a passage as carefully as the rest.
