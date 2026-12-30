"""Français : fiches de l'élève en deux pages (une feuille recto verso) et leur corrigé, S1 à S28. Les numéros 1, 2A, 2B, 2C, 3, 4 et 5 restent ceux du PowerPoint."""
import re
from feuille import *; from fr_fiches import modele, couper, couper_main, large, desordre, ecrivable, VIDE
from commun import om
class Nul:
    """Feuille muette : sert à mesurer une mise en page avant de la dessiner."""
    nom = ''; alertes = []
    def __getattr__(s, k): return lambda *a, **b: None
def ht(P, w, pt, gras, interl):
    h = 0
    for p in P:
        rs = [(p, {})] if isinstance(p, str) else p; lig, cur, q0 = 1, 0, 0
        for t, o in rs:
            q = o.get('pt', pt); q0 = max(q0, q)
            for m in re.findall(r'\S+\s*', typo(t)):
                a, b = larg(m, q, o.get('gras', gras)), larg(m.rstrip(), q, o.get('gras', gras))
                if cur + b > w and cur: lig += 1; cur = 0
                if b > w: lig += 1
                cur += a
        h += lig * q0 * 1.17 * interl * .3528
    return h
def txt(L, x, y, w, h, t, pt=10, gras=False, mini=7, marge=(1, .3), interl=1.05, boite=False, **k):
    """Texte ajusté à son cadre : la taille descend par demi-point jusqu'à ce que tout tienne."""
    P = t if isinstance(t, list) else [t]
    while pt > mini and ht(P, (w - 2 * marge[0]) / 1.06, pt, gras, interl) > h - 2 * marge[1]: pt -= .5
    if ht(P, (w - 2 * marge[0]) / 1.06, pt, gras, interl) > h - 2 * marge[1] + .6: L.alertes.append(f'{L.nom} : trop serré {str(t)[:70]}')
    if boite: L.boite(x, y, w, h, P, r=k.pop('r', 2.5), pt=pt, gras=gras, marge=marge, interl=interl, **k)
    else: L.forme('rect', x, y, w, h, None, None, P, pt, gras, marge=marge, interl=interl, nom=k.pop('nom', 'Texte'), **k)
def tag(L, y, n, titre, note='', x=8, w=194, lt=62):
    L.forme('roundRect', x, y, 11, 6.2, NOIR, None, str(n), 11, True, BL, 'c', marge=(0, 0), nom=f'Fiche {n}'); txt(L, x + 13, y, lt, 6.2, titre, 11, True, marge=(0, 0), nom='Titre')
    if note: txt(L, x + 13 + lt, y, w - 13 - lt, 6.2, note, 8.5, marge=(0, 0), al='d', coul=G1, nom='Conseil')
    L.trait(x, y + 6.8, x + w, y + 6.8, .75); return y + 8
def cons(L, x, y, w, n, t, h=5.2, pt=10): L.pastille(x, y + .2, n, 4.8, pt=8.5); txt(L, x + 6.2, y, w - 6.2, h, t, pt, True, marge=(0, 0), interl=1, nom='Consigne')
def lignes(L, x, y, w, n, lp, rep=None, c=False):
    """n lignes du cahier Seyès, réduites à lp mm entre deux lignes ; au corrigé, la réponse est écrite dessus."""
    k = lp / 8; H = k * (5 + 8 * (n - 1) + 1.2)
    if isinstance(L, Nul): return y + H
    f, a, h = bande(f'cp{w:.1f}-{n}-{lp:.2f}', w / k, n, marge=None, haut=5, bas=1.2); L.image(f, x, y, w=w, alt='Lignes du cahier')
    if rep and c:
        R = rep if isinstance(rep, list) else [rep]; pt = min(11, lp * 1.38)
        while pt > 7:
            l = [z for r in R for z in couper(r, w - 7, pt)]
            if len(l) <= n: break
            pt -= .5
        if len(l) > n: txt(L, x, y, w, H, [[(r, {'ital': True, 'gras': True})] for r in R], 9, True, mini=6.5, interl=1, nom='Réponse')
        else: [L.forme('rect', x, y + k * (5 + 8 * i) - 4.7, w, 6, None, None, [[(z, {'ital': True, 'gras': True})]], pt, marge=(1, 0), nom='Réponse') for i, z in enumerate(l)]
    return y + H
