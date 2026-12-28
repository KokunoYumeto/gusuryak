# 九數略 *Gusuryak*, by Choi Seok-jeong (최석정, 崔錫鼎)

**A draft: the text is typed and compared, the translation is still to come (28 December 2026).**

Choi Seok-jeong (1646–1715), several times prime minister of Korea, wrote this book of arithmetic about 1700. He arranges the whole of calculating by the four images of the *Changes*, takes it from the first multiplications to equations and root extraction with counting rods, tells of the abacus, of multiplying on a lattice and of Napier's rods, which had come from the West, and ends with squares and figures made of numbers. In one of them, a square of nine by nine, every cell holds two numbers: in every row and every column each of the numbers 1 to 9 stands once in the first place and once in the second, and no pair comes twice. Today this is called a pair of orthogonal Latin squares; read as one number, the cells also form a magic square. He writes that this square and the three after it are newly made (新定). Euler took up such squares about eighty years later. The book is written in Chinese, as learned books were in Korea. There is a Korean translation (2006); we know of none into a Western language.

| File | |
|---|---|
| `text/columns.txt` | the whole text, half-leaf by half-leaf, a line for each printed column; `(right/left)` are notes in small characters, `{825}` numbers in counting rods, `B:` rows of boards and squares, `F:` drawings |
| `text/boards.json` | the 118 counting boards, tables, lattices and rods, cell by cell; `<` belongs to the cell on its left, `^` to the one above, `x¬` is struck out |
| `text/boards_corrected.tsv` | 17 places in the boards where the print is wrong, with what is meant |
| `method/reading.md` | what each of the two readers was told |
| `method/settling.md` | what the reader was told who looked up the differences |
| `method/notation.md` | the notation of this book, sent with both |
| `method/boards.md` | what the readers of the boards were told |

Not finished: some squares run over several pages and are not joined yet; the circles and the drawings of the second volume are only described; punctuation and translation are missing.

## How it was made
Every page was typed twice from the scan, by Claude Opus 5.6 and by Claude Sonnet 5.6 (Anthropic), both at effort low, neither knowing the other's text. A program compared the two; every place where they differ was cut out of the scan and settled by Claude Opus 5.6 at effort medium. We had tried this on ten pages with a third, slower reading beside it: in 7,426 words of Arabic and Sanskrit there was no place where the two agreed on something that the third read otherwise. Claude Opus 5.6 at effort max wrote the programs, tested them and put the text together. The coordination is Floris Alderliefste's. The boards were typed apart, twice, from enlarged pictures, and calculated through.

The print: woodblock print in two volumes, copy of the National Library of Korea. We publish our text and none of its pictures.

## Rights
The work is in the public domain. What we have added is dedicated to the public domain under [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/).

## 한국어
최석정(崔錫鼎, 1646–1715)의 『구수략』(九數略, 1700년경) 전문을 국립중앙도서관 소장 목판본에서 옮겨 적은 것입니다. 아직 초고이며 영어 번역은 뒤에 올립니다. 잘못된 곳을 찾으시면 [이슈](https://github.com/KokunoYumeto/gusuryak/issues)로 알려 주십시오.
