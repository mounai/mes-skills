"""Dessins des modules de géométrie, mesures et monnaie, pour les diapositives et les fiches."""
from calcul import *
import math
from formes import F as FORMES
def dessin(T, *S):
    t, a = S[0], S[1:]; Q = []; add = lambda *o: Q.extend(x for x in o if x is not None)
    if t in ('poly', 'polys'):
        L = a[0] if t == 'polys' else [a]; n = len(L); w = 540 / n; k = min(54, w / 5.6); H = 2 * 2.15 * k + 6
        for j, q in enumerate(L): poly(T, add, (j + .5) * w, H / 2, k, *q)
        return 540, H, Q
    if t == 'angle':
        an, rap = a[0], len(a) > 1 and a[1]; x0, y0 = (150 if an <= 90 else 250), 205; R = 165; u = lambda d, r: (x0 + r * math.cos(math.radians(d)), y0 - r * math.sin(math.radians(d)))
        if rap:
            x0 = 270; [add(T.trait(*u(d, R), *u(d + 10, R), TEAL, 2.5, 'Rapporteur'), T.trait(*u(d, R - 14), *u(d, R), TEAL, 2, 'Graduation')) for d in range(0, 180, 10)]; [add(T.texte(u(d, R - 32)[0] - 22, u(d, R - 32)[1] - 13, 44, 26, str(d), 13)) for d in range(0, 181, 30)]
        add(T.trait(x0, y0, x0 + 215, y0, ENCRE, 5, 'Côté'), T.trait(x0, y0, *u(an, 200), BLEU, 5, 'Côté')); m = max(2, round(an / 18)); [add(T.trait(*u(an * i / m, 46), *u(an * (i + 1) / m, 46), ORANGE, 4, 'Arc')) for i in range(m)] if an != 90 else add(T.rect(x0, y0 - 34, 34, 34, None, ORANGE, 4, nom='Angle droit')); add(T.rond(x0 - 6, y0 - 6, 12, 12, ROUGE, ROUGE, 1, 'Sommet'))
        if len(a) > 2 and a[2]: q = u(an / 2, 88); add(T.texte(q[0] - 45, q[1] - 20, 90, 40, a[2], 22, coul=ORANGE))
        return 540, 222, Q
    if t == 'ligne180':
        x0, y0, R = 270, 180, 150; u = lambda d, r: (x0 + r * math.cos(math.radians(d)), y0 - r * math.sin(math.radians(d))); tot = 90 if sum(v for v, _ in a) <= 90 else 180; add(T.trait(x0 - (R + 30 if tot == 180 else 0), y0, x0 + R + 30, y0, ENCRE, 5, 'Droite')); d = 0; tot == 90 and add(T.trait(x0, y0, x0, 10, ENCRE, 5, 'Côté'))
        for i, (v, l) in enumerate(a):
            q = u(d + v / 2, 95); add(T.texte(q[0] - 45, q[1] - 20, 90, 40, l, 24, coul=(BLEU, ORANGE, VERT)[i])); d += v
            if d < tot: add(T.trait(x0, y0, *u(d, R + 20), ENCRE, 4, 'Côté'))
        return 540, 196, Q
    if t in ('cubes', 'boite'):
        A, B, C = a[:3]; k = min(70, 330 / (A + .5 * B), 205 / (C + .38 * B)); x0, y0 = (540 - k * (A + .5 * B)) / 2, 8 + k * (C + .38 * B); p = lambda x, y, z: (x0 + k * (x + .5 * y), y0 - k * (z + .38 * y)); lab = a[3] if len(a) > 3 else None
        if t == 'boite': add(T.rect(*p(0, 0, C), k * A, k * C, NUMC_, ENCRE, 3, nom='Face')); L_ = [((0, 0, C), (0, B, C)), ((A, 0, C), (A, B, C)), ((0, B, C), (A, B, C)), ((A, 0, 0), (A, B, 0)), ((A, B, 0), (A, B, C))]
        else:
            [add(T.rect(*p(x, 0, z + 1), k, k, (NUMC_, NUMD_)[z % 2], ENCRE, 2, nom='Cube')) for z in range(C) for x in range(A)]; L_ = [((x, 0, C), (x, B, C)) for x in range(A + 1)] + [((0, y, C), (A, y, C)) for y in range(1, B + 1)] + [((A, 0, z), (A, B, z)) for z in range(C)] + [((A, y, 0), (A, y, C)) for y in range(1, B + 1)]
        [add(T.trait(*p(*u), *p(*v), ENCRE, 2 if t == 'cubes' else 3, 'Arête')) for u, v in L_]
        if lab: q, r, s = p(A / 2, 0, 0), p(A, B / 2, 0), p(0, 0, C / 2); add(T.texte(q[0] - 60, q[1] + 2, 120, 32, lab[0], 19, coul=BLEU), T.texte(r[0] + 12, r[1] - 12, 110, 32, lab[1], 19, coul=ORANGE, al='g'), T.texte(s[0] - 128, s[1] - 16, 120, 32, lab[2], 19, al='d'))
        return 540, y0 + (36 if lab else 6), Q
    if t == 'm2':
        g, e, l = a; s = 200; x0 = 60; add(T.rect(x0, 4, s, s, NUMC_, BLEU, 4, nom=f'1 {g}'), T.rect(x0, 4, s / 10, s / 10, ORANGE, BLEU, 1.5, nom=f'1 {e}')); [add(T.trait(x0 + i * s / 10, 4, x0 + i * s / 10, 4 + s, BLEU, 1.5, 'Ligne'), T.trait(x0, 4 + i * s / 10, x0 + s, 4 + i * s / 10, BLEU, 1.5, 'Ligne')) for i in range(1, 10)]
        [add(T.texte(290, 20 + i * 56, 250, 46, z, 24, coul=(BLEU, ORANGE, VERT)[i])) for i, z in enumerate(l)]; return 540, 210, Q
    if t in ('m2t', 'm2t2'): add(T.texte(270, 76 if t == 'm2t' else 132, 270, 46, a[0], 23, coul=ORANGE if t == 'm2t' else VERT)); return 540, 210, Q
    if t == 'sauts': [add(T.trait(36 + i * 160, 72, 184 + i * 160, 72, ORANGE, 4, 'Saut'), T.texte(30 + i * 160, 26, 160, 40, l, 24, coul=ORANGE)) for i, l in enumerate(a[0]) if l]; return 540, 150, Q
    if t == 'conv2':
        col, l = a; w = 540 / 8
        for i, u in enumerate(('m²', 'dm²', 'cm²', 'mm²')): add(T.rect(i * 2 * w, 0, 2 * w, 50, OR, BRUN, 2, nom=u), T.texte(i * 2 * w, 0, 2 * w, 50, u, 20, coul=BRUN)); [add(T.rect((2 * i + r) * w, 50, w, 84, BLANC, BRUN, 1.5, nom='Case'), T.texte((2 * i + r) * w, 50, w, 84, col[2 * i + r], 36) if col.get(2 * i + r) else None) for r in (0, 1)]
        add(T.texte(0, 144, 540, 48, l, 26, coul=VERT) if l else None); return 540, 194 if l else 136, Q
    if t == 'argent':
        L, l = a; W = [128 if v in ('20', '50', '100', '200') else 74 for v in L]; tot = sum(W) + 10 * (len(L) - 1); k = min(1, 540 / tot); x = (540 - tot * k) / 2
        for v, w in zip(L, W): w *= k; piece(T, add, v, x, 0, w); x += w + 10 * k
        add(T.texte(0, 88, 540, 44, l, 25, coul=VERT) if l else None); return 540, 134 if l else 80, Q
    raise ValueError(t)
