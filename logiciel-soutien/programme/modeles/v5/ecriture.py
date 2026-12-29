"""Écriture animée : lignage du cahier de l'élève, tracés dans l'ordre du geste, main qui tient le stylo."""
import json, math
from PIL import Image, ImageDraw
from moteur import *
T = json.load(open(IMG + '/lettres.json')); POINTE = .5296    # pointe du stylo : bord gauche, 52,96 % de la hauteur
VIOLET, INTER, MARGE = '8F86CC', 'A9CBE0', 'EE7A8F'

def cahier_png(chemin, w, h, u, base, marge=None, nb=False, k=2):
    """Lignage relevé sur la photo du cahier : carreau carré, 3 interlignes fins entre deux lignes principales,
    verticales seulement à droite de la marge rouge. u = un interligne (2 mm) en pixels ; base = ligne principale ; marge = x du trait rouge."""
    im = Image.new('RGB', (int(w * k), int(h * k)), 'white'); d = ImageDraw.Draw(im); C = 4 * u
    v, i_, m = ('#777777', '#BDBDBD', '#333333') if nb else ('#' + VIOLET, '#' + INTER, '#' + MARGE); e = max(1, round(u / 26 * k)); x0 = -1
    n = -int(base / u) - 1; f = lambda t: int(round(t * k))
    while base + n * u < h + u:
        y = f(base + n * u)
        if n % 4: d.line((0, y, im.width, y), fill=i_, width=e)
        n += 1
    x = (marge if marge is not None else -C / 2) + C
    while x < w: d.line((f(x), 0, f(x), im.height), fill=v, width=round(e * 1.6)); x += C
    n = -int(base / C) - 1
    while base + n * C < h + C: y = f(base + n * C); d.line((0, y, im.width, y), fill=v, width=round(e * 2)); n += 1
    if marge is not None: d.line((f(marge), 0, f(marge), im.height), fill=m, width=round(e * 2.2))
    im.quantize(64).save(chemin, optimize=True); return chemin

def page_png(chemin, nb=False):
    """La page entière du cahier, à l'échelle : 170 × 220 mm, 23 lignes, marge et verticales comme sur la photo."""
    k = 5; W, HH = 170, 220; im = Image.new('RGB', (W * k, HH * k), 'white'); d = ImageDraw.Draw(im); f = lambda t: round(t * k)
    v, i_, m = ('#777777', '#BDBDBD', '#333333') if nb else ('#' + VIOLET, '#' + INTER, '#' + MARGE); y0 = 28; ma = 26
    for n in range(-3, 23 * 4): 
        if n % 4: d.line((0, f(y0 + n * 2), W * k, f(y0 + n * 2)), fill=i_, width=1)
    x = ma + 8
    while x < W: d.line((f(x), 0, f(x), HH * k), fill=v, width=2); x += 8
    for n in range(23): d.line((0, f(y0 + n * 8), W * k, f(y0 + n * 8)), fill=v, width=2)
    d.line((f(ma), 0, f(ma), HH * k), fill=m, width=3); im.save(chemin, optimize=True); return chemin

class Cahier:
    def __init__(s, d, x, y, w, h, u, base, marge=None, nom='Lignage du cahier'):
        s.d, s.x, s.y, s.w, s.h, s.u, s.b = d, x, y, w, h, u, y + base; s.m = x + marge if marge is not None else None
        ch = f'{IMG}/lignage-{w}-{h}-{u}-{base}-{marge}.png'; cahier_png(ch, w, h, u, base, marge); s.im = d.image(ch, x, y, w=w, alt='Lignage du cahier de l\'élève : lignes principales, trois interlignes, carreaux et marge rouge', de=nom)
        s.cadre = d.forme(F.RECTANGLE, x, y, w, h, None, 'D8C8BA', ep=1, nom='Bord du cahier')
    def ligne(s, n=0): return s.b + n * 4 * s.u        # n-ième ligne principale (vers le bas)

