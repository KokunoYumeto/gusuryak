# -*- coding: utf-8 -*-
"""Punctuation of the Gusuryak by a helper, checked by program (as for Zhu Shijie).
  python -B -X utf8 tr/point.py make       tr/point/in_NN.txt (about 3,500 characters each), tr/point/LIST.md
  python -B -X utf8 tr/point.py check      tr/point/out_NN.txt: the same characters in the same order? then tr/pointed.json {number: text}
Claude Opus 5.6 at effort max, 28 December 2026"""
import json, re, sys; from pathlib import Path
R = Path(__file__).resolve().parent; O = R / 'point'; MARK = '。，、：；？！「」『』《》¶'; bare = lambda s: re.sub('[%s ]' % MARK, '', s)
U = [x for x in json.load(open(R / 'units.json', encoding='utf-8')) if 'u' in x]; W = [x for x in U if x['kind'] in 'PQWNM' or x['kind'] in 'SHC' and re.search('〔[^〕]{9,}〕', x['zh'])]
if __name__ == '__main__':
    if sys.argv[1] == 'make':
        O.mkdir(exist_ok=True); g, k, n, names = [], 1, 0, []
        for x in W + [None]:
            if g and (x is None or n + len(x['zh']) > 3500): (O / ('in_%02d.txt' % k)).write_text('\n'.join(g) + '\n', encoding='utf-8', newline='\n'); names.append(k); g, n, k = [], 0, k + 1
            if x: g.append('[P%04d] %s' % (x['u'], x['zh'])); n += len(x['zh'])
        b = O.as_posix(); (O / 'LIST.md').write_text('# Files\n\n' + ''.join('- read `%s/in_%02d.txt`, write `%s/out_%02d.txt`\n' % (b, k, b, k) for k in names), encoding='utf-8', newline='\n'); print(len(W), 'passages', len(names), 'files', sum(len(x['zh']) for x in W), 'characters')
    else:
        G = {}
        for f in sorted(O.glob('out_*.txt')):
            for m in re.finditer(r'^\[P(\d{4})\] ?(.*)$', f.read_text('utf-8').replace('\r', ''), re.M): G[int(m[1])] = m[2].strip()
        D = {x['u']: x['zh'] for x in W}; bad = [u for u in D if u in G and bare(G[u]) != bare(D[u])]; miss = [u for u in D if u not in G]; extra = [u for u in G if u not in D]
        json.dump({str(u): G[u] for u in sorted(G) if u in D and u not in bad}, open(R / 'pointed.json', 'w', encoding='utf-8', newline='\n'), ensure_ascii=False, indent=0); print(len(G), 'of', len(D), '| other characters', bad[:40], '| missing', len(miss), miss[:20], '| not asked for', extra[:10])
        for u in bad[:25]:
            a, b = bare(D[u]), bare(G[u]); i = next((i for i in range(min(len(a), len(b))) if a[i] != b[i]), min(len(a), len(b))); print('  ', u, a[max(0, i - 8):i + 10], '|', b[max(0, i - 8):i + 10])
