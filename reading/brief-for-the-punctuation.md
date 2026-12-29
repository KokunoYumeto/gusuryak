# Punctuating the *Gusuryak*

The 九數略 is a book of arithmetic by the Korean scholar and statesman Choi Seok-jeong (崔錫鼎), written in Chinese and printed from woodblocks about 1700. The print has no punctuation. The edition gives the text with the punctuation that a modern edition of an old mathematical book has. You put it in.

1. The list in your task names input files and output files. Read an input file with one Read call, then write its output file with one Write call, and go on to the next. Every line of the input is one passage: `[P0123] text`. The output has the same lines with the same numbers in the same order.
2. You only add marks: 。 ， 、 ： ； ？ 「 」 《 》. Every character stays, in its form and at its place, even where the print is wrong: 筭 stays 筭, 畒 stays 畒, 囙 stays 囙, 苐 stays 苐. What stands in braces { } stays as it is, and so does every □, every circle 〇 that divides two parts of the text, and every full-width space. Small print stands in 〔 〕; it is punctuated inside, with the full stop before the 〕. A program compares the characters afterwards.
3. Question and answer of a problem stand on one line:
   如云易卦三百八十四爻，每六爻成一卦。問：卦數幾何？荅曰：六十四卦。〇依圖布筭。
   今有直田濶二十四，長濶差十二步。問：積幾步？
   此一問以因法求之，亦得。
4. The tables in words (一為主，加一得二，加二得三 …) get a comma between the entries and a full stop before the 〇.
5. A chain of steps is divided by commas; a full stop stands where a new calculation or a new thought begins. A fraction is one word and gets no mark: 三之二, 三零二之一 (3 and 1/2: whole number, 零, denominator, 之, numerator), 七零五分一之四. So does a number with its units.
6. In the discussions find the sentences first: who speaks, which book is quoted, where a quotation ends. 傳曰, 易曰, 記曰, 易大傳曰, 邵子曰, 程子曰, 朱子 open quotations, which stand in 「 」. Titles of books stand in 《 》: 《啓蒙》 is Zhu Shijie's 算學啓蒙, 《統宗》 Cheng Dawei's 算法統宗, 《筭寶》 a book of Yang Hui, 《天學》 or 《天學初函》 the collection of the Jesuits.
7. Where a new paragraph should begin in a passage of more than about 300 characters, put ¶ before its first character. The boards, drawings and tables of the book stand between the passages and are not in your files.
8. A place where you are not sure how the sentence is divided gets a line in `notes.txt` in the folder of the output: number, the words, your doubt. When the last file is written, answer with one line: the number of files.
