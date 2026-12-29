# -*- coding: utf-8 -*-
"""The section "How the English Was Made" for the Gusuryak: what the old books say about some of its words (gloss/quotes.tsv, looked up word for word; our English) and what the translator was asked, as it was sent.
Claude Opus 5.6 at effort max, 28 Dec 2026"""
import csv, re; from pathlib import Path
import compare24
from compare_qimeng import places
R = Path('gusuryak')
CH, AP = "The *Changes*, “%s”", "The *Changes*, “Appended Statements” I"
HAN = "*History of Han*, on pitch pipes and the calendar"
E = {  # beginning of the quotation: (English, who and where)
'數者': ("Numbers are one, ten, a hundred, a thousand, and ten thousand. With them we count things and affairs, and so we follow the pattern of what things are and what is given to them.", HAN),
'易有太極': ("In the changing there is the Great Ultimate. It gives birth to the two modes, the two modes give birth to the four images, and the four images give birth to the eight figures.", AP),
'太極，道之極也': ("The Great Ultimate is the utmost of the Way. … The Great One is the beginning of number.", "Shao Yong (1011–1077), *Looking at Things*, outer chapters"),
'合而言之': ("Speaking of them together, the ten thousand things as one body are one Great Ultimate; speaking of them one by one, every single thing has its own Great Ultimate.", "Zhu Xi (1130–1200), on the *Diagram of the Great Ultimate*"),
'天一地二': ("Heaven one, earth two; heaven three, earth four; heaven five, earth six; heaven seven, earth eight; heaven nine, earth ten.", AP),
'河出圖': ("The River brought up the Chart, the Luo brought up the Writing, and the sages went by them.", AP),
'河圖以五生數': ("In the River Chart the five generating numbers lead the five completing numbers, and each stands on one side with its partner. It holds up the whole for people to see and tells what always is: this is the body of number. In the Luo Writing the five odd numbers lead the four even ones, and each has a place of its own. Here yang is the host and leads yin, and change begins: this is the use of number.", "Zhu Xi, *Introduction to the Study of the Changes*"),
'大衍之數': ("The number of the great expansion is fifty; forty-nine of them are used.", AP),
'參天兩地': ("Three for heaven and two for earth: on this the numbers lean.", CH % "Explaining the Figures"),
'分而為二': ("Divide them into two bundles, for the two; hang up one, for the three; count them off by fours, for the four seasons; put what is left over between the fingers, for the leap month.", AP + ", on the yarrow stalks"),
'形而上者': ("What is above form is called the Way; what has form is called a tool.", AP),
'神而明之': ("To make it come alive and shine is up to the person.", AP),
'探賾索隱': ("To search what is tangled and look for what is hidden, to hook up what is deep and reach what is far.", AP),
'物生而後有象': ("Things are born, and then there are images; after the images they grow; and once they grow there are numbers.", "*Zuo Commentary*, Duke Xi, year 15"),
'太陽為日': ("Greater yang is the sun, greater yin the moon, lesser yang the stars, lesser yin the starless sky. Sun, moon, stars, and starless sky meet, and that is the whole body of heaven.", "Shao Yong, *Looking at Things*, inner chapters"),
'天之體數四': ("Heaven's body has the number four. Three are used, and one is not.", "Shao Yong, *Looking at Things*, outer chapters"),
'辰，天壤也': ("The starless sky is the soil of heaven.", "Zhu Xi, *Classified Conversations*, 2"),
'空無星處': ("The empty places without a star are what one calls the starless sky.", "Zhu Xi, *Classified Conversations*, 23"),
'天地盈虛': ("Heaven and earth are full and empty, and with the times they wane and grow.", CH % "Abundance"),
'損上益下': ("Take away above and add below, and the people's joy has no end.", CH % "Gain"),
'損下益上': ("Take away below and add above, and the way leads upward.", CH % "Loss"),
'君子以裒多益寡': ("So one who is noble takes from where there is much and adds where there is little, weighs things, and gives out evenly.", CH % "Modesty"),
'律取妻': ("A yang pipe takes a wife, and a yin pipe gives birth to a child.", HAN),
'權與物鈞': ("When weight and thing are in balance, the scales are born; the scales swing, and the compass is born; the compass draws round, and the square is born; the square makes corners, and the line is born; the line is straight, and the level is born; and once the level is true, the scales hang even and the weight is in balance.", HAN),
'先其算命': ("First the count and the names.", HAN + ", from a lost book"),
'君子語大': ("Let one who is noble speak of what is great: nothing under heaven can hold it. Let them speak of what is small: nothing under heaven can split it.", "*The Mean in Use*"),
'必也正名乎': ("It would have to be: putting the names right.", "*Analects* 13"),
'斷木為棋': ("Even for cutting wood into playing pieces and shaping leather into a ball there are methods.", "Yang Xiong (53 BC–AD 18), *Model Sayings*"),
'君子慎始': ("One who is noble takes care at the start: off by a hair there, and you miss by a thousand miles.", "*Record of Rites*, “Explaining the Classics”"),
'禮之所尊': ("What is honored in the rites is their meaning. To lose the meaning and set out the numbers is work for the reciters and scribes. So their numbers can be set out, but their meaning is hard to know.", "*Record of Rites*, “One Animal for the Offering outside the City”"),
'宇宙在乎手': ("All space and time lie in the hand, and the ten thousand changes are born from the body.", "*Classic of the Hidden Accord*"),
'往古來今': ("From long ago until what is still to come is called 宙, all time; the four sides, above, and below are called 宇, all space.", "*Huainanzi* (139 BC), “All Customs Are Equal”"),
'夫物之不齊': ("That things are not equal is how things are.", "*Mencius* 3A"),
'吾為之範我馳驅': ("I drove for him as the rules have it, and the whole day he did not hit one bird. I drove for him by tricks, and in one morning he hit ten.", "*Mencius* 3B"),
'千蹊萬徑': ("A thousand tracks and ten thousand paths, and all of them can take you to the capital.", "Zhu Xi, *Questions on the Great Learning*"),
'木與木相摩': ("Rub wood on wood, and it burns; keep metal with fire, and it runs.", "*Zhuangzi*, “Things Outside”"),
'天一生水': ("Heaven's one gives birth to water, and earth's six completes it.", "Zhu Xi, *Introduction to the Study of the Changes*"),
'三曰六藝': ("The third is the six arts: rites, music, archery, driving, writing, and numbers.", "*Rites of Zhou*, the Minister of the Multitude"),
'以鄉三物': ("By the three things of the districts he teaches the people, and those who do well he receives as guests and sends up.", "*Rites of Zhou*, the Minister of the Multitude"),
'吾不試': ("I was never given a post, and so I learned the arts.", "Confucius, *Analects* 9"),
'孔子以詩書禮樂教': ("Confucius taught the *Songs*, the *Documents*, rites, and music. He had some three thousand students, and seventy-two of them had made the six arts their own.", "Sima Qian, *Records of the Historian* (about 90 BC), “The House of Confucius”"),
'朞三百': ("A round year has three hundred and sixty-six days. Fix the four seasons with leap months, and the year is complete.", "*Documents*, “Canon of Yao”"),
'大橈作甲子': ("Da Nao made the cycle of sixty, Qianru made the *lushou*, Rong Cheng made the calendar.", "*Annals of Lü Buwei* (239 BC), “Do Not Do It All Yourself”; what a *lushou* was, nobody knows"),
'玄有二道': ("The Dark has two ways: one rises by threes, and one gives birth by threes.", "Yang Xiong, *The Great Dark*, “Chart of the Dark”"),
'乾道變化': ("The way of Qian changes and transforms, and each thing comes right in what it is and what is given to it.", CH % "Qian"),
'安貞之吉': ("The good that comes of resting in what holds answers to the earth, which has no bounds.", CH % "Kun"),
'天道虧盈': ("Heaven's way takes from the full and adds to the modest.", CH % "Modesty"),
'元者': ("*Yuan* is the first moment in the birth of things.", "Zhu Xi, *Original Meaning of the Changes*"),
'致知在格物': ("To know more, go to the things themselves.", "*The Great Learning*"),
'志於道': ("Set your heart on the Way, hold fast to what you have gained of it, lean on what is humane, and roam in the arts.", "Confucius, *Analects* 7"),
}
OURS = {'數；義': '', '準；䂓；矩；繩；衡': ''}


