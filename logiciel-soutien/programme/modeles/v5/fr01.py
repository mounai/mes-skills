"""Séance pilote FR 01 : Je me prépare à bien écrire. La même source donne le PowerPoint, ses notes et la fiche de l'enseignant."""
import json, sys
from moteur import *; from ecriture import *; from dictee import dictee
ETAPES = ['Rituel', 'Objectif', 'Modelage', 'Ensemble', 'Seul', 'Je réutilise', 'Bilan']; DUREES = [10, 5, 15, 20, 20, 10, 10]
MOTS = ['un lit', 'la colle', 'un clou', 'une dictée', 'le dos', 'la date', 'une étoile', 'le tableau']; DESS = ['lit', 'colle', 'clou', None, 'dos', None, 'etoile', 'tableau']
PHRASES = ['Je pose mes pieds au sol.', 'La feuille est un peu penchée.', 'Je tiens mon stylo avec trois doigts.', 'Mes lettres se posent sur la ligne.']
TXT = ['Lila apprend à bien écrire.', 'D\'abord, elle s\'assoit le dos droit.', 'Ses deux pieds touchent le sol.', 'Elle penche un peu sa feuille et la tient avec l\'autre main.', 'Ensuite, elle forme chaque lettre lentement.', 'À la fin, elle relit : tout le monde peut lire sa phrase !']
QR = [('Que fait Lila en premier ?', 'Elle s\'assoit le dos droit.', 1), ('Où sont ses deux pieds ?', 'Ils touchent le sol.', 2), ('Comment forme-t-elle chaque lettre ?', 'Lentement.', 4), ('Pourquoi relit-elle sa phrase ?', 'Pour vérifier que tout le monde peut la lire.', 5)]
VF = [('Lila se tient le dos droit.', True, 'Oui : « elle s\'assoit le dos droit ».', 'Relis la deuxième phrase du texte.'), ('Elle écrit très vite.', False, 'Non : elle forme chaque lettre lentement.', 'Cherche le mot « lentement ».'), ('Elle penche un peu sa feuille.', True, 'Oui : « elle penche un peu sa feuille ».', 'Relis la quatrième phrase du texte.')]
DICTEE = [
 dict(segs=[('l', 1), ('i', 1)], syll=['li'], ordre=[0, 1], attention=[('l', 'La lettre l monte sur deux interlignes.'), ('i', 'La lettre i monte sur un interligne. Elle a un point.')], correction=[('l', 'Mon l est plus haut que mon i.'), ('i', 'Mon i a son point.')], memo=3, ecrit=8, dire='Je lis : li.', phrase='J\'entends « li » dans : un **lit**, un **li**vre, un **li**on.', consigne2='Dis un autre mot avec « li ».', reemploi='Un livre, un lion, lire, une ligne.', qui='lila', alt='Lila écoute'),
 dict(segs=[('un', 0), (' ', 0), ('li', 0), ('t', 1)], syll=['un', 'lit'], ordre=[1], attention=[('un lit', 'Il y a un espace entre « un » et « lit ».'), ('t', 'On n\'entend pas le t à la fin, mais on l\'écrit.')], correction=[('e', 'J\'ai laissé un espace entre les deux mots.'), ('t', 'J\'ai écrit le t à la fin.')], memo=5, ecrit=15, dire='Je lis : un – lit. Un lit.', phrase='Dans ma chambre, il y a **un lit**.', consigne2='Et dans ta chambre ? Réponds par une phrase.', reemploi='Dans ma chambre, il y a un lit et une table.', qui='amine', alt='Amine regarde le modèle'),
 dict(segs=[('la', 0), (' ', 0), ('d', 1), ('at', 0), ('e', 1)], syll=['la', 'date'], ordre=[0, 1], attention=[('d', 'Pour d, je fais d\'abord le rond, puis la grande barre.'), ('e', 'On n\'entend pas le e à la fin, mais on l\'écrit.')], correction=[('d', 'Mon d a le rond à gauche et la barre à droite.'), ('e', 'J\'ai écrit le e à la fin.')], memo=5, ecrit=15, dire='Je lis : la – date. La date.', phrase='J\'écris **la date** en haut de la page.', consigne2='Où écris-tu la date dans ton cahier ?', reemploi='J\'écris la date en haut de la page.', qui='salma', alt='Salma regarde le modèle'),
 dict(segs=[('le', 0), (' ', 0), ('do', 0), ('s', 1)], syll=['le', 'dos'], ordre=[1], attention=[('d', 'Le d a le rond à gauche, comme dans « date ».'), ('s', 'On n\'entend pas le s à la fin, mais on l\'écrit.')], correction=[('d', 'Mon d est dans le bon sens.'), ('s', 'J\'ai écrit le s à la fin.')], memo=5, ecrit=15, dire='Je lis : le – dos. Le dos.', phrase='Pour bien écrire, je tiens **le dos** droit.', consigne2='Montre le geste et répète la phrase.', reemploi='Je tiens le dos droit.', qui='samir', alt='Samir regarde le modèle'),
 dict(segs=[('J', 1), ('e pose mes pie', 0), ('ds', 1), (' ', 0), ('au', 1), (' sol', 0), ('.', 1)], syll=['Je pose', 'mes pieds', 'au sol'], ordre=[0, 1, 1, 0], attention=[('J', 'La phrase commence par une majuscule et finit par un point.'), ('ds', 'Dans « pieds », le d et le s sont muets. Le son « o » s\'écrit « au ».')], correction=[('M', 'J\'ai mis la majuscule et le point.'), ('d', 'J\'ai écrit « pieds » avec d et s, et « au » avec a et u.')], memo=10, ecrit=45, dire='Je lis : Je pose – mes pieds – au sol.', phrase='Lila **pose ses pieds au sol**. Et Amine ?', consigne2='Transforme la phrase avec « Il ».', reemploi='Il pose ses pieds au sol.', qui='lila', alt='Lila regarde la phrase')]

def riche(t, coul=TEAL): return [(p, {'gras': True, 'coul': coul}) if i % 2 else (p, {}) for i, p in enumerate(t.split('**')) if p]
def lignes(phr, pt, w, gras=()):
    """Coupe le texte suivi ; rend [(ligne, [(phrase, x0, x1)])] pour pouvoir surligner une phrase."""
    out, cur, x, esp = [], [], 0, largeur(' ', pt)
    for n, p in enumerate(phr):
        if p[:1] == '\n':
            p = p[1:]
            if cur: out.append(cur); cur, x = [], 0
        for m in p.replace(' :', '\u00a0:').replace(' !', '\u00a0!').split(' '):
            l = largeur(m, pt, n in gras)
            if x + l > w and cur: out.append(cur); cur, x = [], 0
            cur.append((m, n, x, x + l)); x += l + esp
    out.append(cur); return out