def composer(texte, x, base, u, espace=.42, mot=1.15):
    """Rend [(lettre, x, largeur, [traits])] ; trait = ('l', points px) ou ('p', point px)."""
    out = []
    for ch in texte:
        if ch == ' ': x += (mot - espace) * u; continue
        g = T[ch]; tr = []
        for t in g['traits']: tr.append(('p', (x + t['point'][0] * u, base - t['point'][1] * u)) if 'point' in t else ('l', [(x + a * u, base - b * u) for a, b in t['pts']]))
        out.append((ch, x, g['larg'] * u, tr)); x += (g['larg'] + espace) * u
    return out
def fin_x(comp): return comp[-1][1] + comp[-1][2]

def reechantillonner(p, pas):
    out, r = [p[0]], 0
    for a, b in zip(p, p[1:]):
        dd = math.dist(a, b)
        if dd == 0: continue
        q = pas - r
        while q <= dd: out.append((a[0] + (b[0] - a[0]) * q / dd, a[1] + (b[1] - a[1]) * q / dd)); q += pas
        r = dd - (q - pas)
    if math.dist(out[-1], p[-1]) > pas * .3: out.append(p[-1])
    else: out[-1] = p[-1]
    return out
def longueur(p): return sum(math.dist(a, b) for a, b in zip(p, p[1:]))

def poser(d, comp, coul=ENCRE, ep=6, pointille=False, nom='Modèle'):
    """Écriture fixe (modèle, pointillés à repasser, travail d'élève)."""
    r = []
    for ch, x, l, tr in comp:
        for k, t in tr: r.append(d.trace(reechantillonner(t, max(3, ep)), coul, ep, f'{nom} : {ch}', tirets=pointille) if k == 'l' else d.forme(F.OVAL, t[0] - ep * .75, t[1] - ep * .75, ep * 1.5, ep * 1.5, coul, None, nom=f'{nom} : point du {ch}'))
    return r

class Geste:
    """La main et l'encre d'un mot. preparer() crée les objets (la main au-dessus de l'encre) ; jouer() synchronise main et encre."""
    def __init__(s, d, comp, ep=6, coul=BLEU, vitesse=110, taille=300, nom='Encre'):
        s.d, s.v, s.ep, s.t = d, vitesse, ep, taille; s.traits = []
        for i, (ch, x, l, tr) in enumerate(comp):
            for j, (k, t) in enumerate(tr):
                if k == 'p': r = ep * .8; s.traits.append(dict(lettre=i, pts=[t, t], objs=[d.forme(F.OVAL, t[0] - r, t[1] - r, 2 * r, 2 * r, coul, None, nom=f'{nom} {ch}, point')], mode='p')); continue
                a, b = t[0], t[-1]; droit = abs(longueur(t) - math.dist(a, b)) < .5 and (abs(a[0] - b[0]) < .5 or abs(a[1] - b[1]) < .5)
                if droit: s.traits.append(dict(lettre=i, pts=[a, b], objs=[d.trace([a, b], coul, ep, f'{nom} {ch}, trait {j + 1}')], mode=('bas' if b[1] > a[1] else 'haut') if abs(a[0] - b[0]) < .5 else 'gauche' if b[0] > a[0] else 'droite'))
                else:
                    q = reechantillonner(t, max(4.5, ep * .9)); s.traits.append(dict(lettre=i, pts=q, objs=[d.trace(q[m:m + 2], coul, ep, f'{nom} {ch}, trait {j + 1}.{m + 1}') for m in range(len(q) - 1)], mode='seg'))
        s.main = None
    def poser_main(s):
        x, y = s.traits[0]['pts'][0]; h = s.t * 1047 / 994; s.base = (x, y); s.main = s.d.image('main', x, y - POINTE * h, w=s.t, alt='Main qui tient le stylo entre le pouce, l\'index et le majeur', de='Main et stylo'); return s
    def jouer(s, t=0, debut=0, fin=None, ou=None, lever=230, entree=True, sortie=True, pause=0, garde=None):
        """Trace les traits [debut, fin[ ; rend l'instant de fin. garde : dernière position si la main est déjà là."""
        d = s.d; tr = s.traits[debut:fin]; pos = garde
        if entree:
            if debut == 0 and garde is None: d.entre(s.main, 'fondu', t, 300, ou=ou); t += 600; pos = s.base
            else: d.entre(s.main, 'fondu', t, 200, ou=ou); t += 250
        for n, q in enumerate(tr):
            a, b = q['pts'][0], q['pts'][-1]
            if pos is None: pos = s.base
            if math.dist(pos, a) > 1.5:           # lever de stylo : la pointe quitte la feuille puis se repose
                m = max(14, min(34, math.dist(pos, a) * .25)); arc = [(pos[0] + (a[0] - pos[0]) * i / 10, pos[1] + (a[1] - pos[1]) * i / 10 - m * math.sin(math.pi * i / 10)) for i in range(11)]
                dl = lever + math.dist(pos, a) * 1.2; t = d.chemin(s.main, arc, t, dl, s.base, ou=ou) + 60
            if q['mode'] == 'p':
                d.chemin(s.main, [(a[0], a[1]), (a[0] + .5, a[1] + 1)], t, 120, s.base, ou=ou); d.entre(q['objs'][0], 'net', t + 60, ou=ou); t += 220
            else:
                L_ = longueur(q['pts']); dur = max(180, L_ / s.v * 1000); d.chemin(s.main, reechantillonner(q['pts'], 5), t, dur, s.base, ou=ou)
                if q['mode'] == 'seg':
                    N = len(q['objs'])
                    for i, o in enumerate(q['objs']): d.entre(o, 'net', t + dur * i / N, ou=ou)
                else: d.entre(q['objs'][0], q['mode'], t, int(dur), ou=ou)
                t += dur
            pos = b; t += pause
        s.pos = pos
        if sortie:
            d.chemin(s.main, [(pos[0] + 6 * i, pos[1] + 3 * i) for i in range(8)], t + 60, 260, s.base, ou=ou); d.sort(s.main, 'fondu', t + 120, 260, ou=ou); t += 420
        return int(t)
    def effacer(s, t=0, ou=None):
        for q in s.traits: s.d.sort(q['objs'], 'net', t, ou=ou)
        s.d.sort(s.main, 'net', t, ou=ou)
    def objets(s): return [o for q in s.traits for o in q['objs']]

