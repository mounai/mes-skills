"""Opérations posées : un même calcul rend la grille (chiffres, retenues, traits) et l'explication de chaque étape."""
import re
from commun import *
from decimal import Decimal
RANG = ['unités', 'dizaines', 'centaines', 'unités de mille', 'dizaines de mille', 'centaines de mille']; DEC = ['dixièmes', 'centièmes', 'millièmes']; UN = ['unité', 'dizaine', 'centaine', 'millier', 'dizaine de mille']
def nb(t): return Decimal(t.replace('\u00a0', '').replace(' ', '').replace(',', '.'))
def fr(v):
    s = str(v); e, _, f = s.partition('.'); e = re.sub(r'\B(?=(\d{3})+$)', ' ', e) if len(e) > 3 else e; return e + (',' + f if f else '')
class Op:
    """cel : (étape, col, rang, texte, genre) ; genre : a terme, r résultat, m retenue, x barré, g gris. pas : [(calcul, phrase)]."""
    def __init__(s, q): s.q, s.cel, s.traits, s.pas, s.ret = q, [], [], [], ''
def poser_op(q):
    q = q.replace('\u00a0', ' ').strip(); m = re.fullmatch(r'([\d ,]+?(?: [+] [\d ,]+?)+)', q)
    if m: return addition(q)
    m = re.fullmatch(r'([\d ,]+?) ([−×÷]) ([\d ,]+)', q)
    if not m: return None
    a, o, b = m[1].strip(), m[2], m[3].strip()
    return soustraction(q, a, b) if o == '−' else (multiplication(q, a, b) if ',' not in a + b else None) if o == '×' else division(q, a, b)
def aligner(ts):
    d = max((len(t.partition(',')[2]) for t in ts)); L_ = []
    for t in ts: e, _, f = t.replace(' ', '').partition(','); L_.append((e, f, d))
    n = max(len(e) for e, _, _ in L_); return d, n, [(e.rjust(n), f.ljust(d, 'z')) for e, f, _ in L_]
def rang(i, d): return DEC[d - 1 - i] if i < d else RANG[i - d]
def addition(q):
    ts = [t.strip() for t in q.split('+')]; O = Op(q); d, n, L_ = aligner(ts); tot = sum(nb(t) for t in ts); W = max(n, len(str(int(tot)))); k = len(ts); c = 0; O.k = k; O.W, O.d = W, d
    ch = lambda j, i: (L_[j][1][d - 1 - i] if i < d else (L_[j][0].rjust(W))[W - 1 - (i - d)])
    for j in range(k):
        for i in range(W + d):
            v = ch(j, i)
            if v != ' ': O.cel.append((0, i, j + 1, '0' if v == 'z' else v, 'g' if v == 'z' else 'a'))
        if d: O.cel.append((0, d - .5, j + 1, ',', 'a'))
    O.signe = '+'; O.traits = [(0, k + 1)]
    if d: O.cel.append((1, d - .5, k + 1, ',', 'r'))
    for i in range(W + d):
        v = [ch(j, i) for j in range(k)]; z = [int(x) for x in v if x not in ' z' and x != ''] ; z0 = z or ([0] if any(x == 'z' for x in v) else []); s_ = sum(z) + c; e = i + 1
        if not z0 and c == 0: break
        av = [str(x) for x in (z0 or [])] + ([str(c)] if c else []); u, c2 = s_ % 10, s_ // 10; dern = i == W + d - 1 or (all(x == ' ' for j in range(k) for x in [ch(j, i + 1)]) if i + 1 < W + d else True)
        O.cel.append((e, i, k + 1, str(u), 'r'))
        if c2 and dern: O.cel.append((e, i + 1, k + 1, str(c2), 'r'))
        elif c2: O.cel.append((e, i + 1, 0, str(c2), 'm'))
        calc = (' + '.join(av) + f' = {s_}') if len(av) > 1 else f'{s_}'
        O.pas.append((f'{rang(i, d).capitalize()} : {calc}', f'J\'écris {s_}.' if dern or not c2 else f'J\'écris {u}, je retiens {c2}.')); c = 0 if dern else c2
        if dern: break
    O.res = fr(tot); return O
