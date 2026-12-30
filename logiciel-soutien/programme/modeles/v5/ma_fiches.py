"""Fiches élève, corrigé et grilles des séances de mathématiques. Usage : python3 ma_fiches.py numéro dossier [noms.json]"""
import sys, json
from seance_ma import *; from feuille import *; from feuille import typo as _t; from ma_plus import appui, JOURS, PBX
import moteur; feuille_typo = moteur.typo; import feuille; feuille.typo = feuille_typo
import PIL.Image as PI, PIL.ImageDraw as PD
def carreaux(L, x, y, w, h, pas=5):
    n, m = max(1, int(w // pas)), max(1, int(h // pas)); f = f'{TMP}/car{n}x{m}.png'; K = 40
    if not os.path.exists(f):
        im = PI.new('L', (n * K + 2, m * K + 2), 255); d = PD.Draw(im); [d.line([(i * K, 0), (i * K, m * K)], 205, 2) for i in range(n + 1)]; [d.line([(0, j * K), (n * K, j * K)], 205, 2) for j in range(m + 1)]; im.save(f, dpi=(200, 200))
    L.image(f, x + (w - n * pas) / 2, y, w=n * pas, alt='Quadrillage')
def dess(L, spec, x, y, w, h):
    if not spec: return
    W, H, _ = dessin(Muette(), *spec); k = min(w / W, h / H, .17); dessin(ToileWord(L, x + (w - W * k) / 2, y + (h - H * k) / 2, k), *spec)
def ligne(L, x, y, w): L.trait(x, y, x + w, y, .75, 1, G1)
def rempl(L, x, y, w, t, c, pt=12):
    """Ligne de réponse : pointillés pour l'élève, réponse en italique gras dans le corrigé."""
    ligne(L, x, y + 7.2, w)
    if c and t: L.forme('rect', x, y, w, 7.4, None, None, [[(t, {'ital': True, 'gras': True})]], min(pt, next((p / 2 for p in range(24, 13, -1) if larg(t, p / 2, True) < w - 3), 7)), marge=(1, 0), nom='Réponse')
def msg(L, qui, t, y=37, h=17): L.image(qui, 12, y, 21, h + 3, 'Personnage'); L.bulle(38, y + 1, 160, h - 1, t, (33.5, y + 10), pt=12)
def aide1(O):
    a = O.pas[0][0]; return a.split('?')[0] + '?' if '?' in a else re.sub(r'= [\d\u00a0 ,]+$', '= …', a.split(' ; ')[0])
def case(L, n, k, i, q, r, x, y, w, h, c, num=None):
    """Un exercice dans son cadre : opération posée, dessin d'appui ou lignes de réponse."""
    O = poser_op(q); L.boite(x, y, w, h, r=3); L.pastille(x + 2, y + 2, num or 'abcd'[i], 7, False); ex = explic(n, k, i) if k in 'ABC' or k == 'billet' else None
    if O:
        L.forme('rect', x + 11, y + 1.5, w - 13, 8, None, None, q, 13.5, True, marge=(0, 0), nom='Calcul'); W, H = taille(O); ha = h - 12; lib = k in ('A', 'R')
        if c:
            kk = min((w * .5) / W, (ha - 1) / H, .15); dessiner(ToileWord(L, x + 4, y + 11, kk), O); tx = [p[0] for p in O.pas]; xx = x + 6 + W * kk; ww = x + w - xx - 1.5; pt = 9
            while pt > 6.5 and sum(math.ceil(larg(t, pt) / (ww - 1) * 1.05) for t in tx) * pt * .42 > ha - 12: pt -= .5
            L.forme('rect', xx, y + 11, ww, ha - 11, None, None, tx, pt, marge=(.5, 0), an='h', nom='Étapes'); L.forme('rect', xx, y + h - 10, ww, 8, None, None, '= ' + rep(r).replace('quotient ', '').replace(', reste', ' reste'), 13 if len(rep(r)) < 9 else 10.5, True, al='c', marge=(0, 0), nom='Résultat')
        elif lib:
            kk = min((w - 34) / W, (ha - 1) / H, .15); dessiner(ToileWord(L, x + 5, y + 11, kk), O, cadre=True, vide=True); xx = x + 7 + W * kk; ww = x + w - xx - 2; L.boite(xx, y + 13, ww, min(24, ha - 6), [[('Je commence', {'gras': True})], aide1(O)], r=3, pt=9.5 if ww < 36 else 10.5, fill=G3, trait=None, marge=(1.5, 1), interl=1.1, nom='Aide')
        else: carreaux(L, x + 3, y + 10.5, w - 6, ha - .5)
        return
    s_ = signe(q); pt = 13 if larg(s_, 13, True) < (w - 14) * 1.9 else 11.5; hq = 7 if larg(s_, pt, True) < w - 15 else 12; L.forme('rect', x + 11, y + 1.5, w - 12, hq + 1, None, None, s_, pt, True, marge=(0, 0), nom='Question'); sp = appui(n, k, i, c); bas = y + h - 10; haut = y + hq + 3.5
    if sp: dess(L, sp, x + 3, haut, w - 6, bas - haut - (6 if c and ex else 1))
    elif re.search('^Trace', q) and not c: pass
    elif not c and bas - haut > 14: carreaux(L, x + 3, haut + .5, w - 6, bas - haut - 1)
    if c and ex:
        hh = 5.5 if sp else min(18, bas - haut - 1); L.forme('rect', x + 3, bas - hh - .3 if sp else haut + 2, w - 6, hh, None, None, ex, next((p / 2 for p in range(20, 13, -1) if larg(ex, p / 2) < (w - 8) * (1 if sp else 2)), 7), marge=(.5, 0), al='c', nom='Explication')
    rempl(L, x + 5, y + h - 9, w - 10, rep(r), c)
def trou(t): return re.sub(r'(\d[\d\u00a0 ,/]*\d|\d)', '……', t)
def probleme(L, n, k, y, h, c):
    q, r = Z[n]['pb'][k]; ph = [p.strip() for p in phrases(r)]; cal, ans = (' '.join(ph[:-1]), ph[-1]) if len(ph) > 1 else ('', r)
    cal, ans, tr = PBX.get((n, k), (cal, ans, None)); tr = tr or trou(ans)
    L.exo(y, 2, 'Résous le problème.', 'p-ampoule'); hq = 9 if larg(q, 12.5) < 168 else 14.5 if larg(q, 12.5) < 336 else 20; L.boite(12, y + 10, 186, hq, q, r=4, pt=12.5, fill=G3, trait=None, marge=(4, 1)); yy = y + 12 + hq; reste = y + h - yy
    lab = lambda t, yv: L.forme('roundRect', 12, yv, 27, 7.5, NOIR, None, t, 10.5, True, BL, 'c', marge=(0, 0), nom=t)
    ch = ' '.join(x.strip() for x in phrases(q) if '?' in x) or phrases(q)[-1].strip(); lab('Je cherche', yy); rempl(L, 42, yy - .5, 156, ch, c, 11); hc = reste - 21; t2 = 'Je dessine' if n in (8, 15, 16) else 'Je calcule'; lab(t2, yy + 10)
    if c: L.boite(42, yy + 10, 156, hc - 2, cal, r=3, pt=12.5, gras=True, marge=(4, 1))
    else: carreaux(L, 42, yy + 10, 156, hc)
    if k == 'A' and not c: rempl(L, 42, yy + 10 + hc, 156, None, c); L.forme('rect', 42, yy + 9.4 + hc, 156, 7.4, None, None, tr, 12, marge=(1, 0), nom='Phrase à compléter')
    else: rempl(L, 42, yy + 10 + hc, 156, ans, c, 11.5)
    lab('Je réponds', yy + 10 + hc)

def f1(L, n, c):
    z = Z[n]; code = code_(n); L.page(); L.entete(code, 1, 'Ma leçon', 'p-livre', '10 min', 'À garder dans le cahier, à relire à la maison'); msg(L, 'maitre_parle', f'Je sais {z["obj"]}.'); L.exo(59, 1, 'Je retiens.', 'p-etoile'); y = 69; t = [f'{i + 1}. {r}' for i, r in enumerate(z['retenir'])] + ([' '.join(q for q, _ in REGLES[n]['formule'])] if n in REGLES else []); hh = sum(math.ceil(larg(q, 13) * 1.05 / 174) for q in t) * 6.6 + 5; L.boite(12, y, 186, hh, t, r=4, pt=13, ep=1.75, interl=1.2, marge=(5, 1)); y += hh + 4
    L.exo(y, 2, 'Je regarde l\'exemple' + (' : ' + z['modele']['q'] if larg(z['modele']['q'], 12.5, True) < 100 else '.'), 'p-oeil'); y += 10; O = poser_op(z['modele']['q']); w, h = dims(z); tit = O and O.signe != '÷'; H = 78 if n in (8, 9, 14, 15, 16, 18) else 70; k = min(88 / w, (H - 6 - (5 if tit else 0)) / h, .165); L.boite(12, y, 96, H, r=3); visuel(ToileWord(L, 12 + (96 - w * k) / 2, y + 3 + (5 if tit else 0) + (H - 6 - (5 if tit else 0) - h * k) / 2, k), z)
    pp = z['modele'].get('pas') if z['modele']['vis']['type'] == 'partage' or not O else O.pas; hp = min(20, (H - 2 * (len(pp) - 1)) / len(pp))
    for i, (a, b) in enumerate(pp): yy = y + i * (hp + 2); L.boite(112, yy, 86, hp, None, r=3); L.pastille(114, yy + hp / 2 - 3.5, i + 1); p2 = 10.5 if larg(b, 10.5) < (148 if hp > 17 else 73) and larg(a, 10.5, True) < 74 else 9; L.forme('rect', 123, yy + .5, 74, hp - 1, None, None, [[(a, {'gras': True})], b], p2, marge=(0, 0), nom=f'Étape {i + 1}')
    y += H + 4; C = z['cm']; L.exo(y, 3, 'L\'astuce de calcul', 'p-ampoule'); L.boite(12, y + 10, 186, 17, [[(C['regle'], {'gras': True})], 'Exemple : ' + C['ex'][0].replace(' + … = 1', ' + … = 1') + '. ' + '. '.join(C['ex'][1:]) + '.'], r=4, pt=12, fill=G3, trait=None, marge=(4, 1), interl=1.1); y += 31
    L.exo(y, 4, 'À la maison : je calcule, puis je fais signer ma fiche.', 'p-stylo'); lh = min(11, (270 - y - 10) / 3)
    for i, (q, r) in enumerate(C['items']): x = 12 + (i % 3) * 62.5; yy = y + 10 + (i // 3) * (lh + 1); sg = signe(q) if '…' in signe(q) else q + ' = …'; L.boite(x, yy, 61, lh, sg.replace('…', rep(r)) if c else sg.replace('…', '……'), r=3, pt=12 if larg(sg, 12, c) < 50 else 10, gras=c, marge=(3, 0))
    yy = y + 11 + 2 * (lh + 1); L.forme('rect', 12, yy, 186, 8, None, None, 'Signature d\'un parent : ……………………………………………', 11, marge=(1, 0), nom='Signature'); L.pied_(f'{code} · fiche 1')
NIV = dict(A=('Je m\'entraîne, avec aide', 'p-main', 'lila', 'Je regarde l\'aide, puis je continue seul.', 'Pendant le travail seul, avec l\'enseignant'), B=('Je m\'entraîne', 'p-stylo', 'amine', 'Je travaille seul. Je vérifie chaque réponse avant de continuer.', 'Pendant le travail seul'), C=('Je m\'entraîne, défi', 'p-etoile', 'salma', 'Je cherche, j\'essaie, je recommence. J\'explique ma méthode.', 'Pendant le travail seul'))
def f2(L, n, k, c):
    z = Z[n]; code = code_(n); t, p, qui, m, quand = NIV[k]; L.page(); L.entete(code, '2' + k, t, p, '10 min', quand); y = 37
    if n == 18:
        L.image(qui, 12, 37, 20, 22, 'Personnage'); L.boite(38, 37, 160, 40, r=3); dess(L, ('barres', JOURS, Z[18]['modele']['vis']['v']), 40, 42, 90, 34); L.forme('rect', 132, 40, 64, 34, None, None, [[('Livres prêtés par la bibliothèque', {'gras': True})], 'J\'utilise ce graphique quand la question parle de livres ou de jours.'], 11, marge=(1, 1), interl=1.15, nom='Légende'); y0 = 79
    else: msg(L, qui, m, h=15); y0 = 56
    ops = sum(1 for q, _ in z[k] if poser_op(q)); L.exo(y0, 1, ('Calcule.' if k == 'A' else 'Pose et calcule.') if ops >= 3 and n != 6 else 'Trouve le quotient et le reste.' if n == 6 else 'Réponds. Utilise le dessin quand il y en a un.' if n in (8, 9, 13, 14, 15, 16, 17) else 'Réponds.', 'p-stylo'); y0 += 10
    H = 58 if ops >= 3 and n not in (6,) else 50 if n not in (18,) else 40
    if n in (5, 7) : H = 62
    if n == 7 and k == 'C': H = 66
    for i, (q, r) in enumerate(z[k]): case(L, n, k, i, q, r, 12 + (i % 2) * 94, y0 + (i // 2) * (H + 2), 92, H, c)
    if len(z[k]) == 3:
        x, yy = 106, y0 + H + 2; L.boite(x, yy, 92, H, r=3, tirets=True); L.image('p-etoile', x + 3, yy + 2, 7, 7, 'Étoile'); L.forme('rect', x + 12, yy + 1.5, 78, 8, None, None, 'J\'invente un exercice', 12.5, True, marge=(0, 0), nom='Titre'); L.forme('rect', x + 3, yy + 9.5, 86, 7, None, None, 'Mon voisin le résout. Je vérifie sa réponse.' if not c else 'Réponse libre. Le voisin vérifie le calcul.', 10.5, marge=(0, 0), nom='Consigne'); carreaux(L, x + 3, yy + 17, 86, H - 19)
    yp = y0 + 2 * H + 6; probleme(L, n, k, yp, 276 - yp, c); L.pied_(f'{code} · fiche 2{k}')
def f3(L, n, c):
    z = Z[n]; code = code_(n); q, r, ind = z['reinv']; L.page(); L.entete(code, 3, 'Dans la vie', 'p-duo', '6 min', 'Exercice 1 : à deux. Exercice 2 : si tu as fini.'); im = P[n]['vie'][:2]; L.boite(12, 37, 134, 34, q, r=5, pt=13.5, interl=1.2, marge=(5, 2)); [L.image(om(j), 150 + i * 24, 40, 22, 28, 'Illustration') for i, j in enumerate(im)]
    L.boite(12, 74, 186, 11, [[('Indice : ', {'gras': True}), (ind, {})]], r=4, pt=12, fill=G3, trait=None, marge=(4, 0)); L.exo(88, 1, 'Cherche avec ton voisin.', 'p-duo')
    ph = [p.strip() for p in phrases(r)]; W = [('Je dessine le problème', 'Dessin libre : il montre les données et la question.'), ('Je calcule', ' '.join(p for p in ph if re.search(r'\d.*[=<>÷×]', p)) or r)]
    for i, (t, v) in enumerate(W):
        x = 12 + i * 94; L.boite(x, 98, 92, 72, r=3); L.forme('roundRect', x + 3, 100, 60, 7.5, NOIR, None, t, 11, True, BL, 'c', marge=(0, 0), nom=t)
        if c: L.forme('rect', x + 3, 110, 86, 40, None, None, v, 13, True, marge=(1, 1), an='h', interl=1.2, nom='Réponse')
        elif i: carreaux(L, x + 3, 110, 86, 58)
    L.forme('roundRect', 12, 174, 27, 7.5, NOIR, None, 'Je réponds', 10.5, True, BL, 'c', marge=(0, 0), nom='Je réponds'); rempl(L, 42, 173.5, 156, ph[-1], c); ligne(L, 42, 190, 156)
    E = z['err']; L.exo(196, 2, 'Où est l\'erreur ? Corrige-la.', 'p-loupe'); L.image('samir', 13, 208, 24, 28, 'Samir'); L.bulle(42, 207, 74, 28, [E['q'], [('Réponse : ' + E['faux'], {'gras': True})]], (36, 222), pt=12, al='c'); L.boite(120, 207, 78, 28, None, r=3); L.forme('rect', 122, 208, 74, 7, None, None, 'Ma correction', 11, True, marge=(1, 0), nom='Titre'); 
    if c: L.forme('rect', 122, 215, 74, 19, None, None, E['juste'], 13, True, al='c', marge=(1, 0), nom='Correction')
    else: ligne(L, 124, 223, 70); ligne(L, 124, 231, 70)
    L.forme('rect', 12, 239, 60, 8, None, None, 'J\'explique l\'erreur :', 12, True, marge=(1, 0), nom='Consigne')
    if c: L.forme('rect', 12, 247, 186, 16, None, None, [[(E['pourquoi'], {'ital': True, 'gras': True})]], 12, marge=(1, 0), an='h', nom='Explication')
    else: ligne(L, 12, 254, 186); ligne(L, 12, 263, 186)
    L.pied_(f'{code} · fiche 3')
def f4(L, n, c):
    z = Z[n]; code = code_(n); L.page()
    for h_ in (0, 1):
        o = h_ * 141; L.boite(12, 9 + o, 186, 15, r=5, ep=1.5); L.forme('ellipse', 15, 10.5 + o, 12, 12, NOIR, None, '4', 16, True, BL, 'c', marge=(0, 0), nom='Numéro'); L.forme('rect', 31, 9.5 + o, 104, 14, None, None, 'Mon billet de sortie', 17, True, marge=(0, 0), nom='Titre'); L.image('p-porte', 138, 11 + o, 11, 11, 'Porte'); L.boite(153, 11 + o, 42, 11, [[(code, {'gras': True}), (' · 4 min', {})]], fill=G3, trait=None, al='c', r=5)
        L.forme('rect', 12, 25 + o, 186, 8, None, None, 'Prénom et nom : ………………………………………………………………      Date : …… / …… / …………', 11, marge=(1, 0), nom='Nom et date'); L.exo(35 + o, 1, 'Réponds seul aux deux questions.', 'p-seul'); H = 72
        for i, (q, r) in enumerate(z['billet']):
            if n == 18 and i == 1: L.boite(106, 45 + o, 92, H, r=3); L.pastille(108, 47 + o, 'b', 7, False); L.forme('rect', 117, 46.5 + o, 78, 8, None, None, q, 13, True, marge=(0, 0), nom='Question'); dess(L, ('barres', JOURS, [12, 18, 9, 15]), 109, 57 + o, 86, 48); rempl(L, 111, 107 + o, 82, rep(r), c)
            else: case(L, n, 'billet', i, q, r, 12 + i * 94, 45 + o, 92, H, c)
        y = 120 + o; L.forme('rect', 12, y, 186, 8, None, None, 'Je colorie :', 11, marge=(1, 0), nom='Autoévaluation')
        for i, (t, v) in enumerate([('J\'ai réussi', 4653), ('J\'ai presque réussi', 0), ('J\'ai besoin d\'aide', -4653)]): L.forme('smileyFace', 38 + i * 54, y, 8, 8, BL, NOIR, adj={'adj': v}, nom='Visage'); L.forme('rect', 48 + i * 54, y, 42, 8, None, None, t, 11, marge=(0, 0), nom=t)
        L.forme('rect', 12, y + 9, 186, 8, None, None, 'Ce que je veux revoir : ………………………………………………………………………………………', 11, marge=(1, 0), nom='À revoir')
        if h_ == 0: L.trait(8, 145, 198, 145, .75, True, G1); L.image('p-ciseaux', 10, 141.5, 7, 7, 'Ciseaux')
def f5(L, n, c):
    z = Z[n]; code = code_(n); m, IT = z['remed']; L.page(); L.entete(code, 5, 'Je reprends pas à pas', 'p-duo', '10 min', 'Au rappel de la séance suivante, avec l\'enseignant'); msg(L, 'samir', m); L.exo(59, 1, 'Je complète la leçon.', 'p-livre'); y = 69
    for r, mo in zip(z['retenir'], P[n]['mots']):
        a, b = r.split(mo, 1); hh = 9 if larg(r.replace(mo, '……………………'), 13) < 165 else 15; L.boite(12, y, 186, hh, [[(a, {}), (mo if c else '……………………', {'gras': c, 'ital': c}), (b, {})]], r=4, pt=13, marge=(4, 0)); y += hh + 2
    L.exo(y + 2, 2, 'Je fais avec le matériel de la fiche 6, puis j\'écris.', 'p-main'); y += 12; H = min(64, (196 - y)) if False else 62
    for i, (q, r) in enumerate(IT):
        q2 = 'Compare : ' + q if n == 11 else 'Écris en chiffres : ' + q if n == 3 else q; case(L, n, 'R', i, q2, r, 12 + (i % 2) * 94, y + (i // 2) * (H + 2), 92, H, c)
    x, yy = 106, y + H + 2; L.boite(x, yy, 92, H, None, r=3, fill=G3, trait=None); L.forme('rect', x + 4, yy + 3, 84, 9, None, None, 'Je suis prêt si…', 13, True, marge=(0, 0), nom='Titre'); 
    for i, t in enumerate(['je sais redire la règle', 'j\'ai deux réponses justes', 'j\'explique à mon voisin']): L.forme('rect', x + 6, yy + 16 + i * 13, 6, 6, BL, NOIR, nom='Case'); L.forme('rect', x + 15, yy + 14 + i * 13, 74, 10, None, None, t, 12.5, marge=(0, 0), nom=t)
    L.pied_(f'{code} · fiche 5')
MAT6 = {'tiges': 'Bandes pour construire des triangles', 'rapporteur': 'Rapporteur et cartes angles', 'patron': 'Patrons du cube et du pavé', 'aires': 'Carré de 1 dm² et tableau des aires', 'monnaie': 'Billets et pièces à découper', 'etiquettes': 'Étiquettes à échanger', 'numeration': 'Tableau de numération et cartes chiffres', 'tables': 'Tables de multiplication', 'fractions': 'Bandes de fractions', 'decimaux': 'Tableau des décimaux et prix', 'conversion': 'Tableaux de conversion', 'horloge': 'Horloge à construire', 'quadrillage': 'Quadrillage et carreaux', 'figures': 'Figures planes à classer', 'prix': 'Étiquettes de prix et bandes de 10 %', 'resolution': 'Grille pour résoudre un problème'}
def f6(L, n):
    m = P[n]['mat']; code = code_(n); L.page(); L.entete(code, 6, MAT6[m].split(' et ')[0] if len(MAT6[m]) > 34 else MAT6[m], 'p-ciseaux', '1 pour 2', 'À découper ou à compléter, pour le groupe 2A et la reprise'); T = lambda t: L.forme('rect', 12, 37, 186, 8, None, None, t, 11, marge=(1, 0), nom='Consigne'); grille = lambda x, y, w, h, lig, pt=14, tete=True: [L.forme('rect', x + j * w / len(l), y + i * h, w / len(l), h, G3 if tete and i == 0 else BL, NOIR, str(v), pt if not (tete and i == 0) else min(pt, 12), True, al='c', marge=(.5, 0), nom='Case') for i, l in enumerate(lig) for j, v in enumerate(l)]
    if m == 'etiquettes':
        T('Découpe. 10 étiquettes d\'une sorte s\'échangent contre 1 étiquette de la sorte plus grande.')
        for (v, nb_, w, h, c_), y in zip([('100', 9, 20.6, 30, 9), ('10', 20, 18.6, 18, 10), ('1', 20, 18.6, 18, 10)], (48, 82, 122)): [L.forme('rect', 12 + (i % c_) * w, y + (i // c_) * h, w, h, BL, G1, v, 22 if v != '1' else 20, True, al='c', tirets=True, marge=(0, 0), nom=f'Étiquette {v}') for i in range(nb_)]
        L.exo(162, 1, 'Pose tes étiquettes dans le tableau.', 'p-main'); grille(12, 172, 186, 9, [['centaines', 'dizaines', 'unités']]); [L.forme('rect', 12 + j * 62, 181 + i * 30, 62, 30, BL, NOIR, nom='Case') for i in range(3) for j in range(3)]
    elif m in ('numeration', 'decimaux'):
        T('Écris au crayon et efface. Découpe les cartes et place-les dans le tableau.'); d = m == 'decimaux'; E1 = ['centaines', 'dizaines', 'unités', 'dixièmes', 'centièmes'] if d else ['c. de mille', 'd. de mille', 'mille', 'centaines', 'dizaines', 'unités']; grille(12, 48, 186, 13, [E1] + [[''] * len(E1)] * 5, 16)
        if d: L.trait(12 + 186 * 3 / 5, 48, 12 + 186 * 3 / 5, 126, 3); L.forme('rect', 12, 128, 186, 7, None, None, 'Le trait épais est la virgule. Elle se place juste après les unités.', 11, marge=(1, 0), nom='Aide')
        y = 140; [L.forme('rect', 12 + (i % 10) * 18.6, y + (i // 10) * 24, 18.6, 24, BL, G1, str(i % 10), 24, True, al='c', tirets=True, marge=(0, 0), nom='Carte chiffre') for i in range(30)]
        if d:
            for i, (im, t) in enumerate([('tomato', '6,50 DH'), ('bread', '1,20 DH'), ('glass of milk', '7,50 DH'), ('notebook', '12,50 DH'), ('pencil', '2,75 DH')]): x = 12 + i * 37.4; L.forme('rect', x, 218, 36.4, 46, BL, G1, tirets=True, nom='Étiquette de prix'); L.image(om(im), x + 6, 221, 24, 26, t); L.forme('rect', x, 249, 36.4, 11, None, None, t, 15, True, al='c', marge=(0, 0), nom='Prix')
        else: L.exo(218, 1, 'Lis ces nombres à ton voisin.', 'p-bulle'); [L.boite(12 + (i % 3) * 62.5, 228 + (i // 3) * 15, 61, 13, t, r=4, pt=15, gras=True, al='c') for i, t in enumerate(['7 040', '18 006', '40 720', '60 100', '105 030', '305 000'])]
    elif m == 'tables':
        T('Je plie la feuille pour cacher les résultats. Je récite, puis je vérifie.')
        for t in range(2, 10): x, y = 12 + ((t - 2) % 4) * 47, 48 + ((t - 2) // 4) * 84; L.boite(x, y, 45, 81, [[(f'Table de {t}', {'gras': True, 'pt': 13})], *[f'{t} × {i} = {t * i}' for i in range(1, 11)]], r=3, pt=13, al='c', interl=1.2, marge=(1, 1))
        L.exo(219, 1, 'Range 24 jetons en groupes égaux. Écris l\'égalité.', 'p-main'); [L.forme('ellipse', 14 + (i % 12) * 15.3, 230 + (i // 12) * 15, 12, 12, BL, NOIR, nom='Jeton') for i in range(24)]; L.forme('rect', 12, 263, 186, 9, None, None, '24 = …… × ……        24 = …… × ……        24 = …… × ……        24 = …… × …… + ……', 12.5, marge=(1, 0), nom='Égalités')
    elif m == 'fractions':
        T('Découpe chaque bande. Plie, colorie et compare. Toutes les bandes ont la même longueur : 1 unité.')
        for j, d in enumerate([1, 2, 3, 4, 5, 6, 8, 9, 10]): [L.forme('rect', 12 + i * 186 / d, 48 + j * 24, 186 / d, 21, BL, NOIR, '1' if d == 1 else f'1/{d}', 16 if d < 8 else 13, True, al='c', marge=(0, 0), nom=f'Part 1/{d}') for i in range(d)]
    elif m == 'conversion':
        T('Écris un chiffre par case. Lis ensuite la mesure dans une autre unité.')
        for j, (t, u) in enumerate([('Longueurs', ['km', 'hm', 'dam', 'm', 'dm', 'cm', 'mm']), ('Masses', ['kg', 'hg', 'dag', 'g', 'dg', 'cg', 'mg']), ('Capacités', ['hL', 'daL', 'L', 'dL', 'cL', 'mL'])]): y = 47 + j * 62; L.exo(y, j + 1, t, 'p-loupe'); grille(12, y + 10, 186, 12, [u] + [[''] * len(u)] * 3, 15)
        L.boite(12, 236, 186, 30, [[('À savoir', {'gras': True})], '1 m = 100 cm = 1 000 mm       1 km = 1 000 m', '1 kg = 1 000 g       1 L = 10 dL = 100 cL = 1 000 mL'], r=4, pt=13, fill=G3, trait=None, interl=1.25, marge=(5, 1))
    elif m == 'horloge':
        T('Découpe l\'horloge et les aiguilles. Fixe-les au centre avec une attache.'); horloge(ToileWord(L, 27, 48, 1), lambda *o: None, 0, 0, 156)
        L.forme('rect', 30, 210, 45, 9, BL, NOIR, 'heures', 11, True, al='c', marge=(0, 0), nom='Petite aiguille'); L.forme('rect', 90, 210, 66, 7, G3, NOIR, 'minutes', 11, True, al='c', marge=(0, 0), nom='Grande aiguille'); L.exo(224, 1, 'Montre ces heures à ton voisin.', 'p-duo'); [L.boite(12 + (i % 4) * 47, 234 + (i // 4) * 14, 45, 12, t, r=4, pt=15, gras=True, al='c') for i, t in enumerate(['8 h', '9 h 30', '10 h 15', '7 h 45', '14 h 20', '11 h 05', '16 h 50', '6 h 25'])]
    elif m == 'quadrillage':
        T('Un carreau mesure 1 cm de côté. Trace un rectangle, compte le tour, puis les carreaux.'); carreaux(L, 12, 48, 180, 130, 10); L.exo(184, 1, 'Note tes rectangles.', 'p-stylo'); grille(12, 194, 186, 12, [['longueur', 'largeur', 'périmètre', 'aire']] + [['…… cm', '…… cm', '…… cm', '…… cm²']] * 5, 13)
    elif m == 'figures':
        T('Découpe les figures. Range-les : angles droits, côtés égaux, côtés parallèles.')
        for i, (t, a) in enumerate([('carré', 0), ('rectangle', 0), ('losange', 0), ('triangle rectangle', 0), ('triangle isocèle', 0), ('triangle équilatéral', 0), ('parallélogramme', 0), ('trapèze', 0), ('cercle', 0)]):
            x, y = 12 + (i % 3) * 62.5, 48 + (i // 3) * 58; L.forme('rect', x, y, 61, 56, None, G1, tirets=True, nom='Carte'); q = {'carré': ('rect', 34, 34), 'rectangle': ('rect', 48, 26), 'losange': ('diamond', 46, 32), 'triangle rectangle': ('rtTriangle', 42, 32), 'triangle isocèle': ('triangle', 28, 36), 'triangle équilatéral': ('triangle', 38, 33), 'parallélogramme': ('parallelogram', 48, 26), 'trapèze': ('trapezoid', 48, 26), 'cercle': ('ellipse', 36, 36)}[t]; L.forme(q[0], x + (61 - q[1]) / 2, y + 3 + (36 - q[2]) / 2, q[1], q[2], BL, NOIR, ep=1.75, nom=t); L.forme('rect', x, y + 44, 61, 9, None, None, t, 12, True, al='c', marge=(0, 0), nom='Nom')
        L.exo(226, 1, 'Écris le nom des figures.', 'p-stylo'); [L.forme('rect', 12, 236 + i * 10, 186, 9, None, None, t + ' : ……………………………………………………………………', 12, marge=(1, 0), nom='Tri') for i, t in enumerate(['4 angles droits', '4 côtés égaux', '3 côtés'])]
    elif m == 'prix':
        T('Joue au magasin avec ton voisin : choisis un article et une réduction, puis calcule le nouveau prix.')
        for i, (im, t) in enumerate([('backpack', '200 DH'), ('T-shirt', '80 DH'), ('running shoe', '150 DH'), ('soccer ball', '60 DH'), ('open book', '40 DH'), ('watch', '120 DH'), ('jeans', '180 DH'), ('pencil', '10 DH')]):
            if im not in IDX: im = 'label'
            x, y = 12 + (i % 4) * 47, 48 + (i // 4) * 50; L.forme('rect', x, y, 45, 48, BL, G1, tirets=True, nom='Étiquette'); L.image(om(im), x + 9, y + 3, 27, 27, t); L.forme('rect', x, y + 33, 45, 12, None, None, t, 18, True, al='c', marge=(0, 0), nom='Prix')
        [L.forme('rect', 12 + i * 37.4, 150, 36.4, 18, G3, NOIR, t, 18, True, al='c', tirets=True, marge=(0, 0), nom='Réduction') for i, t in enumerate(['− 10 %', '− 20 %', '− 25 %', '− 30 %', '− 50 %'])]
        L.exo(173, 1, 'Chaque case vaut 10 %. Colorie la réduction.', 'p-main'); [L.forme('rect', 12 + i * 18.6, 184 + j * 16, 18.6, 13, BL, NOIR, '10 %', 10, al='c', marge=(0, 0), nom='10 %') for j in range(3) for i in range(10)]; L.exo(233, 2, 'Note tes calculs.', 'p-stylo'); grille(12, 243, 186, 10, [['prix', 'réduction', 'je retire', 'nouveau prix'], ['', '', '', ''], ['', '', '', '']], 12)
    elif m in ('tiges', 'rapporteur', 'patron', 'aires', 'monnaie'): import fiche6_mod; fiche6_mod.page(m, L, T, grille)
    elif m == 'resolution':
        T('Utilise cette grille pour chaque problème. Coche quand l\'étape est faite.')
        for i, (t, a, h) in enumerate([('Je lis', '☐ Je lis deux fois.  ☐ Je raconte l\'histoire.  ☐ Je souligne la question.', 34), ('Je cherche', '☐ J\'entoure les nombres utiles.  ☐ Je barre ce qui ne sert pas.', 40), ('Je dessine', '☐ Un dessin simple ou un tableau.', 48), ('Je calcule', '☐ Étape 1.  ☐ Étape 2.  ☐ Je vérifie avec un calcul rapide.', 48), ('Je réponds', '☐ Une phrase.  ☐ L\'unité : DH, kg, m, élèves…', 34)]):
            y = 47 + sum([34, 40, 48, 48, 34][:i]) + i * 2.5; L.boite(12, y, 186, h, r=3); L.pastille(15, y + 2, i + 1, 8); L.forme('rect', 26, y + 1.5, 40, 9, None, None, t, 14, True, marge=(0, 0), nom=t); L.forme('rect', 66, y + 1.5, 130, 9, None, None, a, 10.5, marge=(0, 0), nom='Conseils')
            [ligne(L, 18, y + 18 + j * 8, 174) for j in range(int((h - 14) // 8))] if i != 2 else None
def f7(L, n, g, noms):
    langue.LATIN.update(noms or [])
    z = Z[n]; code = code_(n); L.page(); L.entete(code, 7, f'Grille d\'observation, groupe {g}', 'p-loupe', '16 élèves', 'Pour l\'enseignant, pendant la séance', eleve=False); L.forme('rect', 12, 37, 186, 9, None, None, [[('Je note :  ', {'gras': True}), ('+  réussi seul       ±  réussi avec aide       −  non réussi', {})]], 11, marge=(1, 0), nom='Codes'); C = [('N°', 9), ('Élève', 57), ('Dit la règle', 24), ('L\'explique', 24), ('Fiche 2 sur 4', 24), ('Fiche 3', 24), ('Billet sur 2', 24)]; x = 12
    for j, (t, w) in enumerate(C):
        L.forme('rect', x, 48, w, 10, G3, NOIR, t, 10, True, al='c', marge=(0, 0), nom=t)
        for i in range(16): L.forme('rect', x, 58 + i * 10, w, 10, BL, NOIR, str(i + 1) if j == 0 else noms[i] if j == 1 and noms else '', 10.5, j == 0, al='c' if j == 0 else 'g', marge=(1.5, 0), ep=.75, nom='Case')
        x += w
    L.boite(12, 222, 186, 54, [[('Objectif : ', {'gras': True}), (OBJ[n], {})], [('Fiche 2 : ', {'gras': True}), ('0, 1 ou 2 sur 4 : fiche 5 avec l\'enseignant. 3 ou 4 sur 4 : objectif atteint.', {})], [('Difficulté à surveiller : ', {'gras': True}), (z['dif'] + '.', {})], 'Élèves à revoir : ………………………………………………………………………………………', '………………………………………………………………………………………………………………'], r=4, pt=10.5, an='m', marge=(4, 2), interl=1.25)
def fiches(n, out, noms={}):
    """Feuille de l'élève (deux pages), corrigé (deux pages), matériel et grilles pour l'enseignant (trois pages)."""
    import ma_compact; code = code_(n)
    L = Livret(f'{code} - Fiches de l\'élève', code); ma_compact.deux(L, n, False); L.sauver(f'{out}/{code} - Fiches de l\'élève.docx')
    L = Livret(f'{code} - Corrigé', code); ma_compact.deux(L, n, True); L.sauver(f'{out}/{code} - Corrigé.docx')
    L = Livret(f'{code} - Matériel et grilles', code); f6(L, n); [f7(L, n, g, noms.get(str(g))) for g in (1, 2)]; L.sauver(f'{out}/{code} - Matériel et grilles.docx')
if __name__ == '__main__': sys.modules.setdefault('ma_fiches', sys.modules['__main__']); os.makedirs(sys.argv[2], exist_ok=True); fiches(int(sys.argv[1]), sys.argv[2], json.load(open(sys.argv[3])) if len(sys.argv) > 3 else {})
