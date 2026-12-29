"""Fiches du français, S2 à S28 : fiches 1 à 7 de l'élève et corrigé, tirées des mêmes données que le PowerPoint. python3 fr_fiches.py n dossier [noms.json]"""
import sys, json, re
from feuille import *; import ecriture
from ecriture import composer, fin_x, T as LETTRES
from fr_data import seance, QUATRE, LECT, PROD
from commun import om
from seance_fr import MODELE
VIDE = '…' * 14; IT = lambda i, d=1: 'abcd'[i]
def modele(n, s): return MODELE.get(n) or max((m for m in s['mots'] if len(m) < 11 and all(c in LETTRES or c == ' ' for c in m)), key=lambda m: (sum(l in m for l in s['le']), m not in s['ml'], -len(m)))
def tient(t, w, pt, mini=9, gras=False):
    while larg(typo(t), pt, gras) > w and pt > mini: pt -= .5
    return pt
def couper(t, w, pt, gras=True):
    out, cur = [], ''
    for m in typo(t).split(' '):
        if cur and larg(cur + ' ' + m, pt, gras) > w: out.append(cur); cur = m
        else: cur = (cur + ' ' + m).strip()
    return out + [cur]
def large(t, u): return fin_x(composer(t, 0, 0, u))
def couper_main(t, larg_mm, e=1):
    """Coupe un texte écrit à la main selon la largeur en mm."""
    out, cur = [], ''
    for m in t.split(' '):
        if cur and large(cur + ' ' + m, 24 * e) / 12 > larg_mm: out.append(cur); cur = m
        else: cur = (cur + ' ' + m).strip()
    return out + [cur]
ecrivable = lambda t: all(c in LETTRES or c == ' ' for c in t)
def reglure(L, x, y, w, n, rep=None, c=False):
    """n lignes du cahier ; au corrigé, la réponse (texte ou liste de phrases) est écrite dessus."""
    f, _, h = bande(f'rf{w}-{n}', w, n, marge=None, haut=6, bas=2); L.image(f, x, y, w=w, alt='Lignes du cahier')
    if rep and c:
        for pt in (12.5, 11.5, 10.5, 9.5, 8.5):
            l = [z for r in (rep if isinstance(rep, list) else [rep]) for z in couper(r, w - 10, pt)]
            if len(l) <= n: break
        else: L.alertes.append(f'{L.nom} : réponse trop longue {l}')
        for i, r in enumerate(l[:n]): L.ecrit(x + 1, y + 6 + i * 8 - 7.1, w - 2, r, pt)
    return y + h
def msg(L, qui, t, y=37, h=17): L.image(qui, 12, y, 21, h + 3, 'Personnage'); L.bulle(38, y + 1, 160, h - 1, t, (33.5, y + 10), pt=12)
def phrase_trou(L, y, a, m, b, c, prem=False, i=0):
    v = '……' if len(m) == 1 else (m[0] if prem else '') + VIDE
    pt = tient(a.replace(' /', '') + (m if c else v) + b, 174, 14); L.forme('rect', 14, y, 184, 9, None, None, [[(a.replace(' /', ''), {}), (m if c else v, {'gras': c, 'ital': c}), (b.replace(' /', ''), {})]], pt, nom=f'Phrase {i + 1}', marge=(1, 0))
def question(L, y, q, i, droite=0):
    L.pastille(14, y + .5, IT(i), 7, False); L.forme('rect', 24, y, 172 - droite, 8, None, None, q, tient(q, 168 - droite, 13), marge=(0, 0), nom='Question')
def vf(L, y, s, c, pas=11.5):
    for i, (p, v, k) in enumerate(s['vf']):
        o = y + i * pas; L.boite(12, o, 186, pas - 1.5, None, r=4); L.forme('rect', 16, o, 122, pas - 1.5, None, None, p, tient(p, 120, 13), marge=(0, 0), nom='Phrase')
        for j, (t, x) in enumerate([('vrai', 142), ('faux', 170)]): bon = c and v == (j == 0); L.forme('rect', x, o + 2.5, 5, 5, NOIR if bon else BL, NOIR, nom='Case ' + t); L.forme('rect', x + 7, o, 18, pas - 1.5, None, None, t, 12, bon, marge=(0, 0), nom=t)
