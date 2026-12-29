# -*- coding: utf-8 -*-
"""The request for the translation of the Gusuryak (九數略): the prompt approved on 24 December 2026 (word for word from classics/voice24/talk/jiuzhang_01.txt), with this book, its words, and its passages.
  python -B -X utf8 tr/req.py [make [NAME]]      writes tr/requests/gusuryak_NN.txt, tr/instructions.txt, tr/NAME.jsonl (default gusuryak), tr/index.json; sends nothing
Claude Opus 5.6 at effort max, 28 December 2026"""
import csv, json, re, sys; from pathlib import Path
R = Path(__file__).resolve().parent.parent; sys.path[:0] = [str(R / 'gloss')]
OLD = open('jiuzhang_01.txt', encoding='utf-8').read()
BOOK = """THE BOOK
This is the Gusuryak, Outline of the Nine Numbers (九數略), which Choi Seok-jeong (崔錫鼎, 1646–1715) wrote in Korea about 1700. He was a scholar of the Changes and one of the leading statesmen of Joseon, several times its chief minister, and he put into one book how people around him reckon and what numbers are. Everything is ordered by the Changes as Shao Yong had thought them on: adding and taking away are the two modes; adding, taking away, multiplying, and dividing are the four images, sun, moon, stars, and the starless sky; and every later method comes from these by one more division, down to the rule of three, whose four numbers he calls sun, moon, stars, and starless sky as well. Three are given and the fourth is hidden. Part A has the numbers and their places, the rods, the tables, the working of every method, and fractions; Part B twelve of the sixteen methods of the four images with their problems, many from Yang Hui, Zhu Shijie, Cheng Dawei, and the Jesuits’ books: the rule of three, squares and roots, sharing, right triangles, and measuring with square and gauge; Part C the last four, series, piles, excess and shortfall, and equations, and what the Nine Chapters were and who has been good at reckoning, in China and in Korea; Part D written reckoning, the abacus, Napier’s strips, and charts of numbers, magic squares and circles, many of them his own. He explains patiently, for people who sit with a bundle of rods before them, and he likes it when two things turn out to be the same."""
NAMES = 'Choi Seok-jeong 錫鼎, who says his own name where a Chinese writer says “I, your servant”; Confucius for 子 and 孔子; the Yellow Emperor; Da Nao 大撓, Rong Cheng 容成, Li Shou 隷首, Ling Lun 伶倫; Yao for 放勛; Yu the Great; the Duke of Zhou; Yan Yuan and Zigong; Shao Yong for 邵子 and 邵堯夫; Master Cheng 程子; Zhu Xi for 朱子 and 朱夫子; Cai Yuanding and his son for 蔡季通父子; Sima Qian, Yang Xiong, Zhang Heng, Zheng Xuan, Zu Chongzhi, Liu Hui, Kong Yingda, Wang Pu, Hu Yuan; Luoxia Hong, Guo Pu, Li Chunfeng, Yixing; Ji Ran, Cao Yuanli, He Zhi, Liu Yan; Yang Hui 揚輝; Zhu Shijie; Cheng Dawei; Li Zhizao; Yelü Chucai; Matteo Ricci 利瑪竇; Adam Schall 湯若望; Giacomo Rho 羅雅谷; Zhuge Liang, the Martial Marquis. Korean names in their Korean form: Choe Chiwon 崔致遠 of Silla, Nam Chungyeong Jae 南忠景在, Hwang Ikseong Hui 黄翼成喜, Seo Munkang Gyeongdeok 徐文康敬德, Yi Hwang 李滉, Yi I 李珥, Kim Sijin 金始振, Yi Gwan 李慣, Im Jun 任濬, Bak Yul 朴繘, Gyeong Seonjing 慶善徵; Joseon, Silla'
TITLES = [('易, 周易', 'the Changes'), ('易大傳', 'the Great Commentary on the Changes'), ('毛詩', 'Mao’s Songs'), ('尙書', 'Documents'), ('洪範', 'the Great Plan'), ('陰符經', 'Classic of the Hidden Accord'), ('法言', 'Model Sayings'), ('綱目', 'Outline and Details'), ('邵子全書', 'Complete Works of Master Shao'), ('朱子大全', 'Great Collection of Master Zhu'), ('易學啓蒙', 'Introduction to the Study of the Changes'), ('大學或問', 'Questions on the Great Learning'), ('經世', 'Shao Yong’s Ordering the World'), ('九章, 九章筭經', 'Nine Chapters'), ('七改筭', 'Reckoning Seven Times Revised'), ('啓蒙, 筭學啓蒙', 'Introduction, Introduction to Mathematical Studies'), ('統宗, 筭法統宗, 筭學統宗', 'Comprehensive Methods, Comprehensive Methods of Calculation'), ('筭寶', 'Treasury of Calculation, by Yang Hui'), ('乗除筭', 'Multiplying and Dividing'), ('摘竒筭法', 'Choice Strange Methods of Calculation'), ('田畝比類', 'Fields and Their Kinds'), ('詳明筭法', 'Detailed and Clear Methods of Calculation'), ('天學初函, 天學', 'First Collection of the Learning of Heaven, Learning of Heaven'), ('籌筭', 'Reckoning with Strips'), ('嘿思集', 'Collection of Silent Thoughts'), ('大典', 'the Great Code of Joseon')]
OWN = [  # word | what the author says about it
 ('體/用', '日月為體數，星辰為用數；陰陽之純者為體，其錯者為用也。體為賓，用為主。'), ('步乗/影筭', '步乗者，陽之正，揚輝謂之相乗，俗稱影筭。'), ('元數/法數', '乗法，為主者，元數也；所乗者，法數也；所得者，積數也。除法，為主者，法數也；所除者，實數也；所求者，商數也。'),
 ('命之/命分', '命之，謂以法為母，以實為子，命為幾何分之幾何也。'), ('求一', '求一者，乗除之變也。'), ('雙一', '雙一者，加减之變也。'), ('準乗/準除', '此法以用數準體數，求乗得之數，故名曰準乗，本名異乗同除。'), ('交準/反準', '準乗之法，星不及日則辰不及月，星過于日則辰過于月，夫是之謂交準；準除之法，星不及日則辰過于月，星過于日則辰不及月，夫是之謂反準。'),
 ('準/準表', '辰為月之景，隱數為法數之景，故以法數為準表。'), ('合準/重準', '其有諸數參會，難以一例推究者，或用合準，或用重準。'), ('較/較衰/借衰', '借衰者，數有隐賾，非衰分所可得，則別借虛數以類徵之，即子母之變數也。'), ('子母準乗/勾股準除', '凡物數之大小不齊者，必權其子母而列衰以相準，故名曰子母準乗。'),
 ('盈虛較乗/正負較除/較乗/較除', '凡物數之隱奧難明者，必列母而互不察其盈虛，而或併或減，以較數求其乗數之實，故名曰較乗。凡物數之錯糅不分者，必列母以互乗，明其正負，而一加一減，以較數求其除數之端，故名曰較除。'), ('借一筭/借筭', '方乗，借一筭為首率，以首率乗三率得二率，是為演筭；復以三率乗之，得四率。'),
 ('超加/超位', '凡超位加，必審其母，如超二、超三，各以所超為母。'), ('借盈/虛數', '借盈者，數有雜互，非盈朒所可推，則疊借他數以互徵之，即盈虛之變數也。'), ('綱數/目數', '右為目數，左為綱數，夫綱而妻目也。'), ('直影/倒影/直度/倒度', '直影者，繩在乙丙界內，即勾影也，如立表地中，影落地面者是。')]
