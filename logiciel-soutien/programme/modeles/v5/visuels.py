"""Dessins du modelage : chaque fonction rend (largeur, hauteur, {étape: objets}) sur une toile PowerPoint ou Word."""
from calcul import *
import math, langue
NUMC, NUMD = 'C6D6EF', 'F4CFB8'     # parts prises : bleu clair ; deuxième fraction : orange clair
def ajuste(t, w, h, pt=34, mini=14, gras=True):
    """Plus grande taille (px de diapositive) qui tient dans w × h."""
    t = t if isinstance(t, str) else ' '.join(t)
    if langue.AR: t = langue.tr(t, False); t = langue.bidi(t).replace(langue.LRM, '').replace(langue.RLM, '') if langue.ARA.search(t) else t          # la coupure des lignes se mesure sur le texte arabe
    while pt > mini:
        lig, cur = 1, 0
        for m in t.split(' '):
            l = largeur(m + ' ', pt, gras)
            if cur + l > w and cur: lig += 1; cur = 0
            cur += l
        if lig * pt / .75 * 1.19 <= h and max(largeur(m, pt, gras) for m in t.split(' ')) <= w: return pt
        pt -= 1
    return mini
def rang(T, i, defaut):
    """Couleur du rang à l'écran : colonnes 0 à 5 = cdu mille, cdu unités ; 6 et 7 = dixièmes et centièmes."""
    return ('A3246B', 'A3246B', 'A3246B', '6B3FA0', 'C2571A', '1F4FA3', '0E7C7B', '8A6A00')[i] if getattr(T, 'couleurs', False) else defaut