def prod(L, y, num, s, c, nb, debut=False):
    d, court, long = s['p']['pm']; t = s['prod']; L.exo(y, num, 'J\'écris mes phrases.', 'p-ampoule'); ht = 6 * len(couper(t, 176, 12.5, False)); L.forme('rect', 14, y + 9, 184, ht + 1, None, None, t, 12.5, marge=(0, 0), nom='Consigne de production'); y += 10.5 + ht
    if debut: L.boite(14, y, 184, 8, [[('Je peux commencer par :  ', {}), (d + ' …', {'gras': True})]], r=3, pt=12, fill=G3, trait=None, marge=(3, 0), nom='Début donné'); y += 9
    nb = min(nb, int((276 - y - 2) // 8)); b = reglure(L, 14, y, 124, nb, court if debut or nb < 4 else long, c); hb = min(34, b - y); T_ = ['une majuscule', 'la fin : . ? !', 'un espace entre les mots']
    L.boite(142, y + 1, 56, hb - 1, ([[('Je vérifie en vert', {'gras': True})]] if hb > 26 else []) + ['☐ ' + z for z in T_], r=4, pt=10 if hb > 26 else 9, fill=G3, marge=(3, .5), interl=1.1); return b

def f1(L, s, c):
    p = s['p']; n = s['n']; L.page(); L.entete(s['code'], 1, 'Je lis à la maison', 'p-livre', '10 min', 'À la maison, trois jours de suite'); msg(L, ['lila_parle', 'samir_parle', 'salma', 'amine'][n % 4], 'Je lis à voix haute à quelqu\'un de ma famille. Je ne me presse pas.')
    L.exo(59, 1, 'Lis les mots.', 'p-oeil')
    for i, (m, im) in enumerate(zip(s['mots'], p['im'])):
        x, y = 12 + (i % 4) * 47, 69 + (i // 4) * 26; L.boite(x, y, 45, 24, r=3)
        L.image(om(im), x + 13, y + 1.5, 19, 13.5, m) if im else L.image('p-bulle', x + 16, y + 3, 11, 11, m)
        L.forme('rect', x, y + 15, 45, 8.5, None, None, m, tient(m, 43, 14, gras=True), True, al='c', marge=(0, 0), nom='Mot')
    L.exo(122, 2, 'Lis les phrases sans t\'arrêter entre les mots d\'un même groupe.', 'p-bulle')
    for i, q in enumerate(s['phrases']): L.boite(12, 132 + i * 9.5, 186, 8.5, [[(f'{i + 1}.  ', {'gras': True}), (q, {})]], r=4, pt=tient(q, 170, 13), marge=(4, 0))
    L.exo(171, 3, 'Lis le texte. Respire à la fin de chaque phrase.', 'p-livre'); R, TI = s['retours'], s['titres']; paras = [[(s['t'], {'gras': True})]] if not TI else []
    for i, q in enumerate(s['phr']):
        o = {'gras': True} if i in TI else {}
        if i == 0 or i in R: paras.append([(q, o)])
        else: paras[-1 if paras else 0].append((' ' + q, o)) if i and not (i == 1 and 0 in TI) else paras.append([(q, o)])
    W = 142; pt = 14; haut = lambda pt: sum(len(couper(''.join(z for z, _ in q), W - 9, pt, False)) for q in paras) * pt * 1.17 * 1.18 * .3528
    while haut(pt) > 52 and pt > 9.5: pt -= .5
    L.boite(12, 181, W, 60, paras, r=4, pt=pt, interl=1.18, marge=(4, 1)); L.image(om(p['ti']), 158, 190, 38, 40, s['t'])
    L.exo(243, 4, 'Note ta lecture.', 'p-chrono')
    for j, (t, w) in enumerate([('Jour', 26), ('Je lis en… minutes', 50), ('Mots à relire', 64), ('Signature d\'un parent', 46)]):
        x = 12 + sum([26, 50, 64, 46][:j]); L.forme('rect', x, 253, w, 6, G3, NOIR, t, 10, True, al='c', marge=(1, 0), nom='Titre')
        for i in range(3): L.forme('rect', x, 259 + i * 6, w, 6, BL, NOIR, f'{i + 1}' if j == 0 else '', 10, True, al='c', marge=(0, 0), nom='Case')
    L.pied_(s['code'] + ' · fiche 1')
def f2a(L, s, c):
    n = s['n']; L.page(); L.entete(s['code'], '2A', 'Je comprends, avec aide', 'p-main', '13 min', '9 min avec l\'enseignant, puis 4 min pour écrire'); msg(L, 'lila', 'Je relis la phrase entière quand j\'ai écrit le mot. Le texte est sur la fiche 1.')
    L.exo(59, 1, 'Complète avec la boîte à mots.' if n != 16 else 'Complète avec la boîte. Un signe ou un mot.', 'p-stylo'); L.boite(14, 69, 184, 11, None, r=5, fill=G3, ep=1.25); ms = [s['trous'][i][1] for i in (2, 0, 3, 1)]
    for i, m in enumerate(ms): L.boite(18 + i * 45, 70.5, 41, 8, m, r=4, pt=tient(m, 38, 13, gras=True), gras=True, al='c', marge=(0, 0), nom='Mot de la boîte')
    for i, (a, m, b) in enumerate(s['trous']): phrase_trou(L, 81.5 + i * (9.2 if n in QUATRE else 10.5), a, m, b, c, i=i)
    y = 119 if n in QUATRE else 125
    if n in QUATRE:
        L.exo(y, 2, 'Réponds aux questions. Les aides sont écrites.', 'p-loupe'); y += 10
        for i, q in enumerate(s['questions']):
            question(L, y, q['q'], i); L.forme('rect', 24, y + 7.5, 172, 6, None, None, [[('Aide : ', {'gras': True}), (q['indice'], {})]], 10.5, marge=(0, 0), nom='Aide'); reglure(L, 14, y + 13.2, 184, 1, [q['r']], c); y += 23.2
        prod(L, y + 1, 3, s, c, 3, True)
    else:
        L.exo(y, 2, 'Vrai ou faux ? Coche la bonne case.', 'p-coche'); vf(L, y + 10, s, c); y += 46; q = s['questions'][0]
        L.exo(y, 3, q['q'], 'p-loupe'); L.boite(24, y + 9.5, 150, 7.5, [[('Aide : ', {'gras': True}), (q['indice'], {})]], r=3, pt=11, fill=G3, trait=None, marge=(3, 0), nom='Aide'); y = reglure(L, 14, y + 17, 184, 2, [q['r']], c)
        prod(L, y + 1, 4, s, c, 5, True)
    L.pied_(s['code'] + ' · fiche 2A')
def f2b(L, s, c):
    n = s['n']; L.page(); L.entete(s['code'], '2B', 'Je comprends', 'p-livre', '13 min', '9 min seul, puis 4 min pour écrire'); msg(L, 'amine', 'Je cherche la réponse dans le texte de la fiche 1.')
    L.exo(59, 1, 'Complète. La première lettre du mot est donnée.' if n != 16 else 'Complète avec . ou ? ou ! et trouve le mot.', 'p-stylo')
    for i, (a, m, b) in enumerate(s['trous']): phrase_trou(L, 69 + i * 10.5, a, m, b, c, True, i)
    Q = s['questions'][:4 if n in QUATRE else 3]; L.exo(112, 2, 'Réponds aux questions.', 'p-loupe'); y = 122
    for i, q in enumerate(Q): question(L, y, q['q'], i); y = reglure(L, 14, y + 8, 184, 2, [q['r']], c) + .6
    prod(L, y + 1, 3, s, c, 7); L.pied_(s['code'] + ' · fiche 2B')
def desordre(s):
    P_ = [s['dphrase'], *[re.sub(r'\s*/\s*', ' ', x) for x in s['phrases']]] if s['n'] == 16 else [re.sub(r'\s*/\s*', ' ', x) for x in s['phrases']]; out = []
    P_ = [x for x in dict.fromkeys(P_) if 4 <= len(x.split(' ')) <= (13 if s['n'] == 16 else 10) and not (s['n'] == 16 and 'ouvert' in x)]
    for x in sorted(P_, key=lambda t: abs(len(t.split(' ')) - 6))[:2]:
        m = re.sub(r' ([?!:;])', '\u00a0\\1', x).split(' '); k = len(m); o = sorted(range(k), key=lambda i: (i * 7 + 3) % (k + (k % 7 == 0)) * 10 + i); 
        if o == list(range(k)) or o[0] == 0: o = o[1:] + o[:1]
        out.append(([m[i] for i in o], x))
    return out
def f2c(L, s, c):
    n = s['n']; L.page(); L.entete(s['code'], '2C', 'Je comprends, défi', 'p-etoile', '13 min', '9 min seul, puis 4 min pour écrire'); msg(L, 'salma', 'Je prouve ma réponse avec le texte de la fiche 1. Je compte les phrases du texte.')
    L.exo(59, 1, 'Remets les mots en ordre et écris la phrase.', 'p-ciseaux'); y = 69
    for m, r in desordre(s):
        pt = 13
        while sum(larg(q, pt, True) + 8 for q in m) > 186: pt -= .5
        x = 14
        for q in m: w = larg(q, pt, True) + 5.5; L.boite(x, y, w, 8.5, q, r=2.5, pt=pt, gras=True, al='c', marge=(0, 0), tirets=True, nom='Étiquette'); x += w + 2.5
        y = reglure(L, 14, y + 8.5, 184, 1 if n in QUATRE else 2, [r], c) + 2
    nb = 4 if n in QUATRE else 3; Q = list(enumerate(s['questions']))[-nb:]; L.exo(y, 2, 'Réponds, puis écris le numéro de la phrase qui le prouve.', 'p-loupe'); y += 10
    for j, (i, q) in enumerate(Q):
        k = s['p']['qp'][i]; question(L, y, q['q'], j, 44); L.boite(152, y + .5, 46, 7.5, [[('Preuve : phrase ', {}), (', '.join(str(a + 1) for a in k) if c else '……', {'gras': c, 'ital': c})]], r=3, pt=10.5 if not c or len(k) < 3 else 9, fill=G3, trait=None, marge=(2, 0), nom='Preuve'); y = reglure(L, 14, y + 7.5, 184, 2, [q['r']], c) + 1
    prod(L, y + 1, 3, s, c, 7); L.pied_(s['code'] + ' · fiche 2C')
def f3(L, s, c):
    n = s['n']; k = 'c' if c else 'v'; MM = modele(n, s); L.page(); L.entete(s['code'], 3, 'J\'écris', 'p-stylo', '3 + 9 min', 'Exercice 1 : ensemble. Exercice 2 : la dictée.')
    for i, (im, t) in enumerate([('bureau', 'Pieds au sol'), ('dos', 'Dos droit'), ('feuille', 'Feuille penchée'), ('main', 'Trois doigts')]): x = 12 + i * 47; L.boite(x, 37, 45, 20, r=3); L.image(im, x + 2, 38.5, 17, 17, t); L.forme('rect', x + 20, 38, 24, 18, None, None, t, 10.5, True, marge=(0, 0), nom=t)
    u = 48; maxi = 186 - 26 - 8; r = 6
    while True:
        t1 = ' '.join(l for l in s['le'] for _ in range(r))
        if large(t1, u) / 12 < maxi or r == 1: break
        r -= 1
    t2 = MM
    while large(t2 + ' ' + MM, u) / 12 < maxi: t2 += ' ' + MM
    L.exo(59, 1, f'Pars du point blanc, repasse, puis écris « {MM} » seul.', 'p-main'); f, w, h = bande(f'f3a{n}{k}', 186, 3, [(0, 4, t1, 'point'), (1, 4, t2, 'point')] + ([(2, 4, t2, 'eleve')] if c else []), haut=14, bas=8, e=2); L.image(f, 12, 69, w=w, alt=f'Lignes du cahier, lettres {", ".join(s["le"])} et « {MM} » à repasser'); y = 69 + h + 2
    ph = couper_main(s['dphrase'], 152); L.exo(y, 2, 'Dictée : j\'écris les trois mots, puis la phrase.', 'p-cerveau'); f, w, h = bande(f'f3b{n}{k}', 186, 10, [(i * 2, 4, m, 'eleve') for i, m in enumerate(s['ml'])] + [(6 + 2 * i, 4, l, 'eleve') for i, l in enumerate(ph)] if c else [], haut=6, bas=3); L.image(f, 12, y + 10, w=w, alt='Lignes du cahier vides'); y += 10 + h + 2
    L.boite(12, y, 186, 9, [[('Je vérifie en vert :  ', {'gras': True}), ('☐ mes lettres touchent la ligne    ☐ les accents    ☐ un espace entre les mots', {})]], r=4, pt=10.5, fill=G3); y += 11
    C = [x for x in dict.fromkeys([re.sub(r'\s*/\s*', ' ', z) for z in s['phrases']] + [s['dphrase']]) if ecrivable(x)] or [s['dphrase']]; x = min(C, key=lambda t: abs(len(t) - 30)); l = couper_main(x, 152); nl = (3 if len(l) == 1 else 4) if y < 238 else 3
    L.exo(y, 3, 'Tu as fini ? Copie la phrase.', 'p-etoile'); ms = [(i + 0, 4, z, 'plein') for i, z in enumerate(l)]; f, w, h = bande(f'f3c{n}{k}', 186, nl, ms + ([(len(l) + i, 4, z, 'eleve') for i, z in enumerate(l) if len(l) + i < nl] if c else []), haut=5, bas=3); L.image(f, 12, y + 9.5, w=w, alt='Phrase modèle et lignes')
    if y + 9.5 + h > 277.5: L.alertes.append(f'fiche 3 trop basse {y + 9.5 + h:.0f}')
    L.pied_(s['code'] + ' · fiche 3')
def f4(L, s, c):
    q, r, rl, _ = s['p']['b2']; L.page()
    for k in (0, 1):
        o = k * 141; L.boite(12, 9 + o, 186, 15, r=5, ep=1.5); L.forme('ellipse', 15, 10.5 + o, 12, 12, NOIR, None, '4', 16, True, BL, 'c', marge=(0, 0), nom='Numéro'); L.forme('rect', 31, 9.5 + o, 104, 14, None, None, 'Mon billet de sortie', 17, True, marge=(0, 0), nom='Titre'); L.image('p-porte', 138, 11 + o, 11, 11, 'Porte'); L.boite(153, 11 + o, 42, 11, [[(s['code'], {'gras': True}), (' · 6 min', {})]], fill=G3, trait=None, al='c', r=5)
        L.forme('rect', 12, 25 + o, 186, 8, None, None, 'Prénom et nom : ………………………………………………………………      Date : …… / …… / …………', 11, marge=(1, 0), nom='Nom et date')
        L.exo(35 + o, 1, 'Écris les trois mots que tu entends.', 'p-oreille'); f, w, h = bande(f'f4{s["n"]}{"c" if c else "v"}', 128, 6, [(i * 2, 2, m, 'eleve') for i, m in enumerate(s['ml'])] if c else [], marge=14, haut=8, bas=4); L.image(f, 14, 45 + o, w=w, alt='Lignes du cahier'); L.image(['samir', 'lila', 'amine', 'salma'][s['n'] % 4], 152, 50 + o, 40, 42, 'Personnage')
        y = 45 + h + 2 + o; l = len(couper(q, 158, 12.5)); L.exo(y, 2, q, 'p-loupe', h=9 if l < 2 else 11); reglure(L, 14, y + (10 if l < 2 else 11), 184, 2, [rl], c)
        y += 29; L.forme('rect', 12, y, 186, 8, None, None, 'Je colorie :', 11, marge=(1, 0), nom='Autoévaluation')
        for i, (t, v) in enumerate([('J\'ai réussi', 4653), ('J\'ai presque réussi', 0), ('J\'ai besoin d\'aide', -4653)]): L.forme('smileyFace', 38 + i * 54, y, 8, 8, BL, NOIR, adj={'adj': v}, nom='Visage'); L.forme('rect', 48 + i * 54, y, 42, 8, None, None, t, 11, marge=(0, 0), nom=t)
        if k == 0: L.trait(8, 145, 198, 145, .75, True, G1); L.image('p-ciseaux', 10, 141.5, 7, 7, 'Ciseaux')
def f5(L, s, c):
    n = s['n']; k = 'c' if c else 'v'; L.page(); L.entete(s['code'], 5, 'Je reprends pas à pas', 'p-duo', '10 min', 'Au rituel de la séance suivante, avec l\'enseignant'); msg(L, 'samir', 'Je lis chaque mot trois fois. Je colorie un rond à chaque lecture.')
    L.exo(59, 1, 'Lis et colorie.', 'p-oeil')
    for i, m in enumerate(s['mots'][:6]):
        x, y = 12 + (i % 2) * 94, 69 + (i // 2) * 14; L.boite(x, y, 92, 12, None, r=4); L.forme('rect', x + 4, y, 53, 12, None, None, m, tient(m, 52, 16, gras=True), True, marge=(0, 0), nom='Mot'); [L.forme('ellipse', x + 58 + z * 11, y + 2, 8, 8, BL, NOIR, nom='Rond') for z in range(3)]
    MM = modele(n, s); r = 4
    while large(' '.join(l for l in s['le'] for _ in range(r)), 48) / 12 > 150 and r > 1: r -= 1
    t2 = MM
    while large(t2 + ' ' + MM, 48) / 12 < 150: t2 += ' ' + MM
    L.exo(112, 2, 'Trace avec le doigt, puis avec le crayon.', 'p-main'); f, w, h = bande(f'f5a{n}', 186, 2, [(0, 4, ' '.join(l for l in s['le'] for _ in range(r)), 'point'), (1, 4, t2, 'point')], haut=14, bas=8, e=2); L.image(f, 12, 122, w=w, alt='Lettres à repasser')
    y = 122 + h + 2; L.exo(y, 3, 'Lis la phrase, groupe par groupe.', 'p-bulle'); G = min((g for i, g in enumerate(s['groupes']) if i not in s['titres'] and len(g) > 1), key=lambda g: abs(len(' '.join(g)) - 34)); pt = 16
    while sum(larg(g, pt, True) + 11 for g in G) > 188: pt -= .5
    x = 13
    for g in G: w = larg(g, pt, True) + 8; L.boite(x, y + 10, w, 12, g, r=5, pt=pt, gras=True, al='c', marge=(0, 0), nom='Groupe'); x += w + 3
    y += 24; L.exo(y, 4, 'Relie chaque mot à son image.', 'p-loupe'); I_ = [(m, i) for m, i in zip(s['mots'], s['p']['im']) if i][:3]; IM = [I_[2], I_[0], I_[1]]
    for i in range(3):
        yy = y + 10 + i * 13.5; L.boite(18, yy, 52, 11, I_[i][0], r=4, pt=tient(I_[i][0], 48, 15, gras=True), gras=True, al='c', marge=(0, 0)); L.forme('ellipse', 74, yy + 4, 3, 3, NOIR, NOIR, nom='Point'); L.forme('ellipse', 132, yy + 4, 3, 3, NOIR, NOIR, nom='Point'); L.boite(139, yy - .5, 30, 12.5, r=3); L.image(om(IM[i][1]), 141, yy + .3, 26, 10.8, 'Image à relier')
    if c: a = y + 15.5; L.fleche(77, a, 132, a + 13.5); L.fleche(77, a + 13.5, 132, a + 27); L.fleche(77, a + 27, 132, a)
    y += 51; m = s['ml'][0]; L.exo(y, 5, f'Regarde, cache, écris : « {m} ».', 'p-cerveau'); f, w, h = bande(f'f5b{n}{k}', 186, 2, [(1, 4, m, 'eleve')] if c else [], haut=4, bas=3); L.image(f, 12, y + 9.5, w=w, alt='Lignes du cahier')
    if y + 9.5 + h > 277.5: L.alertes.append(f'fiche 5 trop basse {y + 9.5 + h:.0f}')
    L.pied_(s['code'] + ' · fiche 5')
def f6(L, s):
    L.page(); L.entete(s['code'], 6, 'Étiquettes à découper', 'p-ciseaux', '1 pour 2', 'Avec le groupe 2A, ou au rituel de la séance suivante'); L.forme('rect', 12, 37, 186, 8, None, None, 'Découpe sur les pointillés. Mélange les étiquettes. Remets chaque phrase en ordre avec ton voisin.', 11, marge=(1, 0), nom='Consigne'); y = 48
    for i, m in enumerate(s['mots']): L.forme('rect', 12 + (i % 4) * 46.5, y + (i // 4) * 24, 46.5, 24, BL, G1, m, tient(m, 44, 20, gras=True), True, al='c', tirets=True, nom='Étiquette mot', marge=(0, 0))
    y = 104
    for i, p in enumerate(s['phrases']):
        L.pastille(12, y + 6, i + 1, 8); m = [z for z in re.sub(r' ([?!:;])', '\u00a0\\1', p).split(' ') if z != '/']; pt = 18
        while sum(larg(q, pt, True) + 7 for q in m) > 174: pt -= .5
        ws = [larg(q, pt, True) + 7 for q in m]; k = min(174 / sum(ws), 1.35); x = 24
        for q, w in zip(m, ws): L.forme('rect', x, y, w * k, 20, BL, G1, q, pt, True, al='c', tirets=True, nom='Étiquette', marge=(0, 0)); x += w * k
        y += 27
    L.boite(12, 216, 186, 26, [[('Pour l\'enseignant. ', {'gras': True}), ('Les phrases sont données dans l\'ordre : les découper et les mélanger avant la séance. Ranger chaque série dans une enveloppe pour la réutiliser au rituel. Correction : les quatre phrases ci-dessus.', {})]], r=4, pt=11, fill=G3, interl=1.15)
def f7(L, s, g, noms):
    L.page(); L.entete(s['code'], 7, f'Grille d\'observation, groupe {g}', 'p-loupe', '16 élèves', 'Pour l\'enseignant, pendant la séance', eleve=False); L.forme('rect', 12, 37, 186, 9, None, None, [[('Je note :  ', {'gras': True}), ('+  réussi seul       ±  réussi avec aide       −  non réussi', {})]], 11, marge=(1, 0), nom='Codes')
    C = [('N°', 9), ('Élève', 57), ('Lettres ' + ', '.join(s['le']), 24), ('Dictée sur 4', 24), ('Dialogue, jeu', 24), (s['colonne'], 24), ('Billet sur 2', 24)]; x = 12
    for j, (t, w) in enumerate(C):
        L.forme('rect', x, 48, w, 10, G3, NOIR, t, tient(t, w - 1.5, 9.5, 7, True), True, al='c', marge=(0, 0), nom=t)
        for i in range(16): L.forme('rect', x, 58 + i * 9.5, w, 9.5, BL, NOIR, str(i + 1) if j == 0 else noms[i] if j == 1 and noms else '', 10.5, j == 0, al='c' if j == 0 else 'g', marge=(1.5, 0), ep=.75, nom='Case')
        x += w
    L.boite(12, 213, 186, 24, [[('L\'objectif de la séance. ', {'gras': True}), (s['obj'], {})], s['mesure']], r=4, pt=10, an='m', marge=(4, 1), interl=1.1, fill=G3, nom='Objectif')
    L.boite(12, 240, 186, 45, [[('Décisions pour la séance suivante', {'gras': True, 'pt': 11.5})], '0 sur 2 : fiche 5 avec l\'enseignant.   1 sur 2 : fiche 5 en autonomie.   2 sur 2 : fiche 2C.', ' ', 'Élèves à revoir : ………………………………………………………………………………………', ' ', '………………………………………………………………………………………………………………'], r=4, pt=11, an='h', marge=(4, 2), interl=1.1)
if __name__ == '__main__':
    n, out = int(sys.argv[1]), sys.argv[2]; noms = json.load(open(sys.argv[3])) if len(sys.argv) > 3 else {}; s = seance(n); C = s['code']
    L = Livret(f'{C} - Fiches de l\'élève', C); [f(L, s, False) for f in (f1, f2a, f2b, f2c, f3, f4, f5)]; f6(L, s); [f7(L, s, g, noms.get(str(g))) for g in (1, 2)]; L.sauver(f'{out}/{C} - Fiches de l\'élève.docx')
    L = Livret(f'{C} - Corrigé', C); [f(L, s, True) for f in (f2a, f2b, f2c, f3, f4, f5)]; L.sauver(f'{out}/{C} - Corrigé.docx')