def soustraction(q, a, b):
    O = Op(q); d, n, L_ = aligner([a, b]); O.k, O.W, O.d, O.signe = 2, n, d, '−'; O.traits = [(0, 3)]
    A = [L_[0][1][d - 1 - i] if i < d else L_[0][0][n - 1 - (i - d)] for i in range(n + d)]; B = [L_[1][1][d - 1 - i] if i < d else L_[1][0][n - 1 - (i - d)] for i in range(n + d)]
    for j, X in ((1, A), (2, B)):
        for i, v in enumerate(X):
            if v != ' ': O.cel.append((0, i, j, '0' if v == 'z' else v, 'g' if v == 'z' else 'a'))
        if d: O.cel.append((0, d - .5, j, ',', 'a'))
    if d: O.cel.append((1, d - .5, 3, ',', 'r'))
    V = [int(x) if x not in 'z ' else 0 for x in A]; Bv = [int(x) if x not in 'z ' else 0 for x in B]; N = len(V); haut = max(i for i in range(N) if A[i] != ' '); res = nb(a) - nb(b)
    der = len(str(int(res))) + d - 1
    for i in range(N):
        e = i + 1; t = ''; ph = ''
        if V[i] < Bv[i]:
            k = i + 1
            while V[k] == 0: k += 1
            v0 = V[i]; V[k] -= 1; O.cel += [(e, k, 1, '/', 'x'), (e, k, 0, str(V[k]), 'm')]
            for z in range(i + 1, k): V[z] = 9; O.cel += [(e, z, 1, '/', 'x'), (e, z, 0, '9', 'm')]
            V[i] += 10; O.cel.append((e, i, 0, str(V[i]), 'm')); sg = lambda r: rang(r, d)[:-1] if ' de ' not in rang(r, d) else 'unité de mille' if 'unités' in rang(r, d) else 'dizaine de mille'
            ph = f'{v0} − {Bv[i]} : impossible. Je prends 1 {sg(k)}.' + (f' Les zéros deviennent des 9.' if k > i + 1 else '')
        r = V[i] - Bv[i]; vide = all(x in ' ' for x in B[i:]) and False
        calc = f'{V[i]} − {Bv[i]} = {r}' if B[i] != ' ' else f'{V[i]}'
        if i <= max(der, d): O.cel.append((e, i, 3, str(r), 'r')); O.pas.append((f'{rang(i, d).capitalize()} : {calc}', ph or (f'J\'écris {r}.')))
        elif B[i] != ' ' or A[i] != ' ': O.pas.append((f'{rang(i, d).capitalize()} : {calc}', 'Je n\'écris pas ce zéro.'))
    O.res = fr(res); O.verif = f'{O.res} + {b} = {a}'; return O
def multiplication(q, a, b):
    if len(b) > 2: a, b = (b, a) if len(a) <= 2 else (a, b)
    if len(b) > 2 or len(b.replace(' ', '')) > 2: return None
    O = Op(q); A, B = a.replace(' ', ''), b.replace(' ', ''); n = len(A); tot = int(A) * int(B); O.W, O.d, O.signe = len(str(tot)), 0, '×'
    for i, v in enumerate(reversed(A)): O.cel.append((0, i, 1, v, 'a'))
    for i, v in enumerate(reversed(B)): O.cel.append((0, i, 2, v, 'a'))
    O.traits = [(0, 3)]
    if len(B) == 1:
        O.k = 2; c = 0; bb = int(B)
        for i, v in enumerate(reversed(A)):
            p = int(v) * bb; s_ = p + c; dern = i == n - 1; O.cel.append((i + 1, i, 3, str(s_ % 10), 'r')); calc = f'{bb} × {v} = {p}' + (f' ; {p} + {c} = {s_}' if c else ''); c = s_ // 10
            if c and dern: O.cel.append((i + 1, i + 1, 3, str(c), 'r'))
            elif c: O.cel.append((i + 1, i + 1, 0, str(c), 'm'))
            O.pas.append((calc, f'J\'écris {s_}.' if dern or not c else f'J\'écris {s_ % 10}, je retiens {c}.'))
    else:
        O.k = 2; u, z = int(B[1]), int(B[0]); p1, p2 = int(A) * u, int(A) * z * 10; O.traits += [(3, 5)]
        for i, v in enumerate(reversed(str(p1))): O.cel.append((1, i, 3, v, 'r1'))
        for i, v in enumerate(reversed(str(p2))): O.cel.append((2, i, 4, v, 'r2'))
        for i, v in enumerate(reversed(str(tot))): O.cel.append((3, i, 5, v, 'r'))
        O.cel.append((3, 'signe', 4, '+', 'a')); A_ = fr(int(A))
        O.pas = [(f'{A_} × {u} = {fr(p1)}', 'Je multiplie par les unités.'), (f'{A_} × {z * 10} = {fr(p2)}', 'Je multiplie par les dizaines. J\'écris 0 aux unités.'), (f'{fr(p1)} + {fr(p2)} = {fr(tot)}', 'J\'additionne les deux lignes.')]
    O.res = fr(tot); return O