UNITS_OLD = 'Units stay in pinyin: bu, chi, cun, li, zhang, mu, qing, hu, dou, sheng, jin, liang, zhu, dan, jun, pi.'
UNITS_NEW = 'Units and the names of high numbers stand in their Korean reading, as in the list, also in the plural: bo, cheok, chon, pun, li (釐, 厘), ho, sa, hol, jang, ri (里), myo, gyeol, bu, sok, pa, gok, seok, du, seung, hap, jak, cho, chwal, gyu, geun, nyang, jeon, su, pil, dan, gwan, mun; eok, jo, gyeong. Coins (錢 where it means money, 文 where coins are counted): “coins” or “mun”.'
MARK_OLD = 'every mark like {{B:a12}} or {{T5: $x^2$}} (write {{T5}}) appears'
MARK_NEW = 'every mark like {{S1: 71, 77, 83, 89}}, a row of numbers (write {{S1}}), every circle ○, which divides two parts of a paragraph, every ¶, and every sign ‖ and | , which divide the rows and the cells of a table, appears'
AFTER = """ A fraction 三之二 is 2/3 (the denominator stands first) and 七零五之四 is 7 4/5. In a table in words the entries are divided as in the original; 一為主，加一得二，加二得三 is “With 1 as the host: add 1, it makes 2; add 2, it makes 3”. The rhymes of the multiplication and the division table stay rhymes, in words: one two makes two; three four twelve; two one, fill it up to five; meet two, move up and make ten. The lines of a verse are divided by “ / ” in your English; they need no rhyme. 右圖 and 右 point to what stands before, on the right in the old book: “the diagram before this”, “these”."""
LABEL = dict(T='title line', H='heading', S='heading', R='table of the four rates', G='table', L='list', V='verse', C='caption')