def suivi(d, phr, x, y, w, pt, inter, coul='FFE9A8', gras=()):
    """Texte suivi : une zone de texte par ligne, un surligneur par phrase. Rend {phrase: [surligneurs]}."""
    L_ = lignes(phr, pt, w, gras); sur = {}
    for i, l in enumerate(L_):
        for n in sorted({q for _, q, _, _ in l}):
            a = min(q[2] for q in l if q[1] == n); b = max(q[3] for q in l if q[1] == n); sur.setdefault(n, []).append(d.forme(F.ROUNDED_RECTANGLE, x + a - 5, y + i * inter + 1, b - a + 10, inter - 4, coul, None, ray=8, nom=f'Surlignage phrase {n + 1}'))
    for i, l in enumerate(L_): d.texte(x, y + i * inter, w + 60, inter, ' '.join(q[0] for q in l), pt, l[0][1] in gras, BRUN if l[0][1] in gras else ENCRE, an='m', nom=f'Texte, ligne {i + 1}')
    return sur, len(L_)

def construire(etats=False):
    D = Deck('FR 01 - Je me prépare à bien écrire', ETAPES, 'Français, séance 1', etats); D.entete = 'FR 01 · Je me prépare à bien écrire'
    def couverture(d):
        d.image('classe', 0, 0, L, H, 'Lila écrit à son bureau, le maître est debout près du tableau', 'Scène de classe')
        d.forme(F.ROUNDED_RECTANGLE, 48, 56, 400, 34, BRUN, None, 'Français · séance 1 · 90 minutes', 16, True, BLANC, ray=.5, nom='Discipline')
        t = d.s.shapes.title; t.left, t.top, t.width, t.height = [Emu(v * PX) for v in (524, 108, 440, 170)]; p = t.text_frame.paragraphs[0]; p.runs[0].font.size = Pt(40); p.runs[0].font.color.rgb = RGBColor.from_string(BLANC); p.alignment = PP_ALIGN.CENTER
        d.s.shapes._spTree.append(t._element)
        d.carte(48, 610, 760, 74, nom='Bandeau'); d.texte(72, 614, 720, 66, 'Aujourd\'hui : bien s\'installer, tracer l, i, t, écrire des mots.', 20, True, BRUN, an='m', nom='Annonce')
        d.clics[0]['fais'] = 'La page reste affichée pendant l\'installation et l\'appel.'; d.clics[0]['dis'] = 'Que voyez-vous ? Comment Lila est-elle assise ?'; d.clics[0]['rep'] = 'Elle écrit. Son dos est droit, ses pieds touchent le sol.'
    D.diapo(couverture, titre='Je me prépare à bien écrire', nu=True)
    def guide(d):
        d.carte(48, 116, 580, 540); d.texte(68, 126, 540, 30, 'Le déroulement des 90 minutes', 18, True, BRUN); y = 162
        det = ['mots, phrases, installation', 'objectif, ardoise', 'cahier, lettres l, i, t, mots', 'entraînement, dictée, texte', 'fiche 2 et fiche 3, correction', 'dialogue, jeu à deux', 'je retiens, billet de sortie']; h0 = 0
        for i, (e, m) in enumerate(zip(ETAPES, DUREES)): d.pastille(66, y + 4, i + 1, 15, pt=13); d.texte(108, y, 400, 40, [[(e + ' : ', {'gras': True}), det[i]]], 16, an='m'); d.texte(500, y, 116, 40, f'{h0} à {h0 + m} min', 14, True, TEAL, 'd', 'm'); h0 += m; y += 50
        d.texte(68, 524, 540, 120, [[('Matériel : ', {'gras': True}), 'ardoises, cahiers, fiches 1 à 4, stylo vert.'], [('Groupes : ', {'gras': True}), '2A avec aide, 2B commun, 2C défi. Le niveau vient du test.']], 16)
        d.carte(652, 116, 580, 540); d.texte(672, 126, 540, 30, 'Comment piloter le diaporama', 18, True, BRUN)
        for i, t in enumerate(['Un clic ou la flèche droite : l\'élément suivant apparaît.', 'Flèche gauche : l\'élément précédent revient.', '« Revoir » : la main refait le geste.', '« Encore 10 s » : du temps en plus pendant la dictée.', 'Vrai ou faux : cliquer sur la réponse choisie par les élèves.', 'Les chronomètres et la cloche se lancent seuls après le clic.', 'Les paroles et les réponses attendues sont dans les notes de chaque diapositive.']): d.pastille(672, 166 + i * 66, i + 1, 15, TEAL, pt=13); d.texte(716, 154 + i * 66, 500, 58, t, 16, an='m')
    D.diapo(guide, titre='Pour l\'enseignant (page masquée en classe)', cachee=True)

    # ---------- 1 Rituel
    def vite(d):
        c = []
        for i, m in enumerate(MOTS):
            x, y = 48 + (i % 4) * 300, 168 + (i // 4) * 232; d.carte(x, y, 284, 216, nom=f'Carte {i + 1}'); d.pastille(x + 10, y + 10, i + 1, 14, pt=13); g = []
            if DESS[i]: g.append(d.image(DESS[i], x + 82, y + 14, 120, 112, m, f'Image : {m}'))
            else: g.append(d.image('p-cahier' if m == 'une dictée' else 'p-chrono' if 0 else 'p-stylo', x + 106, y + 30, 72, 72, m, f'Image : {m}')) if m == 'une dictée' else g.append(d.forme(F.ROUNDED_RECTANGLE, x + 62, y + 36, 160, 62, 'FFF8E6', ORF, '29 / 12 / 2026', 16, True, BRUN, ray=10, nom='Image : la date'))
            g.append(d.texte(x + 6, y + 134, 272, 70, m, 34, True, al='c', an='m', nom=f'Mot : {m}')); c.append(g)
        for i, g in enumerate(c): d.clic(f'Le mot {i + 1} apparaît seul, l\'image vient une seconde après.', 'Lisez dans votre tête, puis tous ensemble.' if i == 0 else '', MOTS[i]); d.entre(g[1], 'net'); d.entre(g[0], 'fondu', 1300)
        d.clic('Les images s\'effacent. Relecture de tous les mots par un élève, puis par le groupe.', 'Sans les images maintenant !', ', '.join(MOTS) + '.'); d.sort([g[0] for g in c], 'fondu')
    D.diapo(vite, titre='Je lis vite et bien', etape=0, minutes=4, activite='Lecture éclair', consigne='Lis chaque mot dans ta tête, puis à voix haute.')
    def phr(d):
        V = [('lila_parle', 'Lila'), ('amine', 'Amine'), ('samir_parle', 'Samir'), ('salma', 'Salma')]
        for i, (p, (im, nm)) in enumerate(zip(PHRASES, V)):
            y = 166 + i * 118; a = d.image(im, 60, y, 104, 104, nm, nm); b = d.bulle(200, y + 8, 940, 88, p, (166, y + 54), 32, TEAL if i % 2 else BRUN); mt = d.pastille(1160, y + 36, i + 1)
            d.clic(f'La phrase {i + 1} apparaît.', ['Je lis d\'abord, vous répétez.', 'À vous : lisez tous ensemble.', 'Lecture à deux, à voix basse.', 'Qui lit seul ?'][i], p); d.entre([a, mt], 'fondu'); d.entre(b, 'gauche', 200, 900)
    D.diapo(phr, titre='Je lis des phrases', etape=0, minutes=3, activite='Lecture de phrases', consigne='Lis sans t\'arrêter entre les mots d\'un même groupe.')
    def install(d):
        C = [('bureau', 'Mes pieds sont au sol.', 'Lila est assise, les pieds au sol'), ('dos', 'Mon dos est droit.', 'Un dos droit'), ('feuille', 'Ma feuille est un peu penchée.', 'Une feuille penchée sur la table'), ('main', 'Je tiens mon stylo avec trois doigts.', 'Une main tient un stylo entre trois doigts')]
        for i, (im, t, alt) in enumerate(C):
            x = 48 + i * 300; g = [d.carte(x, 170, 284, 440, nom=f'Conseil {i + 1}'), d.image(im, x + 22, 196, 240, 240, alt), d.pastille(x + 124, 446, i + 1, 18), d.texte(x + 14, 490, 256, 112, t, 22, True, al='c', an='m', nom=f'Texte {i + 1}')]
            d.clic(f'Le conseil {i + 1} apparaît. Les élèves prennent la position.', t.replace('Mes', 'Posez vos').replace(' sont au sol', ' au sol') if i == 0 else ['', 'Redressez le dos.', 'Penchez un peu la feuille et tenez-la avec l\'autre main.', 'Le stylo entre le pouce et l\'index, posé sur le majeur.'][i], t); d.entre(g, 'fondu')
    D.diapo(install, titre='Je m\'installe pour écrire', etape=0, minutes=3, activite='Installation', consigne='Regarde, puis prends la même position.')

    # ---------- 2 Objectif
    def objectif(d):
        d.image('maitre_parle', 60, 180, 250, 260, 'Le maître explique'); b = d.bulle(340, 176, 860, 130, 'Aujourd\'hui, tu vas écrire l, i, t et des mots, bien posés sur la ligne.', (300, 300), 28, BRUN)
        G = [('p-oeil', 'Je regarde la main qui écrit.'), ('p-stylo', 'Je trace les lettres dans le bon sens.'), ('p-chrono', 'J\'écris des mots sous la dictée.')]; d.clics[0]['dis'] = 'Voici ce que vous saurez faire à la fin de la séance.'
        for i, (p, t) in enumerate(G):
            y = 330 + i * 72; g = [d.carte(340, y, 860, 60), d.image(p, 362, y + 14, 32, 32, t), d.texte(416, y, 760, 60, t, 23, an='m')]; d.clic(f'L\'étape {i + 1} apparaît.', t); d.entre(g, 'gauche', 0, 500)
        g = [d.forme(F.ROUNDED_RECTANGLE, 48, 562, 1152, 70, ORANGEC, ORANGE, [[('Le défi : ', {'gras': True, 'coul': ORANGE}), 'à la fin, écrire 3 mots sans regarder le modèle.']], 24, ray=16, nom='Défi', marge=(70, 4)), d.image('p-etoile', 66, 579, 36, 36, 'Étoile')]
        d.clic('Le défi de la séance apparaît.', 'Qui veut relever le défi ?'); d.entre(g, 'zoom', 0, 500)
    D.diapo(objectif, titre='Aujourd\'hui, j\'apprends à…', etape=1, minutes=2, activite='Objectif', consigne='Écoute ce que tu vas apprendre.')
    def ardoise(d):
        for i, (m, r) in enumerate([('un lit', 'Le t final est muet.'), ('la colle', 'Il y a deux l au milieu.')]):
            x = 48 + i * 440; d.forme(F.ROUNDED_RECTANGLE, x, 176, 420, 300, '2F4A3E', '8A5A33', None, ep=8, ray=18, nom=f'Ardoise {i + 1}'); q = d.texte(x, 176, 420, 300, '…', 60, True, 'A9C2B5', 'c', 'm', nom='Mot caché'); w = d.texte(x, 176, 420, 300, m, 60, True, BLANC, 'c', 'm', nom=f'Mot : {m}'); k = d.forme(F.ROUNDED_RECTANGLE, x + 10, 500, 400, 60, VERTC, VERT, r, 21, True, VERT, ray=14, nom='Explication')
            d.clic(f'L\'enseignant dit « {m} » deux fois. Les élèves écrivent pendant 20 secondes, la cloche sonne.', f'Écrivez sur l\'ardoise : {m}.'); f = d.chrono(1080, 320, 92, 0, 20, 1, etiq='J\'écris'); cr = d.dernier_chrono
            d.clic('Levez les ardoises, puis le mot s\'affiche.', 'Ardoises levées !', f'{m}. {r}'); d.sort(cr, 'net'); d.sort(q, 'net'); d.entre(w, 'gauche', 0, 700); d.entre(k, 'fondu', 700)
    D.diapo(ardoise, titre='Je vérifie ce que je sais', etape=1, minutes=3, activite='Prérequis à l\'ardoise', consigne='Écoute le mot, écris-le, puis lève ton ardoise à la cloche.')

    # ---------- 3 Modelage
    def cahier(d):
        ch = page_png(IMG + '/page.png'); pw = 340; px = 48; py = 166; pic = d.image(ch, px, py, w=pw, alt='Une page du cahier de l\'élève'); d.forme(F.RECTANGLE, px, py, pw, pw * 220 / 170, None, 'BBAEA2', ep=1.25, nom='Bord de la page')
        ech = pw / 170; lp = d.forme(F.RECTANGLE, px + 22 * ech, py + 60 * ech, 44 * ech, 26 * ech, None, ORANGE, ep=3, nom='Zone agrandie'); u = 44; c = Cahier(d, 430, 166, 500, 456, u, 316, 90)
        d.ligne(px + 66 * ech + 4, py + 73 * ech, 424, 380, ORANGE, 2.5, True, True, 'Vers la loupe'); y0 = c.ligne()
        A = [('La marge rouge', 'Je commence à écrire ici.', MARGE, d.trace([(c.m, 170), (c.m, 618)], ROUGE, 6, 'Marge')), ('La ligne', 'Les lettres se posent dessus.', '6F64BD', d.trace([(434, y0), (926, y0)], '5B4FB3', 7, 'Ligne principale')), ('Les interlignes', 'Ils donnent la hauteur des lettres.', '3F8DB5', [d.trace([(434, y0 - k * u), (926, y0 - k * u)], '3F8DB5', 4, f'Interligne {k}') for k in (1, 2, 3)]), ('Le carreau', 'Il aide à garder l\'espace.', TEAL, d.forme(F.RECTANGLE, c.m + 4 * u, y0 - 4 * u, 4 * u, 4 * u, None, TEAL, ep=5, nom='Carreau'))]
        for i, (t, e, co, o) in enumerate(A):
            y = 168 + i * 114; g = [d.carte(956, y, 276, 102, nom=t), d.pastille(968, y + 12, i + 1, 15, co, pt=13), d.texte(1008, y + 10, 216, 32, t, 19, True, co, an='m'), d.texte(972, y + 44, 250, 52, e, 16)]
            d.clic(f'« {t} » est mise en évidence sur l\'agrandissement.' if t[1] == 'a' else f'« {t} » : l\'élément est mis en évidence sur l\'agrandissement.', f'Montrez dans votre cahier : {t[0].lower() + t[1:]}.', e); d.entre(o, 'gauche' if i in (1, 2) else 'bas' if i == 0 else 'fondu', 0, 700); d.entre(g, 'fondu', 400)
        sept_etapes(d, [1])
    D.diapo(cahier, titre='Je connais les lignes de mon cahier', etape=2, minutes=2, activite='Écriture', consigne='Trouve chaque ligne dans ton cahier.')
    for l in 'lit': D.diapo(lambda d: lettre(d, l), titre=f'J\'écris la lettre « {l} »', etape=2, minutes=3, activite='Écriture', consigne='Regarde bien la main, puis dis le geste avec moi.')
    def mot(d):
        u = 72; c = Cahier(d, 48, 168, 790, 456, u, 316, 56); g = Geste(d, composer('lit', c.m + 70, c.ligne(), u, espace=.55), 10, vitesse=95, taille=330); co = composer('lit', c.m + 70, c.ligne(), u, espace=.55); b = c.ligne()
        ec = [d.forme(F.RECTANGLE, co[i][1] + co[i][2] + 1, b - 1.02 * u, co[i + 1][1] - co[i][1] - co[i][2] - 2, 1.02 * u, 'BFE5C8', None, nom=f'Espace {i + 1}', transp=25) for i in range(2)]
        g.poser_main(); bt = d.forme(F.ROUNDED_RECTANGLE, 700, 178, 128, 34, TEAL, None, 'Revoir', 14, True, BLANC, 'd', ray=.5, nom='Bouton : revoir le geste', marge=(18, 0)); d.image('p-revoir', 714, 186, 18, 18, 'Revoir')
        T_ = ['Les lettres sont proches, mais elles ne se touchent pas.', 'L\'espace est le même entre les lettres.', 'Toutes les lettres sont posées sur la ligne.']; K = [[d.carte(862, 176 + i * 140, 370, 124), d.pastille(876, 221 + i * 140, i + 1), d.texte(924, 184 + i * 140, 298, 108, t, 20, an='m')] for i, t in enumerate(T_)]; sept_etapes(d, [2, 3])
        base = d.trace([(co[0][1] - 20, b), (co[-1][1] + co[-1][2] + 20, b)], ORANGE, 6, 'Ligne suivie')
        d.clic('La main écrit le mot entier et lève le stylo entre les lettres.', 'Regardez : quand la main lève-t-elle le stylo ?', 'Entre deux lettres, avant le point du i et avant la barre du t.'); g.jouer(0); r = d.au_clic_sur(bt); g.effacer(0, r); g.jouer(150, ou=r)
        d.clic('Première règle.', T_[0]); d.entre(K[0], 'fondu')
        d.clic('Les espaces se colorent en vert.', T_[1]); d.entre(ec, 'fondu'); d.entre(K[1], 'fondu', 200)
        d.clic('La ligne se colore en orange.', T_[2]); d.entre(base, 'gauche', 0, 700); d.entre(K[2], 'fondu', 300)
    D.diapo(mot, titre='J\'écris un mot : « lit »', etape=2, minutes=2, activite='Écriture', consigne='Observe l\'espace entre les lettres.')
    def groupe(d):
        u = 33; c = Cahier(d, 48, 168, 1184, 456, u, 132 + 33, 90); d1 = composer('un lit', c.m + 40, c.ligne(0), u); d2 = composer('Je pose mes pieds au sol.', c.m + 40, c.ligne(2), u); g1 = Geste(d, d1, 5.5, vitesse=150, taille=280); g2 = Geste(d, d2, 5.5, vitesse=210, taille=280)
        def esp(comp, texte, y, n):
            vus = [i for i, ch in enumerate(texte) if ch == ' ']; k = 0; r = []
            for j, i in enumerate(vus): a = comp[i - j - 1]; b = comp[i - j]; r.append(d.forme(F.OVAL, (a[1] + a[2] + b[1]) / 2 - 11, y - 28, 22, 22, 'BFE5C8', VERT, ep=1, nom=f'Espace {n}.{j + 1}'))
            return r
        e1 = esp(d1, 'un lit', c.ligne(0), 1); e2 = esp(d2, 'Je pose mes pieds au sol.', c.ligne(2), 2); g1.poser_main(); g2.poser_main()
        n1 = d.forme(F.ROUNDED_RECTANGLE, 560, c.ligne(0) - 92, 640, 56, VERTC, VERT, 'Entre deux mots, je laisse la place d\'un petit « o ».', 18, True, VERT, ray=14, nom='Règle de l\'espace'); n2 = d.forme(F.ROUNDED_RECTANGLE, 560, c.ligne(1) - 52, 640, 44, OR, BRUN, 'Une majuscule au début, un point à la fin.', 20, True, BRUN, ray=14, nom='Règle de la phrase'); sept_etapes(d, [2, 3])
        d.clic('La main écrit « un lit ».', 'Regardez l\'espace entre les deux mots.'); g1.jouer(0)
        d.clic('L\'espace entre les mots se colore.', 'Entre deux mots, je laisse la place d\'un petit « o ».'); d.entre(e1, 'zoom'); d.entre(n1, 'fondu', 300)
        d.clic('La main écrit la phrase entière.', 'Où vois-je la majuscule ? Où est le point ?', 'La majuscule est au début, le point à la fin.'); g2.jouer(0, lever=150)
        d.clic('Les espaces et la règle de la phrase apparaissent.', 'Comptons les espaces.', 'Il y a cinq espaces.'); [d.entre(z, 'zoom', 250 * i) for i, z in enumerate(e2)]; d.entre(n2, 'fondu', 1300)
    D.diapo(groupe, titre='J\'écris « un lit », puis une phrase', etape=2, minutes=2, activite='Écriture', consigne='Observe l\'espace entre les mots.')

    # ---------- 4 Ensemble
    def entrainer(d):
        u = 40; c = Cahier(d, 48, 168, 800, 456, u, 124, 70); g = None
        for li, t in enumerate(['l l l i i i t t t', 'lit lit lit']):
            q = composer(t, c.m + 36, c.ligne(li), u, espace=.7, mot=1.35); poser(d, q, '9A8F86', 5, True, 'À repasser')
            for ch, x, l, tr in q: z = tr[0][1][0]; d.forme(F.OVAL, z[0] - 6, z[1] - 6, 12, 12, VERT, BLANC, ep=.75, nom=f'Départ {ch}')
        d.forme(F.ROUNDED_RECTANGLE, c.m + 36, c.ligne(2) - 58, 520, 44, BLANC, 'BFCFCF', 'Ligne 3 : le mot « lit », sans pointillés.', 19, True, GRIS, ray=12, nom='Consigne de la ligne 3')
        air = [d.carte(872, 172, 360, 200), d.image('p-main', 1016, 186, 72, 72, 'Une main'), d.texte(888, 262, 328, 100, 'D\'abord, je trace avec le doigt, en l\'air. Je dis le geste.', 21, True, al='c', an='m')]; fic = [d.carte(872, 172, 360, 200), d.image('p-stylo', 1016, 186, 72, 72, 'Un crayon'), d.texte(888, 262, 328, 100, 'Sur la fiche 3, je repasse, puis j\'écris la ligne 3.', 21, True, al='c', an='m')]; sept_etapes(d, [4, 5])
        d.clic('Les élèves tracent l, i, t avec le doigt, en l\'air, deux fois chacune.', 'Je descends tout droit. Je m\'arrête.'); d.entre(air, 'fondu')
        d.clic('Entraînement sur la fiche 3, exercice 1, pendant deux minutes. Le chronomètre part, la cloche sonne à la fin.', 'Partez du point vert. Prenez votre temps.', 'Les tracés partent du point vert et s\'arrêtent sur la ligne.'); d.sort(air, 'net'); d.entre(fic, 'fondu'); d.chrono(1052, 492, 84, 600, 120, 5, mode='ms', etiq='Fiche 3, exercice 1')
    D.diapo(entrainer, titre='Je m\'entraîne avec les repères', etape=3, minutes=4, activite='Écriture guidée', consigne='Pars du point vert et suis les pointillés.')
    def regle(d):
        R = [('p-oeil', 'Je regarde', 'Le stylo est posé.'), ('p-cerveau', 'Je mémorise', 'Le chrono tourne, puis le mot disparaît.'), ('p-stylo', 'J\'écris', 'J\'écris jusqu\'à la cloche.'), ('p-coche', 'Je corrige', 'Je compare et je corrige en vert.')]
        for i, (p, t, e) in enumerate(R):
            x = 48 + i * 300; g = [d.carte(x, 200, 284, 330), d.forme(F.OVAL, x + 82, 224, 120, 120, OR, BRUN, nom='Disque'), d.image(p, x + 112, 254, 60, 60, t), d.texte(x + 10, 362, 264, 44, [[(f'{i + 1}. {t}', {})]], 25, True, BRUN, 'c', 'm'), d.texte(x + 16, 412, 252, 100, e, 20, al='c')]
            d.clic(f'Règle {i + 1}.', f'{t}. {e}'); d.entre(g, 'fondu')
            if i < 3: d.entre(d.forme(F.RIGHT_ARROW, x + 285, 350, 14, 26, ORF, None, nom='Flèche'), 'fondu', 300)
    D.diapo(regle, titre='La dictée des yeux : comment ça marche ?', etape=3, minutes=1, activite='Dictée visuelle', consigne='Écoute les quatre règles.')
    NOMS = ['une syllabe', '« un lit »', '« la date »', '« le dos »', 'une phrase']
    for i, it in enumerate(DICTEE):
        it = {**it, 'phrase': riche(it['phrase'])}; D.diapo(lambda d: dictee(d, it), titre=f'Dictée {i + 1} sur 5 : {NOMS[i] if i in (0, 4) else "un mot"}', etape=3, minutes=1 if i == 0 else 2, activite='Dictée visuelle', consigne='Regarde, mémorise, écris, puis corrige.')
    def texte(d):
        d.carte(48, 166, 860, 462); sur, n = suivi(d, TXT, 78, 186, 790, 26, 62); d.image('bureau', 936, 200, 290, 300, 'Lila écrit, assise à son bureau'); d.etiquette(1016, 520, 'Lila', TEAL)
        d.clic('Lecture magistrale, livre fermé. Les élèves suivent des yeux.', 'Je lis, vous écoutez.'); d.entre(sur[0], 'gauche', 0, 800)
        for i in range(1, len(TXT)): d.clic(f'La phrase {i + 1} se surligne. Un groupe d\'élèves la lit.', '' if i > 1 else 'À vous, phrase par phrase.', TXT[i]); d.sort(sur[i - 1], 'fondu', 0, 200); d.entre(sur[i], 'gauche', 100, 900)
    D.diapo(texte, titre='Lila apprend à bien écrire', etape=3, minutes=4, activite='Lecture du texte', consigne='Suis la phrase en couleur et lis-la.')
    def vf(d):
        for i, (p, v, ok, aide) in enumerate(VF):
            y = 172 + i * 154; d.carte(48, y, 1184, 142); d.pastille(62, y + 22, i + 1); d.texte(112, y + 8, 720, 62, p, 27, True, an='m')
            bv = d.forme(F.ROUNDED_RECTANGLE, 860, y + 14, 160, 52, BLEUC, BLEU, 'Vrai', 22, True, BLEU, ray=14, nom=f'Vrai {i + 1}'); bf = d.forme(F.ROUNDED_RECTANGLE, 1046, y + 14, 160, 52, BLEUC, BLEU, 'Faux', 22, True, BLEU, ray=14, nom=f'Faux {i + 1}'); bon, mau = (bv, bf) if v else (bf, bv); bx = 860 if v else 1046; mx = 1046 if v else 860
            R = [d.forme(F.ROUNDED_RECTANGLE, bx, y + 14, 160, 52, VERT, None, 'Vrai' if v else 'Faux', 22, True, BLANC, ray=14, nom=f'Bonne réponse {i + 1}'), d.image('p-cocheb', bx + 12, y + 28, 24, 24, 'Coche'), d.forme(F.ROUNDED_RECTANGLE, 112, y + 78, 1094, 52, VERTC, VERT, ok, 21, True, VERT, ray=12, nom=f'Explication {i + 1}')]
            M = [d.forme(F.ROUNDED_RECTANGLE, mx, y + 14, 160, 52, ROUGE, None, 'Faux' if v else 'Vrai', 22, True, BLANC, ray=14, nom=f'Mauvaise réponse {i + 1}'), d.forme(F.ROUNDED_RECTANGLE, 112, y + 78, 1094, 52, 'FFF3C4', ORF, 'Pas encore. ' + aide, 21, True, '7A5A00', ray=12, nom=f'Aide {i + 1}')]
            e = d.au_clic_sur(mau); d.entre(M, 'fondu', 0, 300, ou=e); d.sort(M, 'fondu', 4000, 300, ou=e); e = d.au_clic_sur(bon); d.entre(R, 'fondu', 0, 300, ou=e)
            d.clic(f'La réponse {i + 1} et sa preuve apparaissent. Avant ce clic, l\'enseignant peut cliquer sur la réponse choisie par les élèves.', 'Vrai ou faux ? Prouvez avec le texte.', ('Vrai. ' if v else 'Faux. ') + ok); d.entre(R, 'fondu')
    D.diapo(vf, titre='Vrai ou faux ?', etape=3, minutes=2, activite='Compréhension guidée', consigne='Lève la carte V ou F, puis explique avec le texte.')

    # ---------- 5 Seul
    def seul(d):
        N = [('2A', 'Avec aide', 'Je complète avec la liste de mots.', 'lila', TEAL), ('2B', 'Commun', 'Je complète, puis je réponds à trois questions.', 'amine', BRUN), ('2C', 'Défi', 'Je remets en ordre et je prouve mes réponses.', 'salma', ORANGE)]
        for i, (f, t, e, im, co) in enumerate(N): x = 48 + i * 292; d.carte(x, 170, 276, 330); d.image(im, x + 78, 182, 120, 120, t); d.etiquette(x + 24, 314, f'Fiche {f} · {t}', co, pt=16, h=32); d.texte(x + 16, 356, 244, 130, e, 21, al='c', an='m')
        d.forme(F.ROUNDED_RECTANGLE, 48, 520, 860, 100, VERTC, VERT, 'Quand j\'ai fini : je relis, je colorie mon visage sur la fiche, puis je fais la production « deux conseils ».', 21, True, VERT, ray=16, nom='Quand j\'ai fini')
        d.clic('Le chronomètre de 11 minutes part. L\'enseignant reste avec le groupe 2A. La cloche sonne à la fin.', 'Lisez la consigne. Travaillez seuls. Levez la main si besoin.', 'Voir le corrigé des fiches 2A, 2B et 2C.'); d.chrono(1070, 330, 120, 0, 660, 60, mode='m', etiq='Travail seul')
    D.diapo(seul, titre='Je travaille seul', etape=4, minutes=11, activite='Exercices différenciés', consigne='Prends ta fiche 2 et travaille en silence.')
    def sansmodele(d):
        u = 40; c = Cahier(d, 48, 168, 800, 456, u, 124, 70); m = poser(d, composer('un lit', c.m + 36, c.ligne(0), u), ENCRE, 5.5, nom='Modèle'); et = d.etiquette(560, 176, 'Le modèle', BRUN); q = d.forme(F.ROUNDED_RECTANGLE, c.m + 36, c.ligne(1) - 20, 600, 84, BLANC, 'BFCFCF', ['À toi, sur la fiche 3 :', '1. un lit     2. la date     3. le dos'], 18, True, GRIS, ray=12, nom='Consigne des trois lignes')
        k = [d.carte(872, 172, 360, 200), d.image('samir', 892, 196, 120, 130, 'Samir écrit'), d.texte(1020, 184, 200, 176, 'Je regarde le modèle. Il disparaît. J\'écris.', 21, True, an='m')]; sept_etapes(d, [6])
        d.clic('Le modèle disparaît. Les élèves écrivent sur la fiche 3, exercice 2, pendant deux minutes. La cloche sonne.', 'Sans modèle maintenant. Pensez aux trois règles.', 'un lit, la date, le dos'); d.sort(m + [et], 'fondu', 0, 800); d.chrono(1052, 492, 84, 900, 120, 5, mode='ms', etiq='Fiche 3, exercice 2')
    D.diapo(sansmodele, titre='J\'écris sans modèle', etape=4, minutes=3, activite='Écriture autonome', consigne='Écris trois mots sans regarder le modèle.')
    def comparer(d):
        u = 52; c = Cahier(d, 48, 168, 760, 456, u, 164, 70); poser(d, composer('un lit', c.m + 36, c.ligne(0), u), ENCRE, 6.5, nom='Modèle'); d.etiquette(470, 180, 'Le modèle', BRUN); b = c.ligne(1)
        d.etiquette(130, 386, 'Le travail d\'un élève', GRIS); x = c.m + 36; tr = composer('un', x, b, u); tr2 = [(a, px, l, t) for a, px, l, t in composer('l', fin_x(tr) + 24, b - 20, u)]; tr3 = [(a, px, l, t[:1]) for a, px, l, t in composer('i', fin_x(tr2) + 26, b, u)]; tr4 = composer('t', fin_x(tr3) + 22, b, u); el = poser(d, tr + tr2 + tr3 + tr4, BLEU, 6.5, nom='Élève')
        P = [('L\'espace entre les mots est trop petit.', (fin_x(tr) - 2, b - 1.1 * u, 26, 1.0 * u)), ('Le l ne touche pas la ligne.', (tr2[0][1] - 13, b - 34, 34, 44)), ('Le i n\'a pas son point.', (tr3[0][1] - 17, b - 1.75 * u, 36, 36))]
        ok = Geste(d, composer('un lit', c.m + 390, b, u), 6.5, coul=VERT, vitesse=170, taille=270, nom='Correction'); sept_etapes(d, [7])
        for i, (t, (a, y, w, h)) in enumerate(P):
            r = d.forme(F.OVAL, a, y, w, h, None, ROUGE, ep=3, nom=f'Repère {i + 1}'); g = [d.carte(832, 172 + i * 112, 400, 98), d.pastille(846, 204 + i * 112, i + 1, 17, ROUGE), d.texte(894, 176 + i * 112, 326, 90, t, 21, True, an='m')]; d.clic(f'L\'erreur {i + 1} est entourée.', 'Que faut-il corriger ?', t); d.entre(r, 'zoom'); d.entre(g, 'fondu', 900)
        ok.poser_main(); j = d.forme(F.ROUNDED_RECTANGLE, 832, 516, 400, 104, VERTC, VERT, 'Je compare mon travail avec le modèle et je corrige en vert.', 19, True, VERT, ray=14, nom='À toi')
        d.clic('La main réécrit correctement. Puis chaque élève corrige sa fiche 3 en vert.', 'À vous : comparez, entourez, corrigez.', 'un lit, la date, le dos : espace, lettres sur la ligne, points.'); ok.jouer(0); d.entre(j, 'fondu', 1200)
    D.diapo(comparer, titre='Je compare et je corrige', etape=4, minutes=2, activite='Autocorrection', consigne='Trouve les trois erreurs, puis vérifie ta fiche.')
    for a in (0, 2):
        def qs(d):
            d.carte(48, 166, 600, 462); sur, _ = suivi(d, TXT, 68, 184, 556, 21, 50, 'BFE5C8')
            for i in (a, a + 1):
                q, r, p = QR[i]; y = 166 + (i - a) * 236; d.carte(672, y, 560, 222); d.pastille(686, y + 18, i + 1); d.texte(736, y + 6, 484, 76, q, 22, True, an='m'); rp = d.forme(F.ROUNDED_RECTANGLE, 690, y + 92, 524, 110, VERTC, VERT, r, 24, True, VERT, ray=14, nom=f'Réponse {i + 1}', marge=(18, 6)); vide = d.texte(690, y + 92, 524, 110, 'Où est la preuve dans le texte ?', 20, False, GRIS, 'c', 'm', nom='Question d\'aide')
                d.clic(f'La preuve de la question {i + 1} se surligne dans le texte.', q, f'« {TXT[p]} »'); d.entre(sur[p], 'gauche', 0, 900)
                d.clic('La réponse apparaît. Les élèves corrigent en vert.', 'Qui a trouvé autre chose ?', r); d.sort(vide, 'net'); d.entre(rp, 'fondu')
            for p, z in sur.items():
                if p not in (QR[a][2], QR[a + 1][2]): [s._element.getparent().remove(s._element) for s in z]
        D.diapo(qs, titre='Je corrige mes réponses' + (' (suite)' if a else ''), etape=4, minutes=2, activite='Correction de la fiche 2', consigne='Montre la phrase du texte qui donne la réponse.')

    # ---------- 6 Je réutilise
    def dialogue(d):
        d.image('amine_pense', 56, 190, 190, 200, 'Amine cherche son stylo'); d.etiquette(112, 396, 'Amine', TEAL); d.image('lila_parle', 1034, 190, 190, 200, 'Lila répond'); d.etiquette(1096, 396, 'Lila', ORANGE)
        B = [d.bulle(280, 176, 640, 92, [riche('**Peux-tu me prêter** ton stylo, **s\'il te plaît** ?')], (250, 260), 23, TEAL), d.bulle(560, 290, 440, 78, [riche('Oui, **le voici**.', ORANGE)], (1030, 300), 25, ORANGE), d.bulle(280, 392, 640, 92, [riche('**Merci !** Je te le rends après la dictée.')], (250, 350), 25, TEAL)]
        P = [('Demander', 'Peux-tu…, s\'il te plaît ?'), ('Accepter', 'Oui, le voici.'), ('Remercier', 'Merci !')]; pol = [[d.carte(48 + i * 398, 508, 388, 116, BLANC), d.etiquette(64 + i * 398, 520, t, [TEAL, ORANGE, VERT][i], pt=15), d.texte(68 + i * 398, 558, 350, 56, e, 23, True, an='m')] for i, (t, e) in enumerate(P)]
        for i, b in enumerate(B): d.clic(f'La réplique {i + 1} apparaît.', ['Que demande Amine ?', 'Que répond Lila ?', 'Que dit Amine à la fin ?'][i], ['Peux-tu me prêter ton stylo, s\'il te plaît ?', 'Oui, le voici.', 'Merci ! Je te le rends après la dictée.'][i]); d.entre(b, 'gauche' if i != 1 else 'droite', 0, 700)
        d.clic('Les trois formules utiles restent affichées pour le jeu à deux.', 'Répétez, puis jouez le dialogue à deux.'); [d.entre(g, 'fondu', 300 * i) for i, g in enumerate(pol)]
    D.diapo(dialogue, titre='Je demande poliment', etape=5, minutes=4, activite='Dialogue', consigne='Écoute, répète, puis joue avec ton voisin.')
    def jeu(d):
        d.image('dialogue', 60, 180, 420, 300, 'Deux élèves échangent un stylo'); b = d.carte(510, 172, 460, 190); d.texte(530, 184, 420, 166, ['Tu as oublié ton stylo.', 'Demande-le poliment à ton voisin.'], 25, True, an='m')
        K = ['Je regarde mon camarade.', 'Je dis « s\'il te plaît » et « merci ».', 'Je parle assez fort.']; g = [[d.forme(F.ROUNDED_RECTANGLE, 510, 380 + i * 62, 460, 52, BLANC, VERT, k, 16, al='g', ray=12, nom=f'Critère {i + 1}', marge=(52, 2)), d.forme(F.RECTANGLE, 524, 394 + i * 62, 24, 24, BLANC, VERT, nom='Case')] for i, k in enumerate(K)]
        d.clic('Les critères de réussite apparaissent.', 'Pour réussir, pensez à trois choses.', ' '.join(K)); [d.entre(z, 'fondu', 300 * i) for i, z in enumerate(g)]
        d.clic('Préparation à deux pendant trois minutes. La cloche annonce le passage devant la classe.', 'Préparez la scène, puis changez de rôle.', 'Exemple : « Peux-tu me prêter ton stylo, s\'il te plaît ? — Oui, le voici. — Merci ! »'); d.chrono(1112, 300, 92, 0, 180, 10, mode='ms', etiq='Préparation à deux')
        c = [d.image('p-coche', 526 , 396 + i * 62, 20, 20, 'Critère réussi') for i in range(3)]; d.clic('Après chaque passage, les élèves cochent les critères.', 'Qu\'est-ce qui était réussi ?', 'Les trois critères sont respectés.'); [d.entre(z, 'zoom', 400 * i) for i, z in enumerate(c)]
    D.diapo(jeu, titre='À toi de jouer !', etape=5, minutes=6, activite='Jeu à deux', consigne='Prépare la scène avec ton voisin, puis joue-la.')

    # ---------- 7 Bilan
    def retiens(d):
        R = [('main', 'Je tiens mon stylo avec', 'trois doigts', 'Une main tient un stylo'), ('feuille', 'Mes lettres se posent sur', 'la ligne', 'Une feuille'), ('stylo', 'Entre deux mots, je laisse', 'un espace', 'Un stylo')]
        d.image('maitre', 56, 190, 230, 250, 'Le maître'); d.etiquette(124, 446, 'Le maître', BRUN)
        for i, (im, t, m, alt) in enumerate(R):
            y = 172 + i * 152; d.carte(330, y, 902, 138); d.pastille(346, y + 51, i + 1, 18); d.texte(406, y, 480, 138, t, 27, an='m'); tr = d.forme(F.ROUNDED_RECTANGLE, 900, y + 34, 300, 70, 'F6EFE6', 'CDBBAE', '?', 28, True, GRIS, ray=14, tirets=True, nom=f'Trou {i + 1}'); r = d.forme(F.ROUNDED_RECTANGLE, 900, y + 34, 300, 70, VERTC, VERT, m, 28, True, VERT, ray=14, nom=f'Mot {i + 1}')
            d.clic(f'Le mot manquant {i + 1} apparaît après la réponse des élèves.', 'Qui complète ?', f'{t} {m}.'); d.sort(tr, 'net'); d.entre(r, 'zoom', 0, 500)
    D.diapo(retiens, titre='Je retiens', etape=6, minutes=3, activite='Synthèse', consigne='Complète chaque phrase à voix haute.')
    def billet(d):
        Q = [('Écris les trois mots dictés.', 'un lit, la date, le dos'), ('Où sont les deux pieds de Lila ?', 'Ils touchent le sol.')]
        for i, (q, r) in enumerate(Q):
            y = 172 + i * 228; d.carte(48, y, 860, 214); d.pastille(64, y + 22, i + 1); d.texte(116, y + 8, 770, 62, q, 26, True, an='m'); d.ligne(116, y + 180, 880, y + 180, 'CDBBAE', 1.5, True)
        d.clic('Les élèves font la fiche 4, seuls, pendant quatre minutes. L\'enseignant dicte les trois mots au début.', 'C\'est votre billet de sortie. Travaillez seuls.', 'un lit, la date, le dos. Ils touchent le sol.'); d.chrono(1072, 300, 100, 0, 240, 10, mode='ms', etiq='Fiche 4')
        for i, (q, r) in enumerate(Q): y = 172 + i * 228; g = d.forme(F.ROUNDED_RECTANGLE, 116, y + 88, 770, 78, VERTC, VERT, r, 27, True, VERT, ray=14, nom=f'Correction {i + 1}'); d.clic(f'La correction {i + 1} apparaît.', '', r); d.entre(g, 'gauche', 0, 700)
        s = d.forme(F.ROUNDED_RECTANGLE, 930, 480, 302, 134, OR, BRUN, 'Objectif atteint : les deux réponses sont justes.', 21, True, BRUN, ray=16, nom='Seuil'); d.clic('Le seuil de réussite apparaît.', 'Comptez vos réussites.', 'Deux réussites sur deux.'); d.entre(s, 'fondu')
    D.diapo(billet, titre='Mon billet de sortie', etape=6, minutes=6, activite='Évaluation', consigne='Prends la fiche 4 et réponds seul.')
    def bravo(d):
        d.image('lila', 80, 200, 210, 220, 'Lila'); d.image('amine', 320, 200, 210, 220, 'Amine'); d.image('samir', 750, 200, 210, 220, 'Samir'); d.image('salma', 990, 200, 210, 220, 'Salma'); e = d.image('etoile', 550, 200, 180, 180, 'Une étoile'); d.insiste(e, 0, 900, 2, 115)
        for i, (t, c, f) in enumerate([('J\'ai réussi', VERT, VERTC), ('J\'ai presque réussi', '8A6400', 'FFF3C4'), ('J\'ai besoin d\'aide', ROUGE, ROUGEC)]): d.forme(F.ROUNDED_RECTANGLE, 48 + i * 398, 460, 388, 70, f, c, t, 24, True, c, ray=16, nom=f'Choix {i + 1}')
        d.forme(F.ROUNDED_RECTANGLE, 48, 550, 1184, 70, BLANC, 'E3D3C3', 'À la maison : lis la fiche 1 à quelqu\'un de ta famille.', 24, True, BRUN, ray=16, nom='À la maison'); d.clics[0].update(fais='L\'étoile bouge deux fois. Chaque élève montre où il en est.', dis='Montrez avec un, deux ou trois doigts.', rep='Les élèves « besoin d\'aide » feront la fiche 5 au prochain rituel.')
    D.diapo(bravo, titre='Bravo !', etape=6, minutes=1, activite='Autoévaluation', consigne='Dis où tu en es.')
    return D

if __name__ == '__main__':
    out = sys.argv[1]
    D = construire(); D.sauver(out + '/FR 01.pptx')
    for i, m in enumerate(DUREES): t = sum(d.minutes or 0 for d in D.diapos if d.etape == i); assert t == m, (ETAPES[i], t, m)
    json.dump(D.guide, open(out + '/guide.json', 'w'), ensure_ascii=False, indent=1); print('diapositives', len(D.diapos), 'clics', sum(len(d.clics) - 1 for d in D.diapos), 'durée', sum(d.minutes or 0 for d in D.diapos))
    if len(sys.argv) > 2: construire(True).sauver(out + '/etats.pptx')
