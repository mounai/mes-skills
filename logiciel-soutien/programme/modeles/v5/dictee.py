"""Dictée visuelle chronométrée, neuf étapes sur une seule diapositive, tout en effets natifs."""
from moteur import *; from ecriture import Cahier, composer, poser, fin_x
NEUF = ['Découvrir', 'Lire', 'Observer', 'Mémoriser', 'Cacher', 'Écrire', 'Vérifier', 'Corriger', 'Réutiliser']

def neuf_etapes(d, y=640):
    """Bande des neuf étapes ; rend les pastilles actives, à faire apparaître tour à tour."""
    ws = [largeur(t, 12, True) + 44 for t in NEUF]; x = (L - sum(ws) - 40) / 2; act = []; pos = []
    for i, (t, w) in enumerate(zip(NEUF, ws)):
        d.forme(F.ROUNDED_RECTANGLE, x, y, w, 26, BLANC, 'BFCFCF', t, 12, True, GRIS, 'd', ray=.5, ep=.75, nom=f'Étape {i + 1}', marge=(11, 0)); d.forme(F.OVAL, x + 3, y + 3, 20, 20, 'E4ECEC', None, str(i + 1), 11, True, GRIS, marge=(0, 0), nom=f'Numéro {i + 1}'); pos.append((x, w)); x += w + 5
    for i, (t, w) in enumerate(zip(NEUF, ws)):
        x = pos[i][0]; act.append([d.forme(F.ROUNDED_RECTANGLE, x, y, w, 26, TEAL, TEAL, t, 12, True, BLANC, 'd', ray=.5, ep=.75, nom=f'Étape {i + 1} en cours', marge=(11, 0)), d.forme(F.OVAL, x + 3, y + 3, 20, 20, BLANC, None, str(i + 1), 11, True, TEAL, marge=(0, 0), nom=f'Numéro {i + 1} en cours')])
    return act

def couper(segs):
    """Lignes d'un texte dicté : un segment « \\n » passe à la ligne."""
    L_ = [[]]
    for t, k in segs: L_.append([]) if t == '\n' else L_[-1].append((t, k))
    return L_
def segments(d, segs, x, y, w, h, pt, coul=ENCRE, nom='Mot'):
    """Pose un mot découpé en morceaux, chacun dans sa zone de texte modifiable. segs = [(texte, difficile)]."""
    out = []; LG = couper(segs); hl = (h if len(LG) == 1 else h - 16) / len(LG); y0 = y if len(LG) == 1 else y + 4
    for n, lg in enumerate(LG):
        xx = x + (w - largeur(''.join(t for t, _ in lg), pt, True)) / 2; av = ''
        for t, dif in lg:
            l = largeur(t, pt, True)
            if t.strip(): out.append((d.texte(xx, y0 + n * hl, l + 2, hl, t, pt, True, coul, 'g', 'm', nom=f'{nom} : {t.strip()}', plie=False), dif, xx, l, t, y0 + n * hl, hl))
            xx += l
    return out

def tient(t, w, h, pt):
    """Plus grande taille qui tient dans w × h."""
    while pt > 13:
        lig, cur = 1, 0
        for m in t.split(' '):
            l = largeur(m + ' ', pt)
            if cur + l > w and cur: lig += 1; cur = 0
            cur += l
        if lig * pt / .75 * 1.19 <= h: break
        pt -= 1
    return pt