def quotes():
    G = {}
    for r in csv.DictReader(open(R / 'gloss/quotes.tsv', encoding='utf-8', newline=''), delimiter='\t', quoting=csv.QUOTE_NONE): G.setdefault(r['word'], []).append('  %s（%s）' % (r['quotation'], r['who and where']))
    return '\n\n'.join(w + '\n' + '\n'.join(q) for w, q in G.items())
def technical():
    import terms; own = dict(OWN); a = []; used = set()
    for g, L in terms.G:
        a.append('-- ' + g)
        for zh, en, note in L:
            a.append('%s -> %s%s' % (zh.replace('/', '；'), en, '   (%s)' % note if note else ''))
            if zh in own: used.add(zh); a.append('  ' + own[zh] + '（崔錫鼎）')
    assert used == set(own), set(own) - used
    return '\n'.join(a)
def instructions():
    s = OLD[:OLD.index('#################### USER')]; i, j = s.index('THE BOOK\n'), s.index('THE GLOSSARY\n'); l = s.index('Two examples.'); m = s.index('神\n', j)
    s = s[:i] + BOOK + '\n\n' + s[j:m] + quotes() + '\n\nTECHNICAL WORDS\nWhat the author himself says about them, and the English that our edition uses for them.\n\n' + technical() + '\n\nTitles: ' + '; '.join('%s: %s' % t for t in TITLES) + '\n\n' + s[l:]
    a = 'Names stand in the form usual in English (Baoxi, the Yellow Emperor, Li Shou, the Duke of Zhou, Zhang Cang, Geng Shouchang).'; assert s.count(a) == 1; s = s.replace(a, 'Names stand in the form usual in English (%s).' % NAMES)
    a, b = 'Everything in \\\\Com{...} is small print', 'Everything in \\Com{...} is small print'; assert s.count(a) + s.count(b) == 1
    s = s.replace('\\\\Com{', '\\Com{'); a = '\n\nTHE INPUT\n'; assert s.count(a) == 1; s = s.replace(a, AFTER + a)
    for a, b in ((UNITS_OLD, UNITS_NEW), (MARK_OLD, MARK_NEW)): assert s.count(a) == 1, a; s = s.replace(a, b)
    a = 'and with the author and the place in round brackets, which you do not translate.'; assert s.count(a) == 1, a
    s = s.replace(a, 'and with the place or the kind of the paragraph in round brackets, which you do not translate. The boards of rods, the drawings, and the charts stand between the paragraphs in the book and are not in the input; (board) shows where one stands. The old print has no punctuation; the marks are ours and can be wrong.')
    return s.rstrip() + '\n'