SEPT = ['Observer', 'Regarder la main', 'Dire le geste', 'Imiter', 'S\'entraîner', 'Écrire seul', 'Comparer']
def sept_etapes(d, actives, y=640):
    ws = [largeur(t, 12, True) + 48 for t in SEPT]; x = (L - sum(ws) - 36) / 2
    for i, (t, w) in enumerate(zip(SEPT, ws)):
        on = i + 1 in actives; av = i + 1 < min(actives)
        d.forme(F.ROUNDED_RECTANGLE, x, y, w, 26, TEAL if on else TEALC if av else BLANC, TEAL if on or av else 'BFCFCF', t, 12, True, BLANC if on else TEAL if av else GRIS, 'd', ray=.5, ep=.75, nom=f'Étape d\'écriture {i + 1}', marge=(12, 0))
        d.forme(F.OVAL, x + 3, y + 3, 20, 20, BLANC if on else TEAL if av else 'E4ECEC', None, str(i + 1), 11, True, TEAL if on else BLANC if av else GRIS, marge=(0, 0), nom='Numéro d\'étape'); x += w + 6

GESTES = {
 'l': dict(dit=['Je pose la pointe deux interlignes au-dessus de la ligne.', 'Je descends tout droit.', 'Je m\'arrête sur la ligne.'], haut=2, mot='une grande barre'),
 'i': dict(dit=['Je pose la pointe un interligne au-dessus de la ligne.', 'Je descends tout droit et je m\'arrête sur la ligne.', 'Je lève le stylo. Je pose le point au-dessus.'], haut=1, mot='une petite barre et un point'),
 't': dict(dit=['Je pars entre le premier et le deuxième interligne.', 'Je descends, puis je tourne un peu vers la droite.', 'Je lève le stylo. Je trace la petite barre sur l\'interligne.'], haut=1.6, mot='une barre et un trait'),
}

