"""Fiches de l'élève en deux pages (une feuille recto verso) et leur corrigé. Les numéros 1, 2A, 2B, 2C, 3, 4 et 5 restent ceux du PowerPoint."""
import ma_fiches as M; from ma_fiches import *
ToileWord.mini = 6
def ht(P, w, pt, gras, interl):
    h = 0
    for p in P:
        rs = [(p, {})] if isinstance(p, str) else p; lig, cur, q0 = 1, 0, pt
        for t, o in rs:
            q = pt + o.get('dp', 0); q0 = max(q0, q)
            for m in re.findall(r'\S+\s*', feuille.typo(t)):
                a, b = larg(m, q, o.get('gras', gras)), larg(m.rstrip(), q, o.get('gras', gras))
                if cur + b > w and cur: lig += 1; cur = 0
                cur += a
        h += lig * q0 * 1.19 * interl * .3528
    return h
def txt(L, x, y, w, h, t, pt=10, gras=False, mini=6.5, marge=(1, .3), interl=1.05, boite=False, **k):
    """Texte ajusté à son cadre : la taille descend par demi-point jusqu'à ce que tout tienne."""
    P = t if isinstance(t, list) else [t]
    while pt > mini and ht(P, (w - 2 * marge[0]) / 1.07, pt, gras, interl) > h - 2 * marge[1]: pt -= .5
    if boite: L.boite(x, y, w, h, P, r=k.pop('r', 2.5), pt=pt, gras=gras, marge=marge, interl=interl, **k)
    else: L.forme('rect', x, y, w, h, None, None, P, pt, gras, marge=marge, interl=interl, nom=k.pop('nom', 'Texte'), **k)
def tag(L, y, n, titre, note='', x=8, w=194):
    L.forme('roundRect', x, y, 11, 6.4, NOIR, None, str(n), 11, True, BL, 'c', marge=(0, 0), nom=f'Fiche {n}'); txt(L, x + 13, y, 72, 6.4, titre, 11, True, marge=(0, 0), nom='Titre')
    if note: txt(L, x + 85, y, w - 85, 6.4, note, 8.5, marge=(0, 0), al='d', coul=G1, nom='Conseil')
    L.trait(x, y + 7, x + w, y + 7, .75)
def rep_(L, x, y, w, t, c, pt=9.5):
    ligne(L, x, y + 5.6, w)
    if c and t: txt(L, x, y, w, 5.8, [[(t, {'ital': True, 'gras': True})]], pt, True, nom='Réponse')