def dictee(d, item):
    """item : segs, syll (morceaux à lire), attention [(repère, explication)], memo, ecrit (s), phrase (réemploi), dire, qui"""
    segs = item['segs']; LG = couper(segs); LT = [''.join(t for t, _ in l) for l in LG]; mot = ' '.join(LT); phrase = item.get('phr', len(mot) > 12); X, Y, W, HH = 316, 172, 690, 214; pt = 36 if phrase else 84
    while max(largeur(t, pt, True) for t in LT) > W - 40: pt -= 2
    act = neuf_etapes(d)
    d.image(item['qui'], 60, 176, 220, 230, item['alt']); carte = d.carte(X, Y, W, HH, nom='Carte du mot')
    d.texte(X, Y, W, HH, '?', 84, True, 'E6D8C9', 'c', 'm', nom='Mot caché'); cache = d.s.shapes[-1]
    st = lambda t, p, f: [d.forme(F.ROUNDED_RECTANGLE, 64, 416, 212, 44, f, None, t, 18, True, BLANC, ray=.5, nom=f'Statut : {t}', marge=(30, 0)), d.forme(F.OVAL, 68, 420, 36, 36, BLANC, None, nom='Disque du statut'), d.image(p, 76, 428, 20, 20, t, f'Picto : {t}')]
    pose = st('Stylo posé', 'p-main', BRUN); ecrit = st('J\'écris', 'p-stylo', TEAL); pose2 = st('Stylo posé', 'p-main', BRUN)
    def signe(im, t, c, f, barre):
        o = [d.forme(F.OVAL, 1040, 200, 176, 176, f, c, ep=5, nom=f'Signe : {t}'), d.image(im, 1084, 244, 88, 88, t, f'Grand picto : {t}')]
        if barre: o.append(d.ligne(1066, 226, 1190, 350, c, 9, nom='Barre d\'interdiction'))
        o.append(d.texte(1010, 384, 236, 30, t, 18, True, c, 'c', 'm', nom=f'Légende : {t}')); return o
    noir = segments(d, segs, X, Y, W, HH, pt); dif = [d.texte(x, yy, l + 2, hh, t, pt, True, ORANGE, 'g', 'm', nom=f'Difficulté : {t.strip()}', plie=False) for _, k, x, l, t, yy, hh in noir if k]
    # lecture : un arc sous chaque syllabe (ou chaque groupe de mots)
    arcs = []; cur = 0; li = 0; hl = HH if len(LT) == 1 else (HH - 16) / 2
    for s in item['syll']:
        if s not in LT[li][cur:]: li += 1; cur = 0
        lt = LT[li]; i = lt.index(s, cur); x0 = X + (W - largeur(lt, pt, True)) / 2; a = x0 + largeur(lt[:i], pt, True); b = a + largeur(s, pt, True); cur = i + len(s); n = 14
        yb = (Y + HH / 2 + (pt * .62 + 14 if not phrase else 40)) if len(LT) == 1 else Y + 4 + hl * (li + .5) + 24
        arcs.append(d.trace([(a + (b - a) * k / n, yb + 14 * math.sin(math.pi * k / n)) for k in range(n + 1)], TEAL, 4, f'Lecture : {s}'))
    # le mot écrit sur le lignage du cahier, pour vérifier et corriger
    u = 24 if phrase else 40
    while max(fin_x(composer(t, 0, 0, u)) for t in LT) > W - 30: u -= 1
    cah = Cahier(d, X, Y, W, HH, u, round(HH / 2 + u) if len(LT) == 1 else round(HH / 2 - u * 1.2)); cp = []
    for n, t in enumerate(LT): cp += composer(t, X + (W - fin_x(composer(t, 0, 0, u))) / 2, cah.ligne(n), u)
    ep = 4 if phrase else 6; encre = poser(d, cp, BLEU, ep, nom='Mon cahier')
    gr = []; n = -1
    for t, k in segs:
        lt = [c for c in t if c not in ' \n']; a = n + 1; n += len(lt)
        if k: gr.append(poser(d, cp[a:n + 1], ORANGE, ep + 1, nom='Lettre à vérifier'))
    modele = [cah.im, cah.cadre] + encre
    # observation
    ob = []; ya = 410; h = 92
    for i, (r, t) in enumerate(item['attention']):
        o = [d.forme(F.ROUNDED_RECTANGLE, X, ya + i * (h + 10), W, h, 'FFF3C4', ORF, None, ray=14, nom=f'Attention {i + 1}'), d.forme(F.OVAL, X + 14, ya + i * (h + 10) + 21, 50, 50, ORANGE, None, r, 22 if len(r) < 3 else 15, True, BLANC, marge=(0, 0), nom=f'Repère {i + 1}'), d.texte(X + 80, ya + i * (h + 10) + 6, W - 96, h - 12, t, tient(t, W - 102, h - 14, 21), an='m', nom=f'Explication {i + 1}')]; ob.append(o)
    # vérification, autocorrection, réemploi
    verif = [d.forme(F.ROUNDED_RECTANGLE, X, ya, W, 74, VERTC, VERT, 'Je compare mon mot et le modèle, lettre par lettre.' if not phrase else 'Je compare ma phrase et le modèle, mot par mot.', 19, True, VERT, ray=14, nom='Vérification', marge=(20, 4))]
    cor = []
    for i, (r, t) in enumerate(item['correction']):
        y = ya + 84 + i * 62; cor.append([d.forme(F.ROUNDED_RECTANGLE, X, y, W, 54, BLANC, VERT, None, ray=12, nom=f'Correction {i + 1}'), d.forme(F.OVAL, X + 10, y + 9, 36, 36, VERT, None, nom='Disque vert'), d.image('p-cocheb', X + 18, y + 17, 20, 20, 'Coche', 'Coche'), d.texte(X + 60, y + 2, W - 76, 50, t, tient(t, W - 82, 48, 20), an='m', nom=f'Point à vérifier {i + 1}')])
    bul = d.bulle(X, ya + 14, W, 110, [item['phrase']], (292, 476), 26, TEAL, BLANC, 'Réemploi'); con = d.texte(X, ya + 142, W, 60, item['consigne2'], 20, True, TEAL, 'c', 'm', nom='Consigne de réemploi')
    interdit = signe('p-stylo', 'Stylo posé', ROUGE, ROUGEC, True); vert = signe('p-stylo', 'J\'écris', VERT, VERTC, False); interdit2 = signe('p-stylo', 'Stylo posé', ROUGE, ROUGEC, True)
    ecran = [d.texte(X, 172, W, 50, 'Je prends mon stylo et j\'écris.', 26, True, VERT, 'c', 'm', nom='Annonce : j\'écris'), d.texte(X, 172, W, 50, 'La cloche a sonné : je pose mon stylo.', 26, True, ROUGE, 'c', 'm', nom='Annonce : stylo posé')]
    plus = d.forme(F.ROUNDED_RECTANGLE, 1052, 434, 152, 40, ORANGEC, ORANGE, 'Encore 10 s', 16, True, ORANGE, ray=.5, nom='Bouton : encore 10 secondes'); cx, cy, R = 1128, 288, 82
    aller = lambda i, t=0: (d.sort(act[i - 1], 'net', t) if i else None, d.entre(act[i], 'net', t))
    d.clic('Le mot apparaît, au centre.' if not phrase else 'La phrase apparaît.', 'Stylos posés. Regardez.', mot); aller(0); d.sort(cache, 'net'); d.entre([n[0] for n in noir], 'fondu', 0, 500)
    d.clic('Les syllabes sont soulignées une à une.' if not phrase else 'Les groupes de mots sont soulignés un à un.', item['dire']); aller(1); [d.entre(a, 'gauche', 200 + 900 * i, 600) for i, a in enumerate(arcs)]
    for i, o in enumerate(ob):
        d.clic('La difficulté se colore, l\'explication apparaît.', item['attention'][i][1]); 
        if i == 0: aller(2); d.sort(arcs, 'fondu')
        for z in [z for z, q in zip(dif, item['ordre']) if q == i]: d.entre(z, 'fondu', 0, 400); d.insiste(z, 400)
        d.entre(o, 'fondu', 300)
    d.clic(f'Le mot reste {item["memo"]} s, puis il disparaît tout seul. Les élèves écrivent pendant {item["ecrit"]} s. La cloche annonce la fin. Un clic avant la fin passe directement à la correction.' if not phrase else f'La phrase reste {item["memo"]} s, puis elle disparaît toute seule. Les élèves écrivent pendant {item["ecrit"]} s. La cloche annonce la fin. Un clic avant la fin passe directement à la correction.', 'Je photographie dans ma tête. Quand tout disparaît, j\'écris.')
    aller(3); d.sort([z for o in ob for z in o] + dif, 'fondu', 0, 300)
    d.sort(interdit, 'fondu', 0, 200); f = d.chrono(cx, cy, R, 400, item['memo'], 1, son=False, etiq='Je mémorise'); c1 = d.dernier_chrono
    aller(4, f); d.sort([n[0] for n in noir], 'fondu', f, 500); d.sort(c1 + [carte], 'net', f + 500)
    aller(5, f + 900); d.sort(pose, 'net', f + 900); d.entre(ecrit, 'net', f + 900); d.entre(vert + [ecran[0]], 'zoom', f + 900, 300); d.entre(plus, 'fondu', f + 900)
    g = d.chrono(X + W / 2, 412, 168, f + 900, item['ecrit'], 1 if item['ecrit'] <= 20 else 5, son=True); d.sort([ecrit[0], ecrit[1], ecrit[2], ecran[0]] + vert, 'net', g); d.entre(pose2 + interdit2 + [ecran[1]], 'net', g); c2 = d.dernier_chrono
    e = d.au_clic_sur(plus); d.chrono(1128, 552, 56, 0, 10, 1, ou=e); c3 = d.dernier_chrono; d.sort(c3, 'fondu', 12500, 300, ou=e)
    d.clic('Le mot revient, écrit sur les lignes du cahier. Les élèves comparent avant toute explication.', 'Stylo vert. Je compare avec le modèle.', mot); aller(6); d.sort(c2 + [plus, ecran[1]], 'net'); d.entre([cah.im, cah.cadre], 'fondu', 0, 200); d.entre(encre, 'gauche', 200, 900); d.entre(verif, 'fondu', 300)
    for i, o in enumerate(cor):
        d.clic('Un point à vérifier s\'affiche, la lettre se colore.', item['correction'][i][1])
        if i == 0: aller(7)
        for z in [z for z, q in zip(gr, item['ordre']) if q == i]: d.entre(z, 'fondu', 0, 400)
        d.entre(o, 'fondu', 200)
    d.clic('Le mot est réemployé dans une phrase, à l\'oral.' if not phrase else 'La phrase est transformée à l\'oral.', item['consigne2'], item['reemploi']); aller(8); d.sort(verif + [z for o in cor for z in o], 'fondu', 0, 200); d.entre([bul, con], 'fondu', 300)
