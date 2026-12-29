# -*- coding: utf-8 -*-
"""Takes the answers of the translator (GT/raw/gusuryak_out.jsonl), checks every paragraph against what was sent (tr/sent.json) and writes tr/first.json {number: English} and tr/notes.tsv (request, number, kind, words, English, reason).
  python -B -X utf8 tr/take.py [RAW ...]     Reports: paragraphs missing or doubled; marks, circles, rows, cells and small print lost; numbers; lengths; stray characters and commands (tr/faults.tsv).
Claude Opus 5.6 at effort max, 28 December 2026"""
import collections, json, re, sys; from pathlib import Path
R = Path(__file__).resolve().parent.parent; RAW = Path('raw'); sys.path[:0] = ['tr', 'tools']
import importlib.util; S = importlib.util.spec_from_file_location('zs_take', 'take.py'); Z = importlib.util.module_from_spec(S); S.loader.exec_module(Z); safe, english, N = Z.safe, Z.english, Z.N
HAN = '[\u3400-\u9fff\U00020000-\U0003ffff]'
if __name__ == '__main__':
    U = {int(u): t for u, t in json.load(open(R / 'tr/sent.json', encoding='utf-8')).items()}; I = json.load(open(R / 'tr/index.json')); K = {x['u']: x['kind'] for x in json.load(open(R / 'tr/units.json', encoding='utf-8')) if 'u' in x}
    A, C, notes, show = {}, {}, [], []; use = collections.Counter()
    for f in sys.argv[1:] or ['gusuryak_out.jsonl']:
        for l in open(RAW / f, encoding='utf-8'):
            d = json.loads(l); c = d['custom_id']; y = d['response']['body']; t = ''.join(z['text'] for o in y.get('output', []) if o['type'] == 'message' for z in o['content'] if z['type'] == 'output_text'); g = y.get('usage', {}); use.update({k: g.get(k, 0) for k in ('input_tokens', 'output_tokens')}); use['thinking'] += (g.get('output_tokens_details') or {}).get('reasoning_tokens', 0)
            if y.get('status') != 'completed' or '=====END=====' not in t: print('##', c, y.get('status'), y.get('incomplete_details'), 'NOT WHOLE')
            body = t.split('=====BEGIN=====')[-1].split('=====END=====')[0]; n = 0
            for m in re.finditer(r'^\[P(\d{4})\][ \t]*(.*(?:\n(?!\[P\d{4}\]).*)*)', body, re.M):
                u = int(m[1]); n += 1
                if u in A: show.append((u, 'twice'))
                A[u] = re.sub(r'\s+', ' ', m[2]).strip(); C[u] = c
            nt = t.split('=====NOTES=====')[-1].split('=====END NOTES=====')[0] if '=====NOTES=====' in t else ''
            for r in nt.strip().split('\n'):
                q = r.split('\t'); notes.append([c, *[s.strip() for s in q]]) if len(q) >= 4 else notes.append([c, '?', r.strip()]) if r.strip() else None
            print(c, n, 'paragraphs,', sum(len(v.split()) for u, v in A.items() if C[u] == c), 'words,', dict(collections.Counter(r[2] for r in notes if r[0] == c and len(r) > 3)), 'missing', [u for u in I[c] if not A.get(u)], 'extra', [u for u in A if C[u] == c and u not in I[c]])
    bad = collections.Counter()
    for u, z in U.items():
        if u not in A: show.append((u, 'missing')); continue
        e = A[u]; F = []; q = re.findall(r'\{\{(S\d+)', z); r = re.findall(r'\{\{(S\d+)', e)
        if collections.Counter(q) != collections.Counter(r): F.append('marks %s for %s' % (r, q))
        if re.search(r'\{\{S\d+[^}]', e): F.append('mark written out')
        for a, w in (('\\Com{', 'small print'), ('○', 'circles'), ('‖', 'rows'), ('|', 'cells'), ('¶', 'paragraphs')):
            if e.count(a) != z.count(a): F.append('%s %d for %d' % (w, e.count(a), z.count(a)))
        if e.count('{') != e.count('}'): F.append('braces')
        if re.search(HAN, e): F.append('characters ' + ''.join(re.findall(HAN + '+', e))[:20])
        if re.search(r'\\(?!Com\{)[A-Za-z(]', e): F.append('command ' + str(re.findall(r'\\(?!Com\{)[A-Za-z(]\w*', e)[:3]))
        if '[' in e: F.append('bracket ' + re.search(r'\[[^\]]*\]?', e)[0][:60])
        zz = re.sub(r'\{\{[^{}]*\}\}', ' ', z); have = english(e); want = collections.Counter(filter(None, map(safe, re.findall('[%s]+' % N, zz)))); lost = sorted(n for n in want if n > 10 and not have[n]); new = sorted(n for n in have if n > 12 and n not in want and n not in (100, 1000))
        if lost: F.append('numbers not in the English %s' % lost)
        if new: F.append('only in the English %s' % new)
        a, b = len(re.sub(r'[^㐀-鿿〇]', '', zz)), len(re.sub(r'\{\{S\d+\}\}|\\Com|[‖|○¶]', ' ', e).split())
        if a > 12 and not .45 < b / a < 1.5: F.append('length %d words for %d characters' % (b, a))
        if F: show.append((u, K[u], ' | '.join(F))); bad.update(s.split()[0] for s in F)
    json.dump({str(u): A[u] for u in sorted(A)}, open(R / 'tr/first.json', 'w', encoding='utf-8', newline='\n'), ensure_ascii=False, indent=0)
    (R / 'tr/notes.tsv').write_text(''.join('\t'.join(r) + '\n' for r in notes), encoding='utf-8', newline='\n'); (R / 'tr/faults.tsv').write_text(''.join('\t'.join(map(str, s)) + '\n' for s in show), encoding='utf-8', newline='\n')
    print(len(A), 'of', len(U), 'paragraphs;', dict(use), '$%.2f' % ((use['input_tokens'] + 5 * use['output_tokens']) / 1e6)); print('faults', dict(bad))
    for s in show[:90]: print('  ', *s)
