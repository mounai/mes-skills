"""Règle chaque page de séance du registre : taille du texte si elle déborde, nombre de lignes d'écriture pour remplir la feuille.
python3 ajuster-registre.py registre.pdf registre.docx.json lignes.json"""
import json, os, re, sys, pdfplumber
pdf, plan, out = sys.argv[1:4]; P = json.load(open(plan)); L = json.load(open(out)) if os.path.exists(out) else {}
LIMITE, H = 841.9 - 30 - 26, 19.0  # bas utile moins une réserve pour les écarts entre Word et LibreOffice
with pdfplumber.open(pdf) as d:
    pages = d.pages; ecart = 0; mod = 0
    print('pages', len(pages), 'prévues', P['total'])
    txt = [re.sub(r'\s', '', p.extract_text() or '') for p in pages]
    pos, k = {}, 0
    for s in P['seances']:
        c = s['code'].replace(' ', '')
        while c not in txt[k][:60]: k += 1
        pos[s['i']] = k; k += 1
    S = P['seances']
    for q, s in enumerate(S):
        a = pos[s['i']]; cur = L.get(str(s['i']), {'n': 3}); suite = S[q + 1] if q + 1 < len(S) else None
        deborde = (pos[suite['i']] - a > suite['page'] - s['page']) if suite else len(pages) - a > P['total'] - s['page'] + 1
        if deborde: cur = {'n': 3, 'z': cur.get('z', 17) - 1, 'max': 1}; mod += 1; print('déborde', s['code'], a + 1, cur)
        else:
            bas = max(o['bottom'] for o in pages[a].rects + pages[a].lines if o['bottom'] < 812); plus = int((LIMITE - bas) // H)
            if cur['n'] + plus >= 8 and cur.get('z', 17) < 19 and not cur.get('max'): cur = {'n': 3, 'z': cur.get('z', 17) + 1}; mod += 1
            elif cur['n'] + plus < 3 and cur.get('z', 17) > 16: cur = {'n': 3, 'z': cur.get('z', 17) - 1, 'max': 1}; mod += 1
            elif plus: cur = {**cur, 'n': max(2, cur['n'] + plus)}; mod += 1
        L[str(s['i'])] = cur
json.dump(L, open(out, 'w')); print('pages modifiées', mod, 'lignes min', min(v['n'] for v in L.values()), 'max', max(v['n'] for v in L.values()))