CAHIER = 'Je dessine sur mon cahier.'
def cas(L, n, k, i, q, r, x, y, w, h, c):
    """Un exercice dans un petit cadre."""
    O = poser_op(q); L.boite(x, y, w, h, r=2); L.pastille(x + 1, y + 1, 'abcd'[i], 5, False, 8.5); ex = explic(n, k, i) if k in 'ABC' or k == 'billet' else None
    if O:
        txt(L, x + 7, y + .8, w - 8, 5.6, q, 10.5, True, marge=(0, 0), nom='Calcul'); W, H = taille(O); lib = k in ('A', 'R'); ha = h - 8
        if c:
            tx = [p[0] for p in O.pas]; k1 = min((w - 6) / W, (ha - 7) / H, .13); dessous = ha - 7 - H * k1
            if ht(tx, (w - 4) * .97, 7.5, False, 1) < dessous: dessiner(ToileWord(L, x + (w - W * k1) / 2, y + 7.5, k1), O); txt(L, x + 1.5, y + 8 + H * k1, w - 3, dessous - .5, tx, 9, marge=(0, 0), al='c', interl=1, nom='Étapes')
            else:
                kk = min(w * .56 / W, (ha - 7) / H, .15); dessiner(ToileWord(L, x + 3, y + 7.5, kk), O); xx = x + 4 + W * kk; ww = x + w - xx - .8
                if ht(tx, ww * .97, 6.5, False, 1) < ha - 7: txt(L, xx, y + 7.5, ww, ha - 7, tx, 8.5, marge=(0, 0), an='h', interl=1, nom='Étapes')
            txt(L, x + 1, y + h - 6.5, w - 2, 6, '= ' + rep(r).replace('quotient ', '').replace(', reste', ' reste'), 11, True, al='c', marge=(0, 0), nom='Résultat')
        elif lib:
            txt(L, x + 1.5, y + 6.6, w - 3, 6.6, [[('Je commence', {'gras': True}), (' : ', {}), (aide1(O), {})]], 8, marge=(0, 0), interl=1, nom='Aide'); kk = min((w - 5) / W, (ha - 7.5) / H, .15); dessiner(ToileWord(L, x + (w - W * kk) / 2, y + 14.3, kk), O, cadre=True, vide=True)
        else: carreaux(L, x + 1, y + 7.2, w - 2, h - 7.8, 4.5)
        return
    s_ = signe(q); hq = next((v for v in (5.2, 8.6, 12, 15) if ht([s_], (w - 9) / 1.03, 9.5, True, 1) <= v), 15); txt(L, x + 7, y + .8, w - 8, hq, s_, 9.5, True, marge=(0, 0), interl=1, an='h' if hq > 6 else 'm', nom='Question'); sp = appui(n, k, i, c); bas = y + h - 7; haut = y + hq + 2
    if sp:
        W, H, _ = dessin(Muette(), *sp); hd = H * min((w - 3) / W, .17); lib = bas - haut - (5 if c and ex else .5)
        if lib - hd > 12 and re.search(r'\d', q) and not re.match('(Trace|Lis|«)', q): dess(L, sp, x + 1.5, haut + 1, w - 3, hd); c or carreaux(L, x + 1, haut + hd + 3, w - 2, lib - hd - 3, 4.5)
        else: dess(L, sp, x + 1.5, haut, w - 3, lib)
    elif re.search('^Trace', q) and not c: (n, k) == (16, 'C') and txt(L, x + 1.5, haut + 3, w - 3, 6, CAHIER, 9, al='c', nom='Conseil')
    elif not c and bas - haut > 9: carreaux(L, x + 1, haut + .3, w - 2, bas - haut, 4.5)
    if c and ex: hh = 5 if sp else min(18, bas - haut - 1); txt(L, x + 1.5, bas - hh if sp else haut + 1, w - 3, hh, ex, 9, mini=6, marge=(0, 0), al='c', nom='Explication')
    rep_(L, x + 2, y + h - 6.8, w - 4, rep(r), c)
def pb(L, n, k, y, h, c):
    q, r = Z[n]['pb'][k]; ph = [p.strip() for p in phrases(r)]; cal, ans = (' '.join(ph[:-1]), ph[-1]) if len(ph) > 1 else ('', r); cal, ans, tr = PBX.get((n, k), (cal, ans, None)); tr = tr or trou(ans); lab = lambda t, x, yv: L.forme('roundRect', x, yv, 21, 5.4, NOIR, None, t, 8.5, True, BL, 'c', marge=(0, 0), nom=t)
    L.pastille(8, y + .5, 2, 6, True, 9.5); txt(L, 15.5, y, 85, h - 15.5, q, 10.5, boite=True, fill=G3, trait=None, marge=(2, .6)); ch = ' '.join(x.strip() for x in phrases(q) if '?' in x) or phrases(q)[-1].strip(); yy = y + h - 14; lab('Je cherche', 8, yy + .2)
    rep_(L, 30, yy - .3, 70.5, ch, c, 9); xx = 104; lab('Je dessine' if n in (8, 15, 16) else 'Je calcule', xx, y)
    if c: txt(L, xx + 22.5, y, 75.5, h - 8, cal, 11, True, boite=True, marge=(2, .5))
    else:
        carreaux(L, xx + 22.5, y, 75.5, h - 8, 4.5)
        if (n, k) == (16, 'B'): txt(L, xx + 30, y + 9, 60, 7, CAHIER, 10, boite=True, trait=None, al='c')
    yy += 7; lab('Je réponds', 8, yy + .2)
    if k == 'A' and not c: ligne(L, 30, yy + 5.4, 172); txt(L, 30, yy - .2, 172, 5.6, tr, 10, nom='Phrase à compléter')
    else: rep_(L, 30, yy - .3, 172, ans, c, 10)