def lettre(d, l, tete=None):
    """Étapes 1 à 3 pour une lettre : observer le modèle, regarder la main, dire le geste."""
    G = GESTES[l]; u = 72; c = Cahier(d, 48, 168, 790, 456, u, 316, 56); b = c.ligne(); x = c.m + 58
    comp = composer(l, x, b, u); mod = poser(d, comp, 'B9AFA6', 10, nom='Lettre modèle')
    xm = x - 26; hh = G['haut'] * u; acc = d.forme(F.LEFT_BRACE, xm - 14, b - hh, 18, hh, None, ORANGE, ep=2.25, nom='Hauteur')
    et = d.etiquette(x + comp[0][2] + 34, b - hh / 2 - 15, {2: '2 interlignes', 1: '1 interligne', 1.6: '1 interligne et demi'}[G['haut']], ORANGE, nom='Nom de la hauteur')
    dep = comp[0][3][0][1][0]; pd = d.forme(F.OVAL, dep[0] - 11, dep[1] - 11, 22, 22, VERT, BLANC, '1', 12, True, BLANC, marge=(0, 0), nom='Départ 1')
    q = comp[0][3][1:]; pd2 = []
    for i, t in enumerate(q):
        z = t[1] if t[0] == 'p' else t[1][0]; pd2.append(d.forme(F.OVAL, z[0] - (11 if t[0] == 'l' else 11) - (16 if t[0] == 'l' else 24), z[1] - 11, 22, 22, VERT, BLANC, str(i + 2), 12, True, BLANC, marge=(0, 0), nom=f'Départ {i + 2}'))
    x2, x3 = c.m + 4 * u + 60, c.m + 8 * u + 20
    g1 = Geste(d, composer(l, x3, b, u), 10, vitesse=62, taille=330); g2 = Geste(d, composer(l, x2, b, u), 10, vitesse=62, taille=330)
    R = 862; cartes = []
    d.etiquette(R, 170, f'La lettre « {l} » : {G["mot"]}', TEAL, pt=14)
    for i, t in enumerate(G['dit']): cartes.append([d.carte(R, 212 + i * 128, 370, 112, nom=f'Carte {i + 1}'), d.pastille(R + 14, 212 + i * 128 + 39, i + 1), d.texte(R + 62, 212 + i * 128 + 8, 296, 96, t, 19, an='m', nom=f'Geste {i + 1}')])
    bt = d.forme(F.ROUNDED_RECTANGLE, 700, 178, 128, 34, TEAL, None, 'Revoir', 14, True, BLANC, 'd', ray=.5, nom='Bouton : revoir le geste', marge=(18, 0)); ic = d.image('p-revoir', 714, 186, 18, 18, 'Revoir', 'Icône revoir')
    g1.poser_main(); g2.poser_main(); sept_etapes(d, [1, 2, 3])
    d.clic('La lettre modèle est observée : sa hauteur et son point de départ apparaissent.', f'Regardez la lettre {l}. Où commence-t-elle ? Combien d\'interlignes prend-elle ?', f'{et.text_frame.text} ; elle commence au point 1.')
    d.entre([acc, et], 'fondu', 0); d.entre(pd, 'zoom', 500); [d.entre(p, 'zoom', 900 + 300 * i) for i, p in enumerate(pd2)]
    d.clic('La main trace la lettre lentement, sans parler. « Revoir » relance le geste autant de fois que nécessaire.', 'Stylos posés. Regardez seulement la main.')
    g1.jouer(0)
    ref = d.au_clic_sur(bt); g1.effacer(0, ref); g1.jouer(150, ou=ref); ref = d.au_clic_sur(ic); g1.effacer(0, ref); g1.jouer(150, ou=ref)
    # explicitation : la même lettre, geste par geste
    n = len(g2.traits); dires = G['dit']
    d.clic('La pointe se pose au point de départ.', dires[0]); d.entre(cartes[0], 'fondu'); d.entre(g2.main, 'fondu', 200, 300)
    if n == 1:
        d.clic('La main descend.', dires[1]); d.entre(cartes[1], 'fondu'); g2.jouer(500, sortie=False, entree=False, garde=g2.base)
        d.clic('La pointe est arrêtée sur la ligne.', dires[2]); d.entre(cartes[2], 'fondu'); d.sort(g2.main, 'fondu', 900)
    else:
        d.clic('La main trace le premier trait.', dires[1]); d.entre(cartes[1], 'fondu'); g2.jouer(500, 0, 1, sortie=False, entree=False, garde=g2.base)
        d.clic('Le stylo se lève, puis la main trace la fin de la lettre.', dires[2]); d.entre(cartes[2], 'fondu'); g2.jouer(500, 1, None, entree=False, garde=g2.pos)