def quoted():
    G = {}
    for r in csv.DictReader(open(R / 'gloss/quotes.tsv', encoding='utf-8', newline=''), delimiter='\t', quoting=csv.QUOTE_NONE): G.setdefault(r['word'], []).append((r['quotation'], r['who and where']))
    return G


def english(q):
    k = max((b for b in E if q.startswith(b)), key=len); return E[k]


def text(w, n):
    import classics as C; esc = compare24.esc; T = compare24.TITLE['gusuryak']
    o = [r"\clearpage\Drop{voice}{0}{%s}" % T, r"\Banner{EDITORIAL APPENDIX \quad / \quad %d}{%s}" % (n, T),
      r"\noindent We know of no older English translation of the whole book. For some of the magic squares and circles of the last part there is a public project on GitHub, \href{https://github.com/gg582/gusuryak-translation}{gusuryak-translation} by gg582 (2026), with explanations, transcriptions, and reconstructions of the charts in English and Korean. It has an English translation, made by way of Korean, of the words that stand here in \Go{u-gusuryak-025.46}{25.46}, on the chart in the shape of a tortoise shell. We learned of it when our English was finished; its texts on the last charts were then read beside ours and beside the print, and nothing had to be changed.\par",
      r"\noindent Liu Guan-Ming and Ying Jia-Ming translate the opening paragraphs of the book (here \Go{u-gusuryak-003.1}{3.1} to \Go{u-gusuryak-003.3}{3.3}) and parts of what Choi says beside three of his squares of nine (\Go{u-gusuryak-025.66}{25.66} to \Go{u-gusuryak-025.70}{25.70}), in a paper on how he may have made them: \emph{Choi Seok-Jeong's Mathematical Innovations and the Early Developments of Orthogonal Latin Squares} (2026). We read it, too, when our English was finished, and the two agree. Where we have the Way, the River Chart, the Great Ultimate, body and use, they have the Dao, the River Diagram, the Supreme Ultimate, essence and function. They find, as we do, that two numbers of the yin square of nine in \Go{u-gusuryak-025.17}{25.17} have changed places. In the yin chart of pairs in \Go{u-gusuryak-025.66}{25.66} they exchange five pairs of cells. The sums that Choi gives for this chart, 90 and 30, are right in the print as it stands; after the exchange the first digits by themselves and the second digits by themselves have equal sums in every line as well, 45 and 15. That may be what he meant. Kim Sung Sook and Khang Mee Kyung (2010) report from the Korean translation a shorter repair, with three exchanges; it mends every line but two columns. Our chart follows the print.\par",
      r"\noindent Jeong Hae-nam and Heo Min put the whole book into Korean (\emph{Gusuryak}, two volumes, Seoul: Kyowoo, 2006). We had no copy of their translation. The sentences that Jeong quotes from it in his papers of 2009 and 2010 say the same as ours.\par",
      r"\Subhead{What the old books say about some of the words}", r"\noindent Choi Seok-jeong speaks in the words of the books that everybody around him knew by heart, above all those of the \emph{Changes} and of Shao Yong and Zhu Xi. The translator had these sentences in Chinese beside the text. Here they are with our English.\par"]
    for k, Q in quoted().items():
        go = ", ".join(r"\Go{u-%s}{%s}" % (u, '.'.join(C.label(u))) for u in places(w, k.split('；'))[:4]) if len(k) > 1 else ''
        o.append(r"\par\addvspace{6pt}\Needspace{4\baselineskip}\noindent{\color{Ink}%s}%s%s\par\nobreak" % (k, r"\enspace " + go if go else "", r"\enspace\emph{%s}" % OURS[k] if OURS.get(k) else ""))
        for q, _ in Q: e, s = english(q); o.append(r"{\small\hangindent=1.3em\hangafter=0\noindent %s\ %s {\footnotesize(%s)}\par}" % (q, esc(e), esc(s)))
    I = (R / 'tr/instructions.txt').read_text(encoding='utf-8'); told = [x for x in I[:I.index('THE BOOK')].split('\n') if x.strip()]; ex = I[I.index('HOW EXACT') + 10:I.index('Numbers stand in figures')].strip().split('\n')
    o += [r"\Subhead{What the translator was asked}", r"\noindent The whole book was translated by an AI model, OpenAI's GPT-6.2 Sol, at its highest effort. It was given the Chinese in whole paragraphs, the quotations above, the glossary of this edition, and rules. It was first told this:\par", r"\smallskip\begingroup\small\setlength\parskip{2pt}"]
    o += [r"\noindent %s\par" % esc(x) for x in told] + [r"\endgroup\smallskip", r"\noindent And about exactness:\par", r"\smallskip\begingroup\small\setlength\parskip{2pt}"] + [r"\noindent %s\par" % esc(x) for x in ex] + [r"\endgroup\smallskip"]
    o.append(r"\noindent The whole instruction is in the \href{https://github.com/KokunoYumeto/gusuryak}{project's repository}.\par")
    return re.sub(r"(?<!\d)(\d),(\d{3})(\s*(?:--|–)\s*)(\d),(\d{3})(?!\d)", r"\1\2\3\4\5", "\n".join(o) + "\n")      # life dates have no comma