def main_(L, x, y, w, n, k, contenu, nom, e=1, haut=5, bas=1.2, marge=None):
    H = k * (haut + 8 * e * (n - 1) + bas)
    if not isinstance(L, Nul): f, _, _ = bande(nom, w / k, n, contenu, marge=marge, haut=haut, bas=bas, e=e); L.image(f, x, y, w=w, alt='Lignes du cahier')
    return y + H
def tete(L, s, p, c):
    L.nom = f'page {p}'; L.boite(8, 7, 194, 10, r=3, ep=1.25); L.forme('roundRect', 10, 8.6, 17, 6.8, NOIR, None, s['code'], 11, True, BL, 'c', marge=(0, 0), nom='Code')
    txt(L, 29, 7.4, 74, 9.2, s.get('titre', s['t']), 11.5, True, marge=(0, 0), interl=1, nom='Titre'); txt(L, 104, 8, 96, 8, 'Corrigé' if c else 'Prénom et nom : ………………………………      Date : …… / ……', 13 if c else 9.5, c, al='d' if c else 'g', marge=(0, 0), nom='Nom et date'); return 19
def img(s, i): return i if s['n'] == 1 else om(i)
def trous(L, s, x, y, w, col, c, prem):
    cw = w / col
    for i, (a, m, b) in enumerate(s['trous']):
        v = '……' if len(m) == 1 else (m[0] if prem else '') + '…' * 9; a, b = a.replace(' /', ''), b.replace(' /', ''); txt(L, x + (i % col) * cw, y + (i // col) * 6.8, cw - 1, 6.8, [[(a, {}), (m if c else v, {'gras': c, 'ital': c}), (b, {})]], 10.5, marge=(.5, 0), nom=f'Phrase {i + 1}')
    return y + 6.8 * -(-len(s['trous']) // col)
def quest(L, x, y, w, i, q, hq, n, lp, rep, c, aide=None, preuve=None):
    L.pastille(x, y + .2, 'abcd'[i], 4.4, False, 8); txt(L, x + 5.6, y, w - 5.6, hq, q, 9.5, marge=(0, .35), interl=1, an='h', nom='Question'); y += hq
    if aide: txt(L, x + 5.6, y, w - 5.6, 4.3, [[('Aide : ', {'gras': True}), (aide, {})]], 8.5, marge=(0, 0), interl=1, coul=G1, nom='Aide'); y += 4.3
    y = lignes(L, x, y, w, n, lp, rep, c)
    if preuve: txt(L, x, y + .3, w, 4.6, [[('Preuve : phrase ', {}), (', '.join(str(a + 1) for a in preuve) if c else '……', {'gras': c})]], 8.5, al='d', marge=(0, 0), nom='Preuve'); y += 4.9
    return y
def hq_(s, qs, w): return max(5, min(13.4, max(ht([q['q']], (w - 5.6) / 1.06, 9.5, False, 1) for q in qs) + .8))
def page1(L, s, c, cf):
    nl, lp, htx = cf; n = s['n']; Q4 = n in (15, 20, 21); p = s['p']; y = tete(L, s, 1, c)
    y = tag(L, y, 1, 'Je lis à la maison', 'Trois jours de suite, à voix haute, à quelqu\'un de ma famille.')
    for i, (m, im) in enumerate(zip(s['mots'], p['im'])):
        x = 8 + i * 24.4; L.boite(x, y, 23.2, 15.5, r=2)
        if m == 'la date' and not im: L.boite(x + 2.5, y + 2.5, 18.2, 5.5, '29 / 12 / 2026', r=1, pt=6.5, al='c', marge=(0, 0))
        else: L.image(img(s, im) if im else 'p-stylo' if n == 1 else 'p-bulle', x + 3, y + 1, 17.2, 8.8, m)
        txt(L, x, y + 9.9, 23.2, 5.4, m, 10, True, al='c', marge=(.2, 0), interl=1, nom='Mot')
    y += 16.6
    for i, q in enumerate(s['phrases']): txt(L, 8 + (i % 2) * 97.5, y + (i // 2) * 6.6, 96.5, 6, [[(f'{i + 1}.  ', {'gras': True}), (q, {})]], 10, boite=True, r=2, marge=(1.5, 0), interl=1)
    y += 14; R, TI = s['retours'], s['titres']; paras = [[(s['t'], {'gras': True})]] if not TI else []; k = 0
    for i, q in enumerate(s['phr']):
        o = {'gras': True} if i in TI else {}; q = q.lstrip('\n')
        num = [(f'{i + 1} ', {'gras': True, 'coul': G1, 'pt': 7})]
        if i == 0 or i in R or (i == 1 and 0 in TI): paras.append(num + [(q, o)])
        else: paras[-1] += [(' ', {})] + num + [(q, o)]
    WT = 136 if len(paras) > 5 else 116; txt(L, 8, y, WT, htx, paras, 11.5, boite=True, ep=1.25, marge=(2.5, .8), interl=1.12, mini=8); WT == 136 or L.image(p['ti'] if n == 1 else om(p['ti']), 125.5, y + 2, 18, htx - 4, s['t'])
    C = [('Jour', 9), ('Minutes', 14), ('Mots à relire', 19), ('Parent', 14.5)]; xx = 145.5; hr = (htx - 5.4) / 3
    for t, w in C:
        L.forme('rect', xx, y, w, 5.4, G3, NOIR, t, 7.5, True, al='c', marge=(0, 0), ep=.75, nom='Titre'); [L.forme('rect', xx, y + 5.4 + i * hr, w, hr, BL, NOIR, str(i + 1) if t == 'Jour' else '', 9, True, al='c', marge=(0, 0), ep=.75, nom='Case') for i in range(3)]; xx += w
    y += htx + 2
    # 2A
    y = tag(L, y, '2A', 'Je comprends, avec aide', 'Avec l\'enseignant. Le texte est au-dessus.'); T_ = [s['trous'][i][1] for i in (2, 0, 3, 1)]; bx = 'Complète avec la boîte. Un signe ou un mot.' if n == 16 else 'Complète avec la boîte à mots.'
    def boite(x, w): L.boite(x, y + 5.4, w, 6.2, None, r=2, fill=G3, ep=1); [txt(L, x + 1 + i * (w - 1) / 4, y + 6, (w - 1) / 4 - 1, 5, m, 9.5, True, boite=True, trait=None, r=2, al='c', marge=(0, 0), interl=1) for i, m in enumerate(T_)]
    if Q4:
        cons(L, 8, y, 194, 1, bx); boite(8, 194); y2 = trous(L, s, 8, y + 12.2, 194, 2, c, False) + .6; cons(L, 8, y2, 194, 2, 'Réponds aux questions. Les aides sont écrites.'); y2 += 5.6
        for i, q in enumerate(s['questions']):
            if i == 2: y2 = z
            z = quest(L, 8 + (i % 2) * 98, y2, 96, i, q['q'], hq_(s, s['questions'], 96), nl, lp, [q['r']], c, q['indice']) + .8
        y = z
    else:
        cons(L, 8, y, 92, 1, bx); boite(8, 92); y1 = trous(L, s, 8, y + 12.2, 92, 1, c, False); x = 104; cons(L, x, y, 98, 2, 'Vrai ou faux ? Coche la bonne case.'); yy = y + 5.6
        for i, (q, v, _) in enumerate(s['vf']):
            txt(L, x, yy + i * 5.6, 70, 5.4, q, 10, marge=(1, 0), interl=1, nom='Phrase')
            for j, (t, a) in enumerate([('vrai', 72), ('faux', 85)]): bon = c and v == (j == 0); L.forme('rect', x + a, yy + i * 5.6 + 1, 3.4, 3.4, NOIR if bon else BL, NOIR, nom='Case ' + t); txt(L, x + a + 4.4, yy + i * 5.6, 9, 5.4, t, 9.5, bon, marge=(0, 0), nom=t)
        yy += 17.4; q = s['questions'][0]; h_ = max(5, ht([q['q']], 91.8 / 1.06, 10, True, 1) + .3); cons(L, x, yy, 98, 3, q['q'], h_); yy += h_; txt(L, x + 6.2, yy, 91.8, 4.3, [[('Aide : ', {'gras': True}), (q['indice'], {})]], 8.5, marge=(0, 0), coul=G1, interl=1, nom='Aide'); y = max(y1, lignes(L, x, yy + 4.4, 98, 2, lp, [q['r']], c)) + 1.4
    # 2B
    y = tag(L, y, '2B', 'Je comprends', 'Seul. Je cherche la réponse dans le texte.'); cons(L, 8, y, 194, 1, 'Complète avec . ou ? ou ! et trouve le mot.' if n == 16 else 'Complète. La première lettre du mot est donnée.'); y = trous(L, s, 8, y + 5.2, 194, 2, c, True) + .5; Q = s['questions'][:4 if Q4 else 3]; col = 2 if Q4 else 3; w = (194 - (col - 1) * 2) / col; h_ = hq_(s, Q, w)
    if not Q4: cons(L, 8, y, 194, 2, 'Réponds aux questions.'); y += 5.6
    for i, q in enumerate([] if Q4 else Q):
        if i == col: y = z
        z = quest(L, 8 + (i % col) * (w + 2), y, w, i, q['q'], h_, nl if Q4 else 2 if nl == 1 else nl, lp, [q['r']], c) + .8
    y = y + .6 if Q4 else z + .4
    # 2C
    y = tag(L, y, '2C', 'Je comprends, défi', 'Seul. Je prouve ma réponse avec le numéro de la phrase du texte.'); cons(L, 8, y, 194, 1, 'Remets les mots en ordre et écris la phrase.'); y += 5.6; D = s['desordre'] if 'desordre' in s else desordre(s); long_ = len(D) == 2 and max(sum(larg(q, 9, True) + 4 for q in m) for m, _ in D) > 97
    LW = [sum(larg(q, 9, True) + 4 for q in m) for m, _ in D]; LW = [w_ * (194 - 2 * (len(D) - 1)) / sum(LW) for w_ in LW] if len(D) > 2 else [96] * 2
    for i, (m, r) in enumerate(D):
        cw = 194 if long_ else LW[i]; x0 = x = 8 if long_ else 8 + sum(LW[:i]) + 2 * i; pt = 10
        while sum(larg(q, pt, True) + 4 for q in m) > cw and pt > 7: pt -= .5
        if i and long_: y = z
        for q in m: a = larg(q, pt, True) + 3; L.boite(x, y, a, 5.6, q, r=1.5, pt=pt, gras=True, al='c', marge=(0, 0), tirets=True, ep=.75, nom='Étiquette'); x += a + 1
        x = x0; z = lignes(L, x, y + 5.8, cw, 1 if Q4 or long_ or all(large(b, 24) / 12 * lp / 8 < (194 if long_ else w_) - 4 for (_, b), w_ in zip(D, LW)) else 2, lp, [r], c) + .9
    y = z; Q = list(enumerate(s['questions']))[-(4 if Q4 else 3):]; cons(L, 8, y, 194, 2, 'Pour 2B et 2C : réponds aux questions. Pour 2C : écris aussi le numéro de la phrase qui le prouve.' if Q4 else 'Réponds, puis écris le numéro de la phrase qui le prouve.'); y += 5.6; h_ = hq_(s, [q for _, q in Q], w)
    if n == 1: Q = Q[-2:]; col = 2; w = 96
    for j, (i, q) in enumerate(Q):
        if j == col: y = z
        z = quest(L, 8 + (j % col) * (w + 2), y, w, j, q['q'], h_, nl if Q4 else 2 if nl == 1 else nl, lp, [q['r']], c, preuve=p['qp'][i]) + .6
    return z
def page2(L, s, c, cf):
    np_, lp, kt, cop = cf; n = s['n']; p = s['p']; k = 'c' if c else 'v'; y = tete(L, s, 2, c)
    # production, commune aux trois niveaux
    y = tag(L, y, 2, 'J\'écris mes phrases', 'Pour tous, après les questions. Quatre minutes, puis je relis en vert.'); d, court, lg = p['pm']; hp = max(5.2, ht([s['prod']], 132 / 1.06, 10, True, 1) + .4); txt(L, 8, y, 134, hp, s['prod'], 10, True, marge=(0, 0), interl=1, nom='Consigne'); z = lignes(L, 8, y + hp, 134, np_, lp, lg if len(lg) <= np_ else court, c); H = z - y
    txt(L, 145, y, 57, H, [[('2A : ', {'gras': True}), ('je commence par « ' + d + ' … ».', {})], [('2B : ', {'gras': True}), ('toute la consigne.', {})], [('2C : ', {'gras': True}), ('toute la consigne et une phrase de plus.', {})], '☐ une majuscule   ☐ la fin : . ? !', '☐ un espace entre les mots'], 9.5, boite=True, fill=G3, trait=None, marge=(2, .6), interl=1.08); y = z + 1.8
    # fiche 3
    MM = 'lit' if n == 1 else modele(n, s); y = tag(L, y, 3, 'J\'écris', 'Pieds au sol, dos droit, feuille penchée, trois doigts sur le stylo.'); cons(L, 8, y, 194, 1, f'Pars du point blanc, repasse, puis écris « {MM} » seul sur la ligne 3.'); y += 5.4; maxi = 194 / kt - 22; r = 9
    while large(' '.join(l for l in s['le'] for _ in range(r)), 48) / 12 > maxi and r > 1: r -= 1
    t1 = ' '.join(l for l in s['le'] for _ in range(r)); t2 = MM
    while large(t2 + ' ' + MM, 48) / 12 < maxi: t2 += ' ' + MM
    y = main_(L, 8, y, 194, 3, kt, [(0, 6, t1, 'point'), (1, 6, t2, 'point')] + ([(2, 6, t2, 'eleve')] if c else []), f'c3a{n}{k}', 2, 13, 6) + 1; q = lp / 8; dp = s['dphrase']
    cons(L, 8, y, 194, 2, 'Le modèle est caché : écris les trois mots.' if not dp else 'Dictée : j\'écris les trois mots, puis la phrase.'); y += 5.6; W = 194 / q; ph = couper_main(dp, W - 14) if dp else []; tm = max(large(m, 24) / 12 for m in s['ml']) + 10; assert tm < W / 3 + 6, (n, 'mots', tm)
    yd = y; y = main_(L, 8, y, 194, 1 + max(len(ph), 2 if dp else 1), q, [(0, 7 + i * W / 3, m, 'eleve') for i, m in enumerate(s['ml'])] + [(1 + i, 6, l, 'eleve') for i, l in enumerate(ph)] if c else [], f'c3b{n}{k}') + .8; [L.pastille(8.5 + i * 64.7, yd + q * 5 - 4.3, i + 1, 4, False, 7.5) for i in range(3)]
    txt(L, 8, y, 194, 5, [[('Je vérifie en vert :  ', {'gras': True}), ('☐ mes lettres touchent la ligne     ☐ les accents     ☐ un espace entre les mots', {})]], 9.5, boite=True, fill=G3, trait=None, marge=(2, 0), interl=1); y += 6
    C = [x for x in dict.fromkeys([re.sub(r'\s*/\s*', ' ', z) for z in s['phrases']] + ([dp] if dp else [])) if ecrivable(x)] or [dp]; x = min(C, key=lambda t: abs(len(t) - 32)); l = couper_main(x, W - 12); cons(L, 8, y, 194, 3, 'Tu as fini ? Copie la phrase.'); y = main_(L, 8, y + 5.6, 194, len(l) * (1 + cop), q, [(i, 6, z, 'plein') for i, z in enumerate(l)] + ([(len(l) + i, 6, z, 'eleve') for i, z in enumerate(l)] if c else []), f'c3c{n}{k}') + 1.8
    # fiche 5
    y = tag(L, y, 5, 'Je reprends pas à pas', 'Avec l\'enseignant, au rituel de la séance suivante.'); y0 = y; cons(L, 8, y, 58, 1, 'Lis trois fois et colorie.'); y += 5.8
    for i, m in enumerate(s['mots'][:6]): L.boite(8, y + i * 5.7, 58, 5.2, None, r=1.5, ep=.75); txt(L, 9.5, y + i * 5.7, 36, 5.2, m, 10, True, marge=(.5, 0), interl=1, nom='Mot'); [L.forme('ellipse', 47 + j * 6, y + i * 5.7 + .7, 3.8, 3.8, BL, NOIR, ep=.75, nom='Rond') for j in range(3)]
    x = 69; cons(L, x, y0, 68, 2, 'Trace, puis écris la ligne 2 seul.'); mm = MM
    while large(mm + ' ' + MM, 48) / 12 < 68 / .5 - 14: mm += ' ' + MM
    b = main_(L, x, y0 + 5.6, 68, 2, .5, [(0, 5, mm, 'point')] + ([(1, 5, mm, 'eleve')] if c else []), f'c5a{n}{k}', 2, 13, 6); cons(L, x, b + 1, 68, 3, 'Lis groupe par groupe.'); G = min((g for i, g in enumerate(s['groupes']) if i not in s['titres'] and len(g) > 1), key=lambda g: (sum(larg(z, 10, True) + 4 for z in g) > 68, abs(len(' '.join(g)) - 30))); pt = 11
    while sum(larg(g, pt, True) + 4 for g in G) > 68: pt -= .5
    xx = x
    for g in G: a = larg(g, pt, True) + 3; L.boite(xx, b + 6.6, a, 5.6, g, r=2, pt=pt, gras=True, al='c', marge=(0, 0), nom='Groupe'); xx += a + 1
    x = 140; cons(L, x, y0, 62, 4, 'Relie chaque mot à son image.'); I_ = [(m, i) for m, i in zip(s['mots'], p['im']) if i][:3]; IM = [I_[2], I_[0], I_[1]]
    for i in range(3): yy = y0 + 5.8 + i * 7.6; txt(L, x, yy, 27, 6, I_[i][0], 9.5, True, boite=True, r=2, al='c', marge=(0, 0), interl=1); L.forme('ellipse', x + 28.5, yy + 2.2, 1.6, 1.6, NOIR, NOIR, nom='Point'); L.forme('ellipse', x + 42.5, yy + 2.2, 1.6, 1.6, NOIR, NOIR, nom='Point'); L.boite(x + 45.5, yy - .3, 16, 7, r=1.5, ep=.75); L.image(img(s, IM[i][1]), x + 46.5, yy + .1, 14, 6.2, 'Image à relier')
    if c: a = y0 + 8.8; L.fleche(x + 30, a, x + 42.5, a + 7.6); L.fleche(x + 30, a + 7.6, x + 42.5, a + 15.2); L.fleche(x + 30, a + 15.2, x + 42.5, a)
    yy = y0 + 29.2; cons(L, x, yy, 62, 5, f'Regarde, cache, écris : « {s["ml"][0]} ».'); lignes(L, x, yy + 5.6, 62, 1, 7, [s['ml'][0]], c); y = max(y0 + 5.8 + 6 * 5.7, yy + 11.4) + 1.6
    L.trait(6, y, 204, y, .75, True, G1); L.image('p-ciseaux', 7, y - 2.3, 4.6, 4.6, 'Ciseaux'); y += 1.8
    # fiche 4
    y = tag(L, y, 4, 'Mon billet de sortie', 'Prénom et nom : ……………………………………………………'); q_, r_, rl, _ = p['b2']; cons(L, 8, y, 78, 1, 'Écris les trois mots que tu entends.'); z = lignes(L, 8, y + 5.6, 78, 3, lp, s['ml'], c); x = 90; hq = max(5.2, ht([q_], 105.8 / 1.06, 10, True, 1) + .3); cons(L, x, y, 112, 2, q_, hq); lignes(L, x, y + max(hq, 5.6), 112, 2, lp, [rl], c)
    for i, (t, v) in enumerate([('J\'ai réussi', 4653), ('J\'ai presque réussi', 0), ('J\'ai besoin d\'aide', -4653)]): L.forme('smileyFace', x + i * 37, z - 4.6, 5, 5, BL, NOIR, adj={'adj': v}, nom='Visage'); txt(L, x + 6 + i * 37, z - 4.6, 31, 5, t, 9, marge=(0, 0), interl=1, nom=t)
    return z
CF1 = [(nl, lp / 4, h) for nl, lp, h in [(3, 33, 44), (3, 32, 40), (3, 32, 36), (3, 30, 36), (3, 28, 34), (2, 32, 42), (2, 32, 38), (2, 31, 36), (2, 30, 36), (2, 30, 33), (2, 29, 33), (2, 28, 33), (2, 27, 33), (2, 26, 31), (2, 25, 30), (2, 24, 30)]]
CF2 = [(5, 8.5, .8, 2), (5, 8.25, .76, 2), (4, 8, .74, 2), (4, 8, .7, 2), (4, 8, .74, 1), (4, 8, .7, 1), (4, 8, .66, 1), (4, 7.75, .64, 1), (4, 7.5, .62, 1), (3, 7.75, .62, 1), (3, 7.5, .6, 1), (3, 7.25, .58, 1), (3, 7, .56, 1), (3, 6.75, .54, 1), (3, 6.5, .52, 1), (3, 6.25, .5, 1)]
def deux(L, s, c):
    for f, CF in ((page1, CF1), (page2, CF2)):
        for cf in ([(2, 7.75, 46), (2, 7.5, 44), (2, 7.25, 44), (2, 7, 42), (2, 6.75, 42)] if f is page1 and len(s['retours']) + len(s['titres']) > 4 else []) + CF:
            Nul.alertes = []; fin = f(Nul(), s, c, cf)
            if fin <= 290: break
        else: L.alertes.append(f'{s["code"]} {f.__name__} trop longue : {fin:.0f}')
        L.page(); f(L, s, c, cf); c or print(s['code'], f.__name__, cf, round(fin))
def seance1():
    from fr01 import MOTS, DESS, PHRASES, TXT, QR, VF; import fr01_fiches as F
    R = ['Elle s\'assoit le dos droit.', 'Ils touchent le sol.', 'Elle forme chaque lettre lentement.', 'Elle vérifie que tout le monde peut la lire.']
    return dict(n=1, code='FR 01', titre='Je me prépare à bien écrire', t='Lila apprend à bien écrire', mots=MOTS, phrases=PHRASES, phr=TXT, retours=set(), titres=set(), trous=F.LISTE, vf=[v[:3] for v in VF], questions=[dict(q=q, r=r, indice='cherche la phrase qui commence par « D\'abord ».' if i == 0 else '') for i, ((q, _, _), r) in enumerate(zip(QR, R))],
        desordre=[(m.split(' / '), r) for m, r in F.DESORDRE], prod='Écris deux conseils pour bien écrire. Commence par « Je ».', ml=['un lit', 'la date', 'le dos'], dphrase=None, le='lit', groupes=[['D\'abord,', 'elle s\'assoit', 'le dos droit.']],
        p=dict(im=DESS, ti='bureau', qp=[[q[2]] for q in QR], pm=('Je', ['Je pose mes pieds au sol.', 'Je tiens mon stylo avec trois doigts.'], ['Je pose mes pieds au sol.', 'Je tiens mon stylo avec trois doigts.', 'Je penche un peu ma feuille.']), b2=('Où sont les deux pieds de Lila ? Réponds par une phrase.', 'Ils touchent le sol.', 'Ils touchent le sol.', 1)))