def division(q, a, b):
    if ',' in a + b: return None
    A, b_ = a.replace(' ', ''), int(b.replace(' ', '')); O = Op(q); O.signe = '÷'; O.A, O.B, O.d = A, str(b_), 0; n = len(A); r = 0; qs = ''; ligne = 1; O.div = []; i = 0; e = 0
    while i < n and r * 10 + int(A[i]) < b_ and i < n - 1: r = r * 10 + int(A[i]); i += 1
    prem = True
    while i < n:
        e += 1; v = r * 10 + int(A[i]); k = v // b_; r2 = v - k * b_; O.div.append(dict(e=e, col=i, v=v, k=k, p=k * b_, r=r2, abaisse=None if prem else A[i])); 
        ph = f'{b_} × {k} = {k * b_}. Il reste {r2}.' if k else f'{v} est plus petit que {b_} : j\'écris 0 au quotient.'
        O.pas.append(((f'Dans {v}, combien de fois {b_} ? {k} fois' if prem else f'J\'abaisse {A[i]} : {v}. {k} fois {b_}'), ph)); qs += str(k); r = r2; i += 1; prem = False
    O.quot, O.reste = str(int(qs)), r; O.res = fr(int(qs)) + (f', reste {r}' if r else ''); O.verif = f'{b_} × {fr(int(qs))}' + (f' + {r}' if r else '') + f' = {fr(int(A))}'; return O

CW, RH = 58, 62
def taille(O, cases=False):
    if O.signe == '÷': return (len(O.A) + 1) * 44 + 30 + max(2, len(O.quot)) * 44 + 40, 66 + 96 * len(O.div)
    n = O.W + O.d; return (n + 1) * CW + (30 if O.d else 0), 40 + RH * max(r for _, _, r, _, _ in O.cel if r != 'signe')