def circles(u, s):
    """the circle that divides (○) and the zero (〇)"""
    return s if u == 541 and '〇適足' in s and s.count('〇') == 1 else re.sub('(^|[。？〔〕」¶法實長母子數高乗同著進，])〇', r'\1○', s) if u != 541 else re.sub('(?<=[實數])〇|(?<=。)〇', '○', s)
def text(x, P):
    """a passage as it goes to the translator: small print as \\Com{...}, rows of numbers as marks, the dividing circle as ○"""
    s = P.get(str(x['u']), x['zh']); k = [0]
    def f(m):
        k[0] += 1; v = m[2]; return '{{S%d: %s}}' % (k[0], v + ' in rods' if not m[1] else v.replace(' ', ', ') if m[1] == 'S' else ' over '.join(v.split('/')))
    s = re.sub(r'\{(?:([SA]):)?([^}]*)\}', f, s); s = re.sub(r'\s*\|\s*', ' | ', s) if x['kind'] in 'RGL' else s
    return circles(x['u'], s).replace('〔', '\\Com{').replace('〕', '}').strip()


STARTS = {1, 75, 148, 177, 283, 370, 425, 487, 567, 610, 675}      # first passages of the requests
def make(name='gusuryak'):
    A = json.load(open(R / 'tr/units.json', encoding='utf-8')); P = json.load(open(R / 'tr/pointed.json', encoding='utf-8')); ins = instructions()
    (R / 'tr/instructions.txt').write_text(ins, encoding='utf-8', newline='\n'); B = []
    for x in A:
        if x.get('kind') == 'X': continue
        if x.get('u') in STARTS: B.append([])
        B[-1].append(x)
    out, idx, sent = [], {}, {}; (R / 'tr/requests').mkdir(exist_ok=True)
    for f in (R / 'tr/requests').glob('*.txt'): f.unlink()
    for k, L in enumerate(B, 1):
        c = '%s_%02d' % (name, k); b = []; h = [None, None]
        for x in L:
            if 'board' in x: (b.append('(board)') if not b or b[-1] != '(board)' else None); continue
            sent[x['u']] = text(x, P); b.append('[P%04d] %s%s' % (x['u'], '(%s) ' % LABEL[x['kind']] if x['kind'] in LABEL else '', sent[x['u']]))
        U = [x['u'] for x in L if 'u' in x]; u = 'THE TEXT\n\n' + '\n\n'.join(b) + '\n\nEND OF THE TEXT\n\nTranslate every one of these %d paragraphs, each under its own number.\n' % len(U)
        (R / 'tr/requests' / (c + '.txt')).write_text(u, encoding='utf-8', newline='\n'); idx[c] = U
        out.append(json.dumps({'custom_id': c, 'method': 'POST', 'url': '/v1/responses', 'body': {'model': 'gpt-6.2-sol', 'reasoning': {'effort': 'max'}, 'instructions': ins, 'input': [{'role': 'user', 'content': [{'type': 'input_text', 'text': u}]}], 'max_output_tokens': 128000}}, ensure_ascii=False))
        print(c, len(U), 'paragraphs', sum(len(sent[u]) for u in U), 'characters', 'P%04d to P%04d' % (U[0], U[-1]), '|', sent[U[0]][:24])
    (R / 'tr' / (name + '.jsonl')).write_text('\n'.join(out) + '\n', encoding='utf-8', newline='\n'); json.dump(idx, open(R / 'tr/index.json', 'w'), indent=0); json.dump({str(u): t for u, t in sent.items()}, open(R / 'tr/sent.json', 'w', encoding='utf-8', newline='\n'), ensure_ascii=False, indent=0)
    try:
        import tiktoken; e = tiktoken.get_encoding('o200k_base'); a = len(e.encode(ins)); t = [len(e.encode((R / 'tr/requests' / (c + '.txt')).read_text('utf-8'))) for c in idx]; print(a, 'tokens of instructions,', sum(t), 'of text,', a * len(t) + sum(t), 'in all')
    except Exception as err: print(len(ins), 'characters of instructions', repr(err)[:80])


if __name__ == '__main__':
    if 'make' in sys.argv: make(*sys.argv[2:3])
    else: print(instructions())