def bloc2(L, n, k, y, H, hp, c):
    z = Z[n]; t, p, qui, m, quand = NIV[k]; ops = sum(1 for q, _ in z[k] if poser_op(q)); tag(L, y, '2' + k, t, 'Utilise le graphique de la leçon.' if n == 18 else quand); y += 8.2; E_ = z[k]; w = (194 - 3 * 1.6) / 4; LG = {(16, 'A'): [39, 36, 36, 78.2], (16, 'B'): [41, 37, 74, 37.2]}.get((n, k), [w] * 4)      # place pour tracer 6 cm
    for i, (q, r) in enumerate(E_): cas(L, n, k, i, q, r, 8 + sum(LG[:i]) + i * 1.6, y, LG[i], H, c)
    if len(E_) == 3:
        x = 8 + 3 * (w + 1.6); L.boite(x, y, w, H, r=2, tirets=True); txt(L, x + 1.5, y + .8, w - 3, 5.4, 'J\'invente un exercice', 9.5, True, marge=(0, 0), nom='Titre'); txt(L, x + 1.5, y + 6, w - 3, 7, 'Mon voisin le résout. Je vérifie sa réponse.' if not c else 'Réponse libre. Le voisin vérifie le calcul.', 8, marge=(0, 0), interl=1, nom='Consigne'); carreaux(L, x + 1, y + 13.6, w - 2, H - 14.2, 4.5)
    pb(L, n, k, y + H + 1.8, hp, c); return y + H + 1.8 + hp + 1.6
def tete(L, n, p, c=False):
    code = f'MA {n:02d}'; L.nom = f'page {p}'; L.boite(8, 7, 194, 10, r=3, ep=1.25); L.forme('roundRect', 10, 8.6, 17, 6.8, NOIR, None, code, 11, True, BL, 'c', marge=(0, 0), nom='Code')
    txt(L, 29, 7.4, 74, 9.2, OBJ_T[n], 11.5, True, marge=(0, 0), interl=1, nom='Titre'); txt(L, 104, 8, 96, 8, 'Corrigé' if c else 'Prénom et nom : ………………………………      Date : …… / ……', 13 if c else 9.5, c, al='d' if c else 'g', marge=(0, 0), nom='Nom et date')
