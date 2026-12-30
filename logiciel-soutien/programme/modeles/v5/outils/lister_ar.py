"""Liste numérotée des textes à traduire : python3 outils/lister_ar.py sortie n… ; puis reponse : python3 outils/lister_ar.py + liste.json traduit.txt ar/fichier.tsv"""
import json, sys, re
if sys.argv[1] == '+':
    L = json.load(open(sys.argv[2])); out = open(sys.argv[4], 'a', encoding='utf8'); vu = set()
    for l in open(sys.argv[3], encoding='utf8'):
        m = re.match(r'(\d+)(!?)\t?\s*(.*)', l.rstrip('\n'))
        if not m or not m[3]: continue
        i = int(m[1]); k, e = L[i]; k = e if m[2] else k
        if k.count('‖') != m[3].count('‖'): print('morceaux', i, k, '=>', m[3])
        if '#' in k and '#' in m[3] and not re.search(r'#\d', m[3]) and k.count('#') != m[3].count('#'): print('nombres', i, k, '=>', m[3])
        if '#' in k and '#' not in m[3]: print('sans #', i, k, '=>', m[3])
        out.write(f'{k}\t{m[3]}\n'); vu.add(i)
    print(len(vu), 'traduits ; manquent', [i for i in range(len(L)) if i not in vu][:80]); sys.exit()
V = {}
for n in sys.argv[2:]:
    for l in open(f'/tmp/w/ar/m{n}.json'): k, e = json.loads(l); V.setdefault(k, e)
L = [[k, e] for k, e in V.items()]; json.dump(L, open(sys.argv[1], 'w'), ensure_ascii=False)
for i, (k, e) in enumerate(L): print(f'{i} {k}' + (f'  [{", ".join(re.findall(r"[0-9]+(?:,[0-9]+)?", e))}]' if e != k and k.count('#') < 4 else ''))
