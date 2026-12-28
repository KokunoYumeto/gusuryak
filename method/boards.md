# The counting boards and tables of the *Gusuryak*

The *Gusuryak* (九數略) is a Korean book of arithmetic by Choi Seok-jeong, about 1700, printed from woodblocks in Chinese. Its running text has been typed. You type only what stands in it as a board, a table or a scheme: numbers laid out in counting rods, tables of numbers, crossed schemes, lattices for multiplying, the rods of Napier, the abacus. From your lines the boards are drawn anew for the edition, so every sign and its place counts. Another reader does the same pages without seeing yours.

## How to work
1. Open two files with Read calls in one message: this one and your list. The list gives your pages in groups; every page has two pictures, its upper half and its lower half (they overlap a little), and the text of the columns as it was typed.
2. Open the pictures of the first group with Read calls in one message. Then, in one and the same message, write the file of this group and open the pictures of the next one. Go on to the last group. No scripts, no other files, no second pass.
3. The picture is the only source. You can see that a board is a calculation; use this only to know where to look twice. What is printed is typed, also where it is wrong, and then a note says so.
4. When everything is written, answer with one line: how many pages, how many boards.

## Form of the answer
```
=====PAGE B056=====
BOARD 1 | cross | columns 5-9 | what it is, in a few English words
lines of the board
NOTE | one line for each remark: doubtful sign, damage, evident misprint
BOARD 2 | ...
=====END=====
```
A page can have several boards. Columns are counted from the right edge of the page (nine to a page). Two boards side by side, or one above the other, are two boards. A page whose board turns out to be plain text gets the line `no board`.

**In all boards: rows from top to bottom, and in a row the cells from LEFT to RIGHT, as they stand in the picture, separated by ` | `. An empty cell is `.`.** Every row of a board has the same number of cells.

## Signs
- Rods stand in braces, one digit in ordinary figures for each place: `{7}`. Units, hundreds, ten thousands are upright rods, tens and thousands lying ones. One to five rods side by side are 1 to 5; a rod across one to four others adds five. A circle is `{0}`. Count the rods. A slanting stroke through a digit makes the number negative: `{-7}`.
- A number whose places stand side by side and that is NOT aligned with numbers above or below it is one cell: `{25}`, `{-209}`.
- Characters are typed as they are printed: 〇 一 二 廿 卅 商 實 餘實. A number written with the digits side by side, `一六` or `四八〇〇`, is one cell, its digits from left to right.
- Words printed under or beside a number belong to its cell, behind the number: `{185} 價正`. Small characters in two half columns: `(right half/left half)`.
- What cannot be read for certain gets `?` directly behind it.

## Kinds of boards
**rods**: a calculation laid out in rods, where the places of the numbers stand under one another. Every place is a cell of its own, so that what stands above and below one another in the print stands in the same column. The label stands where it is printed, left or right.
```
BOARD 1 | rods | columns 2-5 | division 74589 by 345, first step
商 | . | . | {2} | . | .
實 | {7} | {4} | {5} | {8} | {9}
法 | {3} | {4} | {5} | . | .
```
**grid**: any other table of numbers or words, in rods or in characters; also the systems of equations with a right, a middle and a left column, and the boxes with 辰 星 日 月.
```
BOARD 3 | grid | columns 6-9 | fifth scheme
左 | 右
{185} 價正 | {-209} 價負
```
A title printed beside such a scheme (第五圖 左右互減得第六圖) is given in a line `TITLE | ...` under the BOARD line. Connecting strokes, brackets and frames are named in a line `LINES | ...` in a few English words.
**cross**: two pairs of numbers with crossing strokes between them. For each side the entries from top to bottom, then what stands between the sides:
```
BOARD 1 | cross | columns 5-9 | excess and excess
left | 四八〇〇 | 盈 | 七〇〇 | 乗得一百六十八萬
right | 二四〇〇 | 盈 | 二〇〇 | 乗得九十六萬
middle | 減餘五百 | 減餘七十二萬
```
**lattice**: a box divided into cells by slanting strokes. A cell is written `upper/lower`, with nothing on the side that is empty.
```
BOARD 1 | lattice | columns 4-7 | 436 times 62
top | 實四百 | 三十 | 六疋 法
row | 二/四 | 一/八 | 三/六
row | /八 | /六 | 一/二
left | 二萬 | 七千
right | 六十 | 二两
bottom | 〇 | 三十 | 二两
```
What stands above, left, right and below is given from left to right or from top to bottom. A lattice without words at a side leaves that line out.
**bones**: the strips for multiplying (Napier's rods). One line for each strip, from left to right: `strip | the cells from top to bottom, upper/lower`.
**abacus**: one line for each wire, from left to right: `wire | the character below or above it | beads above the bar: how many at the bar, how many away from it | beads below the bar: how many at the bar, how many away from it`. If there is no bar, say in LINES what is drawn.
