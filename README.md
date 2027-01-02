# 九數略 · *Gusuryak*, Outline of the Nine Numbers, by Choi Seok-jeong (about 1700)

[PDF, Chinese and English](gusuryak-zh-en.pdf), 219 pages · on Hexagon: [2612.10992](https://hexagonmath.org/abs/2612.10992)

**For the phone:** [read](https://kokunoyumeto.github.io/mathematical-classics-epub/books/Choi_Seok-jeong_Gusuryak_original_and_English.epub) (EPUB, 0.6 MB) · [to be read aloud](https://kokunoyumeto.github.io/mathematical-classics-epub/books/Choi_Seok-jeong_Gusuryak_English_to_listen_to.epub) · [all books for the phone](https://kokunoyumeto.github.io/mathematical-classics-epub/)

Choi Seok-jeong (최석정, 崔錫鼎, 1646–1715) was several times chief minister of Korea. In this book he goes through the whole of mathematics as it was known around him and puts it in one order, that of the four images of the *Changes*. He gives the methods four rates and compares them with sun, moon, stars, and the starless sky. In the usual case three are known and the fourth is sought; in other methods the fourth is their product, and in taking roots one is known and three are sought. Adding is yang, taking away is yin. From there he goes on to roots, right triangles, series, and equations. He tells how to lay out counting rods, how to write a multiplication on a lattice, how the abacus and Napier's strips work, and at the end he makes squares and circles of numbers, many of them his own.

This is the whole book, in Chinese, in which learned books were written in Korea, and in English, with all its boards, tables, drawings, and charts.

**Earlier translations.** The whole book has been put into Korean, by Jeong Hae-nam and Heo Min (2006). Its opening paragraphs and parts of the remarks on three of the last squares are in English in a paper by Liu Guan-Ming and Ying Jia-Ming ([2026](https://doi.org/10.14477/jhm.2026.39.3.037)). Some charts are explained in English and Korean in [gusuryak-translation](https://github.com/gg582/gusuryak-translation), a project by gg582 (2026). We read the paper and the texts of the project beside ours and beside the print; they agree, and the book says where words differ. We know of no older English translation of the whole.

Some places to begin with, by the numbers in the margin of the PDF:

| Passage | |
|---|---|
| 25.65 | The square of nine by nine with two digits in every cell. Read by themselves the first digits form a Latin square, and so do the second digits, and no pair comes twice: a pair of orthogonal Latin squares, more than sixty years older than Euler's. Read as one number the cells form a magic square. |
| 25.45 | Thirty numbers in the shape of a tortoise shell. Every hexagon has the sum 93. |
| 13.1, 14.17 | How he finds one of the four images in every calculation. |
| 16.42 to 16.81 | Finding heights, distances, and depths with a pole, a mirror, and the measuring square of the Jesuits. At the end he shows where, as he sees it, the Western books put their numbers in the wrong order. |
| 17.55 | One hol of silver that doubles every day for 64 days: 18,446,744,073,709,551,615. |
| 17.106 | Oxen, sheep, and pigs, sold and bought: linear equations with negative numbers, in six diagrams. |
| 21.1 | A history of mathematics that ends with the Koreans of his own time. |
| 22.20 | Multiplying on a lattice was known; the division that goes with it is his own. |

## Where the text comes from

From the woodblock print in two volumes in the National Library of Korea (control number CNTS-00089712122), read from the library's scan. We publish our text and drawings and none of the library's pictures.

1. **Typed twice.** Claude Opus 5.6 and Claude Sonnet 5.6 (Anthropic, both at effort low) typed all pages, each without the other's work. What they were told: [the brief](reading/brief-for-the-readers.md), [the notation](reading/notation.md).
2. **Compared.** Claude Opus 5.6 (effort medium) looked up in the scan every place where they differ ([the brief](reading/brief-for-the-differences.md)). The boards and charts were read apart from the text, twice, from enlarged pictures ([the brief](reading/brief-for-the-boards.md)).
3. **Calculated.** Every problem, board, square, and circle was calculated. What does not come out was looked at again on the scan. Where only a stroke is worn away, the sign is read as it was cut: [worn-signs.tsv](worn-signs.tsv). Where the print itself is wrong, the text keeps it, and a list says what is meant: [faults-of-the-print.tsv](faults-of-the-print.tsv).
4. **Punctuated.** The punctuation is ours ([the brief](reading/brief-for-the-punctuation.md)); a program found the characters the same before and after.

**The English.** How it was made, with the whole instruction, every change, and the test of the reading: [translation-20261228](translation-20261228/).

## The files

| File | Content |
|---|---|
| `passages.jsonl` | The whole book in its order, one paragraph a line: number in the PDF, chapter, kind, place in the print (volume, half-leaf, column), Chinese, English. `〔 〕` is small print; `‖` divides the rows and `\|` the cells of a table; `{825}` is a number in counting rods, `⟨1 2 3⟩` a row of small numbers; `[this edition: …]` is a remark of ours. A line with `board` names the board, square, or chart that stands there. |
| `boards.jsonl` | The 118 counting boards, tables, lattices, and rods, cell by cell; `<` belongs to the cell on its left, `^` to the one above, `x¬` is struck out. |
| `squares.jsonl`, `charts.jsonl` | The 23 squares and the 20 charts of circles: the numbers, the sums, and for the charts the places of the circles on the page and the groups that have the same sum. |
| `wrong-numbers-in-the-boards.tsv` | The places in the boards where the print is wrong, with what is meant. |
| `faults-of-the-print.tsv`, `worn-signs.tsv` | The two lists of the appendix. |
| `glossary.tsv` | The technical words with their Korean reading, our English, and remarks. |
| `quotations.tsv` | Sentences from old Chinese books that say what some of the words mean, in Chinese and English. |
| `measures.tsv` | The measures that the book uses. |
| `text/` | The print column by column, as typed and settled (`columns.txt`), and every later change of a reading (`changes.tsv`). |
| `reading/` | What the readers of the print were told. |
| `translation-20261228/` | How the English was made. |
| `reader/` | The LaTeX of the book, for pdfLaTeX. The Chinese characters are drawn from `glyphs.tex`, so no font for them is needed. |
| `programs/` | The programs of this book. The frame of the reader is that of our [Chinese mathematical classics](https://github.com/KokunoYumeto/chinese-mathematical-classics). |

## Other works on the book

- Jeong Hae-nam and Heo Min, *Gusuryak*, two volumes, Seoul: Kyowoo, 2006: a translation into Korean. It was not used here.
- Ko-Wei Lih, [A Remarkable Euler Square before Euler](https://doi.org/10.4169/002557010X494805), *Mathematics Magazine* 83 (2010), 163–167.
- Cho Hee-young, on the *Gusuryak* and the study of image and number, [*Korean Studies Quarterly* 40 (2017), 105–132](https://doi.org/10.25024/ksq.40.1.201703.105), in Korean.
- [arXiv:1812.02202](https://arxiv.org/abs/1812.02202), on Choi's orthogonal Latin squares.
- [Choi Seok-jeong](https://mathshistory.st-andrews.ac.uk/Biographies/Choi_Seok-jeong/) in the MacTutor History of Mathematics Archive.

## To translate the book into another language

Start from `passages.jsonl`. Make a glossary in your language from `glossary.tsv` and `quotations.tsv`, put it in place of ours in [the instruction](translation-20261228/instruction.txt), and change the name of the language there. Give the translator whole chapters, through a batch API if there is one. Then compare every passage with the Chinese, and every number with the calculation.

## The glossary, and an invitation to check it

The words were chosen before the translation and stand in [`glossary.tsv`](glossary.tsv). It does not stand alone: [the Chinese words of all our books side by side](https://github.com/KokunoYumeto/modern-latex-manuscripts/blob/main/glossaries/side-by-side/chinese.md) shows where the same word occurs in several of them, what each has for it, and why, where they differ. The old sentences that show what the words meant are in [`quotations.tsv`](quotations.tsv). All our glossaries stand together in [one collection](https://github.com/KokunoYumeto/mathematical-glossaries), where you can [look up a word](https://kokunoyumeto.github.io/mathematical-glossaries/) in all of them.

Nobody behind these editions is an expert on the language. They were made by a person who checks whether things make sense, and by AI models that know something about the language and about the mathematics. If you know better, please tell us in an [issue](https://github.com/KokunoYumeto/gusuryak/issues): a word that is wrong or should be chosen differently, a mistake, a better way to do this. One line is enough.

## Rights

The work is in the public domain. Where we hold rights in the AI-produced transcription, punctuation, translation, drawings, and typesetting, they are dedicated to the public domain under [CC0 1.0](LICENSE). The outlines in `reader/glyphs.tex` come from the fonts Noto Serif CJK (SIL Open Font License 1.1, whole text at the top of the file) and Jigmo (CC0). This edition is published for educational, non-profit purposes, and we claim no rights we do not hold. If you hold rights in this work and object to its publication here, please open an [issue](https://github.com/KokunoYumeto/gusuryak/issues) and we will take it down.

Coordination: Floris Alderliefste. Corrections and better words are welcome, as an issue.

## 한국어

최석정(崔錫鼎, 1646–1715)의 『구수략』(九數略, 1700년경) 전문을 국립중앙도서관 소장 목판본에서 옮겨 적고, 산대 그림과 표와 도형을 새로 그리고, 영어로 옮긴 판입니다. 모든 문제와 마방진은 다시 계산하여 확인했고, 목판이 닳아 획이 사라진 글자와 원본의 잘못은 따로 목록에 적었습니다. 읽기와 번역과 편집은 인공지능이 하였습니다. 잘못된 곳을 찾으시면 [이슈](https://github.com/KokunoYumeto/gusuryak/issues)로 알려 주십시오.