OBJ_T = {n: Z[n]['t'] for n in Z}
def page1(L, n, c):
    z = Z[n]; L.page(); tete(L, n, 1, c); y = 19.5; tag(L, y, 1, 'Ma leçon', 'À la maison. Signature d\'un parent : ……………………………'); y += 8.4; H = 47
    t = [f'{i + 1}. {r}' for i, r in enumerate(z['retenir'])] + ([' '.join(q for q, _ in REGLES[n]['formule'])] if n in REGLES else []); txt(L, 8, y, 88, 28, [[('Je retiens.', {'gras': True})]] + t, 10, boite=True, ep=1.5, marge=(2.5, .8), interl=1.08)
    C = z['cm']; txt(L, 8, y + 29.5, 88, H - 29.5, [[('L\'astuce de calcul', {'gras': True})], C['regle'], 'Exemple : ' + C['ex'][0] + '. ' + '. '.join(C['ex'][1:]) + '.'], 9.5, boite=True, fill=G3, trait=None, marge=(2.5, .6))
    O = poser_op(z['modele']['q']); w, h = dims(z); tit = 4 if O and O.signe != '÷' else 0; L.boite(98, y, 104, H, r=2.5); txt(L, 100, y + .6, 100, 5, 'Je regarde l\'exemple' + (' : ' + z['modele']['q'] if larg(z['modele']['q'], 9.5, True) < 62 else '.'), 9.5, True, marge=(0, 0), nom='Titre'); k = min(50 / w, (H - 9 - tit) / h, .165); visuel(ToileWord(L, 99 + (51 - w * k) / 2, y + 7 + tit + (H - 9 - tit - h * k) / 2, k), z)
    pp = z['modele'].get('pas') if z['modele']['vis']['type'] == 'partage' or not O else O.pas; hp = (H - 8) / len(pp)
    for i, (a, b) in enumerate(pp): yy = y + 6.5 + i * hp; L.pastille(151.5, yy + .4, i + 1, 4.6, pt=8); txt(L, 157, yy, 44, hp - .3, [[(a, {'gras': True})], b], 8.5, marge=(0, 0), an='h', interl=1, nom=f'Étape {i + 1}')
    y += H + 1.6
    for i, (q, r) in enumerate(C['items']): sg = signe(q) if '…' in signe(q) else q + ' = …'; txt(L, 8 + i * 32.5, y, 31.5, 7.4, sg.replace('…', rep(r)) if c else sg.replace('…', '……'), 9.5, c, boite=True, r=2, marge=(1.2, 0), al='c')
    y += 9.4; R = (289 - y) / 2; hp = 34; H2 = R - 8.2 - 1.8 - hp - 1.6; y = bloc2(L, n, 'A', y, H2, hp, c); bloc2(L, n, 'B', y, H2, hp, c)