NUMC_, NUMD_ = 'C6D6EF', 'F4CFB8'
CB = {'20': '8A5BA6', '50': '3E8E5A', '100': 'A8693A', '200': '3B6FB0'}
def piece(T, add, v, x, y, w):
    """Billet ou pièce stylisés : la valeur seule."""
    if v in CB: h = w * .58; add(T.rect(x, y + 4, w, h, BLANC, CB[v], 4, 8, nom=f'Billet {v} DH'), T.texte(x, y + 4, w, h, f'{v} DH', w * .19)); return
    c = v.endswith('c'); r = w * {'10': 1, '5': .95, '2': .9, '1': .86}.get(v, .84); d = (w - r) / 2; add(T.rond(x + d, y + d + 2, r, r, 'EBC765' if c or v in ('5', '10') else 'DCE1E5', ENCRE if not c else BRUN, 3, f'Pièce {v}'), T.texte(x, y + r * .1 + d, w, r * .55, {'0,50': '½'}.get(v, v.replace('c', '')), w * .3), T.texte(x, y + r * .58 + d, w, r * .3, 'c' if c else 'DH', w * .16))
def poly(T, add, cx, cy, k, f, codes=(), nu=False):
    X = lambda p: (cx + p[0] * k, cy - p[1] * k)
    if f == 'cercle':
        R = 1.95; add(None if nu else T.rond(cx - R * k, cy - R * k, 2 * R * k, 2 * R * k, BLANC, ENCRE, 4, 'Cercle'), None if nu else T.rond(cx - 5, cy - 5, 10, 10, ROUGE, ROUGE, 1, 'Centre'))
        for c in codes:
            if c[0] == 'rayon': add(T.trait(cx, cy, cx + R * k, cy, BLEU, 5, 'Rayon'), T.texte(cx, cy - 40, R * k, 36, c[1], 19, coul=BLEU))
            if c[0] == 'diam': add(T.trait(cx - R * k, cy, cx + R * k, cy, ORANGE, 5, 'Diamètre'), T.texte(cx - R * k, cy + 6, 2 * R * k, 36, c[1], 19, coul=ORANGE))
        return
    P = FORMES[f]; n = len(P); o = (sum(p[0] for p in P) / n, sum(p[1] for p in P) / n)
    if not nu: [add(T.trait(*X(P[i]), *X(P[(i + 1) % n]), ENCRE, 4, 'Côté')) for i in range(n)]
    for c in codes:
        if c[0] == 'cote':
            p, q = P[c[1]], P[(c[1] + 1) % n]; L = math.hypot(q[0] - p[0], q[1] - p[1]); u = ((q[0] - p[0]) / L, (q[1] - p[1]) / L); m = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
            for j in range(c[2]): z = .16 * (j - (c[2] - 1) / 2); b = (m[0] + u[0] * z, m[1] + u[1] * z); add(T.trait(*X((b[0] - u[1] * .2, b[1] + u[0] * .2)), *X((b[0] + u[1] * .2, b[1] - u[0] * .2)), ROUGE, 3.5, 'Codage'))
        elif c[0] == 'droit':
            i = c[1]; p = P[i]; v = [(P[j % n][0] - p[0], P[j % n][1] - p[1]) for j in (i + 1, i - 1)]; v = [(x / math.hypot(x, y) * .4, y / math.hypot(x, y) * .4) for x, y in v]; a, b = (p[0] + v[0][0], p[1] + v[0][1]), (p[0] + v[1][0], p[1] + v[1][1]); m = (a[0] + v[1][0], a[1] + v[1][1]); add(T.trait(*X(a), *X(m), ROUGE, 3, 'Angle droit'), T.trait(*X(m), *X(b), ROUGE, 3, 'Angle droit'))
        elif c[0] == 'diag': add(T.trait(*X(P[c[1]]), *X(P[c[1] + 2]), TEAL, 3.5, 'Diagonale'))
        elif c[0] == 'milieu': x, y = X(o); add(T.rond(x - 7, y - 7, 14, 14, ROUGE, ROUGE, 1, 'Milieu'))
        elif c[0] == 'axe': d = math.radians(c[1]); add(T.trait(*X((o[0] - 2.1 * math.cos(d), o[1] - 2.1 * math.sin(d))), *X((o[0] + 2.1 * math.cos(d), o[1] + 2.1 * math.sin(d))), ORANGE, 3, 'Axe', tirets=True))
        elif c[0] == 'mes': p, q = P[c[1]], P[(c[1] + 1) % n]; m = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2); d = (m[0] - o[0], m[1] - o[1]); L = math.hypot(*d); x, y = X((m[0] + d[0] / L * .45 * (1 + .5 * abs(d[0] / L)), m[1] + d[1] / L * .36)); add(T.texte(x - 50, y - 17, 100, 34, c[2], 19, coul=BLEU))
        elif c[0] == 'ang': p = P[c[1]]; d = (o[0] - p[0], o[1] - p[1]); L = math.hypot(*d); x, y = X((p[0] + d[0] / L * .95, p[1] + d[1] / L * .95)); add(T.texte(x - 40, y - 17, 80, 34, c[2], 18, coul=ORANGE))