RANGS = {0: '1F4FA3', 1: 'C2571A', 2: '6B3FA0', 3: 'A3246B', -1: '0E7C7B', -2: '8A6A00'}   # unités, dizaines, centaines, mille, dixièmes, centièmes (écran seulement)
def dessiner(T, O, cadre=False, vide=False, titres=False):
    """Rend {étape: [objets]}. vide : seulement l'énoncé posé, avec des cases à remplir."""
    G = {}; add = lambda e, *o: G.setdefault(e, []).extend(z for z in o if z is not None); rg = (lambda c, defaut: RANGS.get(int(c) - O.d if c % 1 == 0 else 9, 'A3246B' if c - O.d > 3 else defaut)) if getattr(T, 'couleurs', False) else (lambda c, defaut: defaut)
    if O.signe == '÷':
        u = 44; X = lambda i: 20 + i * u; w = (len(O.A) + 1) * u - 6
        for i, v in enumerate(O.A): add(0, T.texte(X(i), 0, u, 60, v, 34, coul=RANGS.get(len(O.A) - 1 - i, 'A3246B') if getattr(T, 'couleurs', False) else ENCRE, nom=f'Dividende {v}'))
        h = 66 + 96 * len(O.div); add(0, T.trait(w + 14, 2, w + 14, h - 20, BRUN, 3, 'Trait vertical'), T.trait(w + 14, 62, w + 40 + max(2, len(O.quot)) * u, 62, BRUN, 3, 'Trait horizontal'))
        for i, v in enumerate(O.B): add(0, T.texte(w + 26 + i * u, 0, u, 60, v, 34, coul=TEAL, nom='Diviseur'))
        if vide: return G
        q = 0
        for j, s_ in enumerate(O.div):
            y = 66 + j * 96; e, c = s_['e'], s_['col']; add(e, T.texte(w + 26 + j * u, 66, u, 60, str(s_['k']), 34, coul=RANGS.get(len(O.A) - 1 - c, 'A3246B') if getattr(T, 'couleurs', False) else ORANGE, nom=f'Quotient {s_["k"]}'))
            p = str(s_['p'])
            if s_['abaisse'] is not None: add(e, T.texte(X(c), y - 44, u, 52, s_['abaisse'], 30, coul=TEAL, nom='Chiffre abaissé'))
            add(e, T.texte(X(c - len(p)) - 4, y - 6 + 8, u, 46, '−', 26, coul=GRIS, nom='Moins')); [add(e, T.texte(X(c - len(p) + 1 + i), y + 2, u, 46, v, 28, False, nom=f'Produit {v}')) for i, v in enumerate(p)]
            add(e, T.trait(X(c - len(p)) + 6, y + 49, X(c) + u, y + 49, GRIS, 2, 'Barre')); r = str(s_['r'])
            [add(e, T.texte(X(c - len(r) + 1 + i), y + 52, u, 52, v, 30, coul=VERT if j == len(O.div) - 1 else ENCRE, nom=f'Reste {v}')) for i, v in enumerate(r)]
        return G
    n = O.W + O.d; vx = 30 if O.d else 0
    def X(c):
        if c == 'signe': return 0
        if c == O.d - .5: return CW * (1 + O.W) - 2          # la virgule
        return CW * (1 + O.W + O.d - 1 - c) + (vx if c < O.d else 0)
    Y = lambda r: 0 if r == 0 else 40 + (r - 1) * RH
    col = {'a': ENCRE, 'r': VERT, 'm': ORANGE, 'g': 'B5ABA1', 'r1': TEAL, 'r2': ORANGE}
    add(0, T.texte(0, Y(2 if O.k == 2 else O.k), CW, RH, O.signe, 34, coul=BRUN, nom='Signe'))
    if titres:
        for c in range(n): t = (DEC[O.d - 1 - c] if c < O.d else RANG[c - O.d]); add(0, T.texte(X(c), -30, CW, 24, 'cdu'[2 - (c - O.d)] if 0 <= c - O.d < 3 else '1/10' if c == O.d - 1 else '1/100' if c < O.d else 'm', 14, True, rg(c, GRIS), nom=t))
    for e, r in O.traits:
        if e == 0 or not vide: add(e, T.trait(4, Y(r) + 1, CW * (n + 1) + vx, Y(r) + 1, BRUN, 3.5, 'Barre du calcul'))
    if vide:
        for c in range(O.W + O.d): T.rect(X(c) + 14, 6, 30, 30, GRIS_FOND if False else 'EDEDED', 'BDBDBD', 1, nom='Case de retenue') if cadre and c else None
        rr = max(r for _, _, r, _, _ in O.cel)
        for r in ([3] if rr <= 4 and O.k < 3 else [O.k + 1] if O.k >= 3 else [3, 4, 5]): [T.rect(X(c) + 4, Y(r) + 6, CW - 8, RH - 10, BLANC, 'BDBDBD', 1, nom='Case de résultat') for c in range(O.W + O.d)]
    for e, c, r, t, g in O.cel:
        if vide and (e or g == 'x'): continue
        suite = [q[0] for q in O.cel if g == 'm' and q[4] == 'm' and q[1:3] == (c, r) and q[0] > e]      # « 3 » devient « 13 » : une seule retenue visible à la fois
        if suite:
            if getattr(T, 'anime', False): T.sorties.setdefault(suite[0], []).append(T.texte(X(c), Y(r), CW, 40, t, 20, coul=col[g], nom=f'Retenue {t}, provisoire')); G.setdefault(e, []).append(T.sorties[suite[0]][-1])
            continue
        if g == 'g' and vide: continue
        if g == 'x': add(e, T.trait(X(c) + 14, Y(r) + 50, X(c) + 44, Y(r) + 12, ROUGE, 3, 'Chiffre barré')); continue
        add(e, T.texte(X(c), Y(r), CW if t != ',' else vx, RH if r else 40, t, 34 if g != 'm' else 20, coul=col[g] if g == 'g' or not isinstance(c, (int, float)) else rg(c, col[g]), nom={'m': 'Retenue ', 'r': 'Résultat ', 'g': 'Zéro ajouté '}.get(g, 'Chiffre ') + t))
    return G