def page2(L, n, c):
    z = Z[n]; L.page(); tete(L, n, 2, c); y = 19.5; y = bloc2(L, n, 'C', y, 41, 34, c); H = 49
    # fiche 3
    tag(L, y, 3, 'Dans la vie', 'Exercice 1 : à deux. Exercice 2 : si tu as fini.'); y += 8.2; q, r, ind = z['reinv']; ph = [p.strip() for p in phrases(r)]; L.pastille(8, y + .5, 1, 6, True, 9.5); txt(L, 15.5, y, 88.5, 17, q, 10, boite=True, fill=G3, trait=None, marge=(2, .5)); txt(L, 8, y + 17.6, 96, 6.4, [[('Indice : ', {'gras': True}), (ind, {})]], 8.5, marge=(1, 0), nom='Indice'); v = ' '.join(p for p in ph if re.search(r'\d.*[=<>÷×]', p)) or r
    if c: txt(L, 8, y + 24.5, 96, H - 32, v, 10.5, True, boite=True, marge=(2, .5))
    else:
        carreaux(L, 8, y + 24.5, 96, H - 32, 4.5)
        if n == 18: txt(L, 26, y + 29, 60, 7, CAHIER, 10, boite=True, trait=None, al='c')
    rep_(L, 8, y + H - 6.6, 96, ph[-1], c); E = z['err']; x = 107; L.pastille(x, y + .5, 2, 6, True, 9.5); txt(L, x + 7.5, y, 87.5, 6.5, 'Où est l\'erreur ? Corrige-la.', 10, True, marge=(0, 0), nom='Consigne'); L.image('samir', x, y + 8, 12, 17, 'Samir'); L.bulle(x + 14, y + 8, 38, 17, '', (x + 11, y + 14)); txt(L, x + 14.5, y + 8.3, 37, 16.4, [E['q'], [('Réponse : ' + E['faux'], {'gras': True})]], 9.5, al='c', nom='Bulle'); L.boite(x + 54, y + 8, 41, 17, None, r=2); txt(L, x + 55, y + 8.4, 39, 5, 'Ma correction', 8.5, True, marge=(.5, 0), nom='Titre')
    if c: txt(L, x + 55, y + 13.4, 39, 11, E['juste'], 10.5, True, al='c', nom='Correction')
    else: ligne(L, x + 56, y + 23, 37)
    txt(L, x, y + 26, 95, 5.4, 'J\'explique l\'erreur :', 9.5, True, marge=(0, 0), nom='Consigne')
    if c: txt(L, x, y + 31.5, 95, 15, [[(E['pourquoi'], {'ital': True, 'gras': True})]], 9.5, True, an='h', nom='Explication')
    else: [ligne(L, x, y + 38 + j * 8, 95) for j in (0, 1)]
    y += H + 1.8
    # fiche 5
    m, IT = z['remed']; H = 47; tag(L, y, 5, 'Je reprends pas à pas', 'Avec l\'enseignant et le matériel de la fiche 6'); y += 8.2; T_ = []
    for r, mo in zip(z['retenir'], P[n]['mots']): a, b = r.split(mo, 1); T_.append([(a, {}), (mo if c else '………………', {'gras': c, 'ital': c}), (b, {})])
    txt(L, 8, y, 62, H - 16.6, [[('Je complète la leçon.', {'gras': True})]] + T_, 9.5, boite=True, marge=(2, .8), interl=1.12); L.boite(8, y + H - 16, 62, 16, None, r=2.5, fill=G3, trait=None)
    for i, t in enumerate(['je sais redire la règle', 'j\'ai deux réponses justes', 'j\'explique à mon voisin']): L.forme('rect', 10, y + H - 14.6 + i * 4.8, 3.2, 3.2, BL, NOIR, nom='Case'); txt(L, 14.5, y + H - 15.4 + i * 4.8, 54, 4.8, t, 9, marge=(0, 0), nom=t)
    for i, (q, r) in enumerate(IT[:3]): q2 = 'Compare : ' + q if n == 11 else 'Écris en chiffres : ' + q if n == 3 else q; cas(L, n, 'R', i, q2, r, 72 + i * 43.7, y, 42.6, H, c)
    y += H + 2.6; L.trait(6, y, 204, y, .75, True, G1); L.image('p-ciseaux', 7, y - 2.4, 4.6, 4.6, 'Ciseaux'); y += 1.8
    # fiche 4
    tag(L, y, 4, 'Mon billet de sortie', 'Prénom et nom : ……………………………………………………'); y += 8.2; H = 289 - y
    for i, (q, r) in enumerate(z['billet']):
        x = 8 + i * 67
        if n == 18 and i == 1: L.boite(x, y, 65.5, H, r=2); L.pastille(x + 1, y + 1, 'b', 5, False, 8.5); txt(L, x + 7, y + .8, 57, 5.4, q, 9.5, True, marge=(0, 0), nom='Question'); dess(L, ('barres', JOURS, [12, 18, 9, 15]), x + 2, y + 7, 61, H - 15); rep_(L, x + 2, y + H - 6.8, 61, rep(r), c)
        else: cas(L, n, 'billet', i, q, r, x, y, 65.5, H, c)
    x = 143
    for i, (t, v) in enumerate([('J\'ai réussi', 4653), ('J\'ai presque réussi', 0), ('J\'ai besoin d\'aide', -4653)]): L.forme('smileyFace', x, y + .5 + i * 7, 6, 6, BL, NOIR, adj={'adj': v}, nom='Visage'); txt(L, x + 8, y + .5 + i * 7, 50, 6, t, 9.5, marge=(0, 0), nom=t)
    txt(L, x, y + 22, 59, 5, 'Ce que je veux revoir :', 9, marge=(0, 0), nom='À revoir'); [ligne(L, x, y + 33 + j * 7, 59) for j in range(max(1, int((H - 33) // 7) + 1)) if y + 33 + j * 7 < 290]
def deux(L, n, c): page1(L, n, c); page2(L, n, c)