def visuel(T, z):
    v = z['modele']['vis']; G = {}; add = lambda e, *o: G.setdefault(e, []).extend(x for x in o if x is not None); t = v['type']; n = len(z['modele'].get('pas', []))
    if t in ('op', 'sous', 'mult', 'mult2', 'div', 'addec'): O = poser_op(z['modele']['q']); w, h = taille(O); return w, h, dessiner(T, O, titres=O.signe != '÷')
    if t == 'num':
        d = str(v['n']).rjust(6); W = 540
        for i, c in enumerate(('Mille', 'Unités')): add(0, T.rect(i * 270, 0, 270, 44, OR, BRUN, 2, nom=f'Classe : {c}'), T.texte(i * 270, 0, 270, 44, c, 20, coul=BRUN))
        for i, c in enumerate('cducdu'):
            add(0, T.rect(i * 90, 44, 90, 36, 'F6EFE6', BRUN, 1.5, nom='Rang'), T.texte(i * 90, 44, 90, 36, c, 17), T.rect(i * 90, 80, 90, 110, BLANC, BRUN, 1.5))
            if d[i] != ' ': add(1 if i < 3 else 2, T.texte(i * 90, 80, 90, 110, d[i], 48, coul=rang(T, i, ORANGE if i > 2 and d[i] == '0' else TEAL if i < 3 else ENCRE)))
        add(0, T.texte(0, 214, W, 50, '« trente-six mille quarante-cinq »', 22, coul=BRUN)); add(3, T.rect(120, 280, 300, 76, VERTC, VERT, 2, 14), T.texte(120, 280, 300, 76, '36 045', 40, coul=VERT)); return W, 360, G
    if t == 'partage':
        a, b = v['a'], v['b']; q, r = divmod(a, b)
        for g in range(b):
            x, y = (g % 2) * 280, (g // 2) * 122; add(0, T.rect(x, y, 264, 108, BLANC, BRUN, 2, 14, nom=f'Groupe {g + 1}'), T.texte(x, y + 2, 264, 28, f'Groupe {g + 1}', 14, coul=GRIS)); [add(1, T.image('pencil', x + 10 + i * 49, y + 40, 48, 48, 'Un crayon')) for i in range(q)]
        y = 252; add(2, T.rect(0, y, 544, 92, ORANGEC, ORANGE, 2, 14, nom='Reste'), T.texte(16, y, 120, 92, 'Reste', 24, coul=ORANGE, al='g'), *[T.image('pencil', 160 + i * 60, y + 18, 56, 56, 'Un crayon') for i in range(r)]); add(3, T.texte(350, y, 190, 92, f'{r} < {b}', 32, coul=VERT)); return 544, 344, G
    if t in ('frac', 'frac2'):
        d = v['d']; u = 540 / d
        def bande(y, k, c, e, h=84):
            for i in range(d): add(0 if e != 2 or t == 'frac' else 2, T.rect(i * u, y, u, h, BLANC, ENCRE, 2, nom=f'Part {i + 1}'))
            for i in range(k): add(e, T.rect(i * u, y, u, h, c(i), ENCRE, 2, nom=f'Part coloriée {i + 1}'))
        if t == 'frac':
            bande(0, v['n'], lambda i: NUMC, 2, 120); add(1, T.trait(225, 236, 315, 236, ENCRE, 5, 'Barre de fraction'), T.texte(225, 242, 90, 70, str(d), 46, coul=ROUGE), T.texte(330, 250, 210, 50, 'parts en tout', 20, coul=ROUGE, al='g')); add(2, T.texte(225, 160, 90, 70, str(v['n']), 46, coul=BLEU), T.texte(330, 170, 210, 50, 'parts coloriées', 20, coul=BLEU, al='g')); return 540, 320, G
        n1, m1 = v['n'], v['m']; add(0, T.texte(0, 0, 400, 34, f'Lundi : {n1}/{d}', 20, coul=BRUN, al='g'), T.texte(0, 130, 400, 34, f'Mardi : {m1}/{d}', 20, coul=BRUN, al='g')); bande(36, n1, lambda i: NUMC, 1); bande(166, m1, lambda i: NUMD, 1); add(2, T.texte(0, 262, 500, 34, f'En tout : {n1} + {m1} = {n1 + m1} parts', 20, coul=VERT, al='g')); bande(298, n1 + m1, lambda i: NUMC if i < n1 else NUMD, 2); return 540, 384, G
    if t == 'dec':
        for i, (c, x, w) in enumerate((('unités', 0, 150), ('dixièmes', 190, 170), ('centièmes', 360, 170))): add(0, T.texte(x, 0, w, 36, c, 17, coul=BRUN))
        for j, m in enumerate((v['a'], v['b'])):
            y = 42 + j * 140; ch = m.replace(',', '')
            for i, (x, w) in enumerate(((0, 150), (190, 170), (360, 170))): add(0, T.rect(x, y, w, 118, BLANC, BRUN, 1.5)); add(2 if j == 0 and i == 2 else 0, T.texte(x, y, w, 118, ch[i], 48, coul=rang(T, i + 5, ORANGE if j == 0 and i == 2 else ENCRE)))
            add(0, T.texte(150, y + 10, 40, 118, ',', 48))
        add(1, T.rect(-7, 34, 164, 274, None, TEAL, 5, 12, nom='Comparer les unités')); add(3, T.rect(183, 34, 184, 274, None, ORANGE, 5, 12, nom='Comparer les dixièmes'), T.texte(120, 318, 300, 56, '6,5 > 6,25', 34, coul=VERT)); return 540, 376, G
    if t == 'conv':
        for i, c in enumerate(v['u']): add(0, T.rect(i * 135, 0, 135, 56, OR, BRUN, 2), T.texte(i * 135, 0, 135, 56, c, 24, coul=BRUN), T.rect(i * 135, 56, 135, 110, BLANC, BRUN, 1.5))
        for i, c in enumerate(v['v']):
            if c: add(1 if i < 2 else 2, T.texte(i * 135, 56, 135, 110, c, 46, coul=ORANGE if i == 2 else ENCRE))
        add(0, T.image('beverage box' if False else 'droplet', 30, 200, 90, 90, 'Une goutte d\'eau'), T.texte(130, 210, 160, 70, '1,5 L', 38)); add(3, T.texte(280, 210, 260, 70, '= 150 cL', 38, coul=VERT)); return 540, 300, G
    if t == 'heure':
        for k, (nm, hh, mm) in enumerate((('Départ', v['h'], v['m']), ('Arrivée', v['h2'], v['m2']))): horloge(T, lambda *o: add(0, *o), 20 + k * 285, 0, 220, hh, mm); add(0, T.texte(k * 285, 226, 260, 40, f'{nm} : {hh} h {mm:02d}', 21, coul=BRUN))
        X = [10, 150, 400, 530]; Y = 336; add(0, T.trait(0, Y, 545, Y, BRUN, 4, 'Ligne du temps')); L_ = ['8 h 40', '9 h', '10 h', '10 h 15']
        for i, (x, l) in enumerate(zip(X, L_)): e = 0 if i in (0, 3) else i; add(e, T.trait(x, Y - 9, x, Y + 9, BRUN, 4, 'Repère'), T.texte(min(455, max(-5, x - 45)), Y + 12, 90, 30, l, 16))
        for i, l in enumerate(('20 min', '1 h', '15 min')): add(i + 1, T.texte(X[i], Y - 48, X[i + 1] - X[i], 34, l, 20, coul=ORANGE), T.trait(X[i] + 6, Y - 13, X[i + 1] - 6, Y - 13, ORANGE, 4, 'Saut'))
        return 545, 380, G
    if t == 'rect':
        a, b = v['a'], v['b']; u = 34; x0, y0 = 70, 44; add(0, T.rect(x0, y0, a * u, b * u, VERTC, ENCRE, 2, nom='Rectangle'), T.texte(x0, 0, a * u, 40, f'{a} m', 24), T.texte(-6, y0, 72, b * u, f'{b} m', 24))
        for i in range(1, a): add(3, T.trait(x0 + i * u, y0, x0 + i * u, y0 + b * u, VERT, 1.5, 'Carreaux'))
        for j in range(1, b): add(3, T.trait(x0, y0 + j * u, x0 + a * u, y0 + j * u, VERT, 1.5, 'Carreaux'))
        y = y0 + b * u; add(2, T.rect(x0, y0, a * u, b * u, None, ORANGE, 7, nom='Le tour'), T.texte(0, y + 10, 540, 40, 'Périmètre : 38 m (le tour)', 22, coul=ORANGE)); add(3, T.texte(0, y + 50, 540, 40, 'Aire : 84 m² (la surface)', 22, coul=VERT)); return 540, y + 92, G
    if t == 'perp':
        add(1, T.trait(10, 280, 530, 280, ENCRE, 5, 'Droite d'), T.texte(480, 288, 60, 36, '(d)', 22)); eq = T.tri([(250, 280), (250, 90), (400, 280)], None, TEAL, 5, 'Équerre'); add(2, *(eq or []), T.texte(350, 150, 150, 40, 'équerre', 20, coul=TEAL)); add(3, T.trait(250, 10, 250, 380, ORANGE, 5, 'Perpendiculaire'), T.rect(250, 252, 28, 28, None, ROUGE, 3, nom='Angle droit'), T.texte(20, 20, 220, 40, 'angle droit', 20, coul=ROUGE)); return 540, 385, G
    if t == 'prop':
        for j, l in enumerate((v['l1'], v['l2'])):
            for i, c in enumerate(l): x, w = (0, 180) if i == 0 else (180 + (i - 1) * 120, 120); y = 60 + j * 100; add(0, T.rect(x, y, w, 100, OR if i == 0 else BLANC, BRUN, 2)); e = (1 if i == 1 else 2 if i == 3 else 0) if j else 0; add(e, T.texte(x, y, w, 100, str(c), 19 if i == 0 else 34, coul=(ORANGE if e == 1 else VERT if e == 2 else ENCRE)))
        add(1, T.texte(0, 274, 540, 44, 'Prix = masse × 12', 25, coul=TEAL)); add(3, T.texte(0, 0, 540, 50, 'Plus de pommes : prix plus grand', 21, coul=VERT)); return 540, 324, G
    if t == 'mixte':
        n, d = v['n'], v['d']; q, r = divmod(n, d); nb_ = q + (r > 0); w = (540 - 20 * (nb_ - 1)) / nb_; u = w / d
        for k in range(nb_):
            x = k * (w + 20)
            for i in range(d): add(0, T.rect(x + i * u, 60, u, 110, BLANC, ENCRE, 2, nom='Part')); (k * d + i < n) and add(1 if k < q else 3, T.rect(x + i * u, 60, u, 110, NUMC if k < q else NUMD, ENCRE, 2, nom='Part prise'))
            add(2 if k < q else 3, T.texte(x, 172, w, 58, '1' if k < q else f'{r}/{d}', 32, coul=ORANGE if k < q else BLEU))
        add(0, T.texte(0, 6, 540, 46, f'{n}/{d} : {n} parts, il en faut {d} pour faire 1', 21, coul=BRUN)); add(3, T.rect(70, 240, 400, 76, VERTC, VERT, 2, 14), T.texte(70, 240, 400, 76, f'{n}/{d} = {q} + {r}/{d}', 36, coul=VERT)); return 540, 320, G
    if t == 'dess':
        h = 0
        for e, d in v['d']: w_, h_, Q = dessin(T, *d); h = max(h, h_); add(e, *Q)
        if v.get('fin'): add(n, T.rect(20, h + 8, 500, 60, VERTC, VERT, 2, 14), T.texte(20, h + 8, 500, 60, v['fin'], 28, coul=VERT)); h += 70
        return 540, h, G
    if t == 'fdeno':
        a, b, c, d, D, op = (v[k] for k in ('a', 'b', 'c', 'd', 'D', 'op')); A, C_ = a * D // b, c * D // d
        def bd(y, m, k, w, col, e, lib):
            u = w / m; add(e, T.texte(0, y, 70, 62, lib, 26, coul=BLEU))
            for i in range(m): add(e, T.rect(80 + i * u, y, u, 62, col if i < k else BLANC, ENCRE, 2, nom='Part'))
        bd(0, b, a, 460, NUMC, 0, f'{a}/{b}'); bd(74, D, A, 460, NUMC, 1, f'{A}/{D}'); bd(160, d, c, 460, NUMD, 0, f'{c}/{d}'); bd(234, D, C_, 460, NUMD, 2, f'{C_}/{D}')
        f = f'{a}/{b} {op} {c}/{d}' + ('' if op in '<>=' else f' = {A + C_ if op == "+" else A - C_}/{D}'); add(3, T.rect(80, 312, 460, 62, VERTC, VERT, 2, 14), T.texte(80, 312, 460, 62, f, 32, coul=VERT)); return 540, 376, G
    if t == 'fmul':
        a, b, c, d = v['a'], v['b'], v['c'], v['d']; w, h = 540 / d, 240 / b
        for i in range(b):
            for j in range(d): add(0, T.rect(j * w, i * h, w, h, NUMC if j < c else BLANC, ENCRE, 2, nom='Case')); (i < a and j < c) and add(1, T.rect(j * w, i * h, w, h, NUMD, ENCRE, 4, nom='Case en double'), T.texte(j * w, i * h, w, h, str(i * c + j + 1), 24))
        add(2, T.texte(0, 246, 540, 40, f'{b} × {d} = {b * d} cases en tout', 21, coul=ROUGE)); add(3, T.rect(40, 294, 460, 66, VERTC, VERT, 2, 14), T.texte(40, 294, 460, 66, v['fin'], 32, coul=VERT)); return 540, 362, G
    if t == 'barres':
        u = 13; b0 = 300
        for k in range(0, 21, 5): add(0, T.trait(46, b0 - k * u, 540, b0 - k * u, 'C9BDB1' if k else ENCRE, 1.5 if k else 3, f'Repère {k}'), T.texte(0, b0 - k * u - 15, 40, 30, str(k), 15, al='d'))
        for i, (l, x) in enumerate(zip(v['l'], v['v'])): add(0, T.rect(74 + i * 118, b0 - x * u, 80, x * u, TEALC, TEAL, 2, nom=f'Barre {l}'), T.texte(54 + i * 118, b0 + 4, 120, 32, l, 16)); add(1 if x == max(v['v']) else 2, T.texte(74 + i * 118, b0 - x * u - 34, 80, 32, str(x), 20, coul=ORANGE if x == max(v['v']) else ENCRE))
        add(1, T.rect(74 + 118, b0 - 18 * u, 80, 18 * u, ORF, ORANGE, 3, nom='La plus haute')); add(3, T.texte(40, b0 + 40, 500, 40, '12 + 18 + 9 + 15 = 54 livres', 23, coul=VERT)); return 540, 380, G
    import visuels_geo; return visuels_geo.dessin(T, *S)
def horloge(T, add, x, y, D, h=None, m=None):
    c = D / 2; add(T.rond(x, y, D, D, BLANC, ENCRE, 4, 'Cadran'))
    for i in range(60):
        a = i * math.pi / 30; r1 = c * (.86 if i % 5 == 0 else .92)
        if i % 5 == 0: add(T.trait(x + c + math.sin(a) * r1, y + c - math.cos(a) * r1, x + c + math.sin(a) * c * .97, y + c - math.cos(a) * c * .97, ENCRE, 2.5, 'Graduation'))
    for i in range(1, 13): a = i * math.pi / 6; add(T.texte(x + c + math.sin(a) * c * .7 - 18, y + c - math.cos(a) * c * .7 - 13, 36, 26, str(i), D * .072))
    if h is not None:
        for nm, a, l, e, co in (('Aiguille des heures', (h % 12 + m / 60) * math.pi / 6, .42, 8, ENCRE), ('Aiguille des minutes', m * math.pi / 30, .62, 5, ORANGE)): add(T.trait(x + c, y + c, x + c + math.sin(a) * c * l, y + c - math.cos(a) * c * l, co, e, nm))
    add(T.rond(x + c - 7, y + c - 7, 14, 14, ENCRE, ENCRE, 1, 'Axe'))
def dessin(T, *S):
    """Petit dessin d'appui (correction, fiches). Rend (largeur, hauteur, objets)."""
    t, a = S[0], S[1:]; Q = []; add = lambda *o: Q.extend(x for x in o if x is not None)
    if t == 'num':
        W = 540
        for i, c in enumerate(('Mille', 'Unités')): add(T.rect(i * 270, 0, 270, 40, OR, BRUN, 2, nom=f'Classe : {c}'), T.texte(i * 270, 0, 270, 40, c, 18, coul=BRUN))
        for i, c in enumerate('cducdu'): add(T.rect(i * 90, 40, 90, 32, 'F6EFE6', BRUN, 1.5, nom='Rang'), T.texte(i * 90, 40, 90, 32, c, 15))
        for j, n in enumerate(a):
            for i, c in enumerate(str(n).rjust(6)): add(T.rect(i * 90, 72 + j * 90, 90, 90, BLANC, BRUN, 1.5), T.texte(i * 90, 72 + j * 90, 90, 90, c, 40, coul=rang(T, i, ENCRE)) if c != ' ' else None)
        return W, 72 + 90 * len(a), Q
    if t == 'bandes':
        for j, (k, d, l) in enumerate(a):
            y = j * 112; add(T.texte(0, y, 540, 32, l, 18, coul=BRUN, al='g')); u = 540 / d
            for i in range(d): add(T.rect(i * u, y + 34, u, 62, (NUMC if j % 2 == 0 else NUMD) if i < k else BLANC, ENCRE, 2, nom=f'Part {i + 1}'))
        return 540, 112 * len(a) - 14, Q
    if t == 'grille':
        a_, b_, c_, d_ = a; w, h = 540 / d_, 190 / b_; [add(T.rect(j * w, i * h, w, h, (NUMD if i < a_ else NUMC) if j < c_ else BLANC, ENCRE, 2, nom='Case')) for i in range(b_) for j in range(d_)]; return 540, 192, Q
    if t == 'unites':
        n, d = a[:2]; q = max(1, -(-n // d)); w = (540 - 20 * (q - 1)) / q; u = w / d
        for k in range(q): [add(T.rect(k * (w + 20) + i * u, 0, u, 80, NUMC if k * d + i < n else BLANC, ENCRE, 2, nom='Part')) for i in range(d)]
        return 540, 82, Q
    if t == 'dec':
        for i, (c, x, w) in enumerate((('unités', 0, 150), ('dixièmes', 190, 170), ('centièmes', 360, 170))): add(T.texte(x, 0, w, 34, c, 16, coul=BRUN))
        for j, m in enumerate(a):
            e, _, f = m.partition(','); ch = [e] + list(f.ljust(2))
            for i, (x, w) in enumerate(((0, 150), (190, 170), (360, 170))): add(T.rect(x, 36 + j * 104, w, 92, BLANC, BRUN, 1.5), T.texte(x, 36 + j * 104, w, 92, ch[i], 40, coul=rang(T, i + 5, ENCRE)) if ch[i] != ' ' else None)
            add(T.texte(150, 42 + j * 104, 40, 92, ',', 40))
        return 540, 36 + 104 * len(a), Q
    if t == 'conv':
        u, v, l = a; w = 540 / len(u)
        for i, c in enumerate(u): add(T.rect(i * w, 0, w, 50, OR, BRUN, 2), T.texte(i * w, 0, w, 50, c, 20, coul=BRUN), T.rect(i * w, 50, w, 90, BLANC, BRUN, 1.5), T.texte(i * w, 50, w, 90, v[i], 38) if v[i] else None)
        add(T.texte(0, 156, 540, 50, l, 26, coul=VERT)); return 540, 206, Q
    if t == 'temps':
        pts, sauts, l = a; n = len(pts); st = 480 / (n - 1); add(T.trait(10, 90, 530, 90, BRUN, 4, 'Ligne du temps'))
        for i, p in enumerate(pts): x = 30 + i * st; add(T.trait(x, 78, x, 102, BRUN, 4, 'Repère'), T.texte(x - 60 if 0 < i < n - 1 else (x - 40 if i == 0 else x - 80), 108, 120, 36, p, 20))
        for i, p in enumerate(sauts): x = 30 + i * st; add(T.trait(x + 6, 72, x + st - 6, 72, ORANGE, 4, 'Saut'), T.texte(x, 26, st, 40, p, 22, coul=ORANGE))
        add(T.texte(0, 160, 540, 46, l, 26, coul=VERT)); return 540, 206, Q
    if t == 'rect':
        L_, H_, u, unite, mode = a; k = min(420 / L_, 180 / H_); x0 = (540 - L_ * k) / 2 + 20; y0 = 40; add(T.rect(x0, y0, L_ * k, H_ * k, VERTC if mode == 'aire' else BLANC, ENCRE if mode == 'aire' else ORANGE, 2 if mode == 'aire' else 6, nom='Figure'), T.texte(x0, 0, L_ * k, 38, f'{L_} {unite}', 22), T.texte(x0 - 84, y0, 78, H_ * k, f'{H_} {unite}', 22, al='d'))
        if mode == 'aire':
            for i in range(1, L_): add(T.trait(x0 + i * k, y0, x0 + i * k, y0 + H_ * k, VERT, 1.5, 'Carreaux'))
            for j in range(1, H_): add(T.trait(x0, y0 + j * k, x0 + L_ * k, y0 + j * k, VERT, 1.5, 'Carreaux'))
        return 540, y0 + H_ * k + 8, Q
    if t == 'fig':
        f = a[0]; cod = lambda x, y, sx, sy: T.rect(min(x, x + sx * 24), min(y, y + sy * 24), 24, 24, None, ROUGE, 3, nom='Angle droit')
        if f == 'carre': add(T.rect(170, 10, 200, 200, BLANC, ENCRE, 4, nom='Carré'), cod(170, 10, 1, 1), cod(370, 10, -1, 1), cod(170, 210, 1, -1), cod(370, 210, -1, -1))
        if f == 'rectangle': add(T.rect(130, 30, 280, 150, BLANC, ENCRE, 4, nom='Rectangle'), *([z for z in (cod(130, 30, 1, 1), cod(410, 30, -1, 1), cod(130, 180, 1, -1), cod(410, 180, -1, -1))] if len(a) > 1 else []))
        if f == 'nu': add(T.rect(180, 15, 190, 190, BLANC, ENCRE, 4, nom='Carré'))
        if f == 'losange': add(*[T.trait(*p, ENCRE, 4, 'Côté') for p in ((130, 110, 270, 15), (270, 15, 410, 110), (410, 110, 270, 205), (270, 205, 130, 110))])
        if f == 'isocele': add(*(T.tri([(270, 10), (180, 210), (360, 210)], BLANC, ENCRE, 4, 'Triangle isocèle') or []), T.trait(214, 104, 236, 114, ROUGE, 4, 'Codage'), T.trait(304, 114, 326, 104, ROUGE, 4, 'Codage'))
        if f == 'cercle': add(T.rond(170, 10, 200, 200, BLANC, ENCRE, 4, 'Cercle'), T.trait(270, 110, 370, 110, ENCRE, 4, 'Rayon'), T.texte(272, 66, 96, 40, '4 cm', 20))
        if f == 'rails': add(T.trait(60, 60, 480, 60, ENCRE, 6, 'Rail'), T.trait(60, 150, 480, 150, ENCRE, 6, 'Rail'), *[T.trait(90 + i * 60, 45, 90 + i * 60, 165, ENCRE, 3, 'Traverse') for i in range(7)])
        if f == 'para': add(T.trait(30, 50, 510, 50, ENCRE, 5, 'Droite d'), T.trait(30, 170, 510, 170, ENCRE, 5, 'Droite e'), T.texte(470, 6, 60, 38, '(d)', 20), T.texte(470, 178, 60, 38, '(e)', 20), *[z for x in (130, 380) for z in (T.trait(x, 50, x, 170, ORANGE, 3, 'Écart'), T.texte(x + 8, 90, 90, 38, '3 cm', 18, coul=ORANGE))])
        if f == 'tri': add(*(T.tri([(150, 20), (150, 210), (400, 210)], BLANC, ENCRE, 4, 'Triangle rectangle') or []), cod(150, 210, 1, -1))
        return 540, 220, Q
    if t == 'tab':
        for j, l in enumerate(a):
            w = 360 / (len(l) - 1)
            for i, c in enumerate(l): x, ww = (0, 180) if i == 0 else (180 + (i - 1) * w, w); add(T.rect(x, j * 80, ww, 80, OR if i == 0 else BLANC, BRUN, 2), T.texte(x, j * 80, ww, 80, str(c), 18 if i == 0 else 28))
        return 540, 80 * len(a), Q
    if t == 'horloges':
        for i, (h, m) in enumerate(a): horloge(T, lambda *o: Q.extend(o), (540 - 270 * len(a)) / 2 + i * 270 + 25, 0, 220, h, m)
        return 540, 222, Q
    if t == 'dix':
        n, l = a; [add(T.rect(i * 54, 0, 54, 90, ORF if i < n else BLANC, ENCRE, 2, nom='10 %'), T.texte(i * 54, 0, 54, 90, '10 %', 15)) for i in range(10)]; add(T.texte(0, 104, 540, 50, l, 24, coul=VERT)); return 540, 156, Q
    if t == 'barres':
        l, v = a; u = 9.5; b0 = 215
        for k in range(0, 21, 5): add(T.trait(46, b0 - k * u, 540, b0 - k * u, 'C9BDB1' if k else ENCRE, 1.5 if k else 3, f'Repère {k}'), T.texte(0, b0 - k * u - 15, 40, 30, str(k), 15, al='d'))
        for i, (n, x) in enumerate(zip(l, v)): add(T.rect(74 + i * 118, b0 - x * u, 80, x * u, TEALC, TEAL, 2, nom=f'Barre {n}'), T.texte(54 + i * 118, b0 + 4, 120, 32, n, 16), T.texte(74 + i * 118, b0 - x * u - 30, 80, 30, str(x), 17))
        return 545, 252, Q
    if t == 'img':
        im, l = a; w = min(150, 520 / len(im)); x0 = (540 - w * len(im)) / 2; [add(T.image(i, x0 + j * w + 4, 0, w - 8, w - 8, 'Illustration')) for j, i in enumerate(im)]; add(T.texte(0, w + 6, 540, 46, l, 24, coul=VERT)); return 540, w + 54, Q
    import visuels_geo; return visuels_geo.dessin(T, *S)
