"""Fiches de la séance pilote FR 01 : élève (A4, noir et blanc) et corrigé tiré de la même page, réponses comprises."""
import sys, json
from feuille import *; from fr01 import MOTS, DESS, PHRASES, TXT, QR, VF
CODE = 'FR 01'; LISTE = [('Je pose mes ', 'pieds', ' au sol.'), ('La ', 'feuille', ' est un peu penchée.'), ('Je tiens mon stylo avec trois ', 'doigts', '.'), ('Mes ', 'lettres', ' se posent sur la ligne.')]
DESORDRE = [('pieds / pose / Je / mes / sol. / au', PHRASES[0]), ('peu / La / est / feuille / un / penchée.', PHRASES[1]), ('doigts. / avec / tiens / mon / trois / Je / stylo', PHRASES[2])]
VIDE = '……………………………'

def reglure(L, x, y, w, n, nom, rep=None, c=False):
    f, ww, h = bande(f'{nom}', w, n, marge=None, haut=6, bas=2); L.image(f, x, y, w=w, alt='Lignes du cahier')
    if rep and c:
        for i, r in enumerate(rep if isinstance(rep, list) else [rep]): L.ecrit(x + 2, y + 6 + i * 8 - 7.1, w - 4, r, 12.5)
    return y + h
def guide(L, qui, t, y=37, h=17): L.image(qui, 12, y, 21, h + 3, 'Personnage'); L.bulle(38, y + 1, 160, h - 1, t, (33.5, y + 10), pt=12)

def f1(L, c):
    L.page(); L.entete(CODE, 1, 'Je lis à la maison', 'p-livre', '10 min', 'À la maison, trois jours de suite'); guide(L, 'lila_parle', 'Je lis à voix haute à quelqu\'un de ma famille. Je ne me presse pas.')
    L.exo(60, 1, 'Lis les mots.', 'p-oeil')
    for i, m in enumerate(MOTS):
        x, y = 12 + (i % 4) * 47, 70 + (i // 4) * 28; L.boite(x, y, 45, 26, r=3)
        if DESS[i]: L.image(DESS[i], x + 12, y + 2, 21, 14, m)
        elif m == 'la date': L.boite(x + 10, y + 5, 25, 9, '29 / 12 / 2026', r=2, pt=8, al='c', marge=(0, 0))
        else: L.image('p-stylo', x + 16, y + 3, 13, 13, m)
        L.forme('rect', x, y + 16, 45, 9, None, None, m, 14, True, al='c', marge=(0, 0), nom='Mot')
    L.exo(128, 2, 'Lis les phrases sans t\'arrêter entre les mots.', 'p-bulle')
    for i, p in enumerate(PHRASES): L.boite(12 + (i % 2) * 94, 138 + (i // 2) * 13, 92, 11, p, r=5, pt=12)
    L.exo(166, 3, 'Lis le texte. Respire à la fin de chaque phrase.', 'p-livre'); L.boite(12, 176, 140, 57, [[('Lila apprend à bien écrire', {'gras': True, 'pt': 13})], *[' '.join(TXT)[0:0] + t for t in [TXT[0] + ' ' + TXT[1] + ' ' + TXT[2], TXT[3], TXT[4] + ' ' + TXT[5]]]], r=4, pt=12.5, interl=1.25, marge=(5, 2)); L.image('bureau', 156, 182, 42, 44, 'Lila écrit à son bureau')
    L.exo(236, 4, 'Note ta lecture.', 'p-chrono')
    for j, (t, w) in enumerate([('Jour', 26), ('Je lis en… minutes', 50), ('Mots à relire', 64), ('Signature d\'un parent', 46)]):
        x = 12 + sum([26, 50, 64, 46][:j]); L.forme('rect', x, 246, w, 7, G3, NOIR, t, 10, True, al='c', marge=(1, 0), nom='Titre')
        for i in range(3): L.forme('rect', x, 253 + i * 8, w, 8, BL, NOIR, f'{i + 1}' if j == 0 else '', 11, True, al='c', marge=(0, 0), nom='Case')
    L.pied_('FR 01 · fiche 1')

def f2a(L, c):
    L.page(); L.entete(CODE, '2A', 'Je comprends, avec aide', 'p-main', '9 min', 'Pendant le travail seul, avec l\'enseignant'); guide(L, 'lila', 'Je relis la phrase entière quand j\'ai écrit le mot.')
    L.exo(60, 1, 'Complète avec les mots de la boîte.', 'p-stylo'); L.boite(22, 70, 166, 12, None, r=5, fill=G3, ep=1.25)
    for i, m in enumerate(['feuille', 'lettres', 'doigts', 'pieds']): L.boite(28 + i * 40, 72, 34, 8, m, r=4, pt=13, gras=True, al='c', marge=(0, 0), nom='Mot de la boîte')
    for i, (a, m, b) in enumerate(LISTE):
        y = 86 + i * 12; L.forme('rect', 14, y, 184, 10, None, None, [[(a, {}), (m if c else VIDE, {'gras': c, 'ital': c}), (b, {})]], 14, nom=f'Phrase {i + 1}', marge=(1, 0))
    L.exo(138, 2, 'Vrai ou faux ? Coche la bonne case.', 'p-coche'); vf(L, 148, c)
    L.exo(188, 3, QR[0][0], 'p-loupe'); L.bulle(42, 198, 110, 11, [[('Aide : ', {'gras': True}), ('cherche la phrase qui commence par « D\'abord ».', {})]], (32, 204), pt=11); L.image('salma', 14, 197, 16, 18, 'Salma'); y = reglure(L, 14, 215, 184, 2, 'r2a', ['Elle s\'assoit le dos droit.'], c)
    L.exo(236, 4, 'Lis, cache la phrase, puis écris-la.', 'p-cerveau'); L.boite(22, 246, 120, 9, PHRASES[0], r=4, pt=13, fill=G3, trait=None); reglure(L, 14, 258, 184, 2, 'r2b', [PHRASES[0]], c); L.pied_('FR 01 · fiche 2A')
def vf(L, y, c):
    for i, (p, v, ok, aide) in enumerate(VF):
        L.boite(12, y + i * 13, 186, 11, None, r=4); L.forme('rect', 16, y + i * 13, 120, 11, None, None, p, 13, marge=(0, 0), nom='Phrase')
        for k, (t, x) in enumerate([('vrai', 142), ('faux', 170)]): bon = c and (v == (k == 0)); L.forme('rect', x, y + i * 13 + 3, 5, 5, NOIR if bon else BL, NOIR, nom='Case ' + t); L.forme('rect', x + 7, y + i * 13, 18, 11, None, None, t, 12, bon, marge=(0, 0), nom=t)
def f2b(L, c):
    L.page(); L.entete(CODE, '2B', 'Je comprends', 'p-livre', '9 min', 'Pendant le travail seul'); guide(L, 'amine', 'Je cherche la réponse dans le texte de la fiche 1.')
    L.exo(60, 1, 'Complète. La première lettre est donnée.', 'p-stylo')
    for i, (a, m, b) in enumerate(LISTE): L.forme('rect', 14, 71 + i * 12, 184, 10, None, None, [[(a, {}), (m if c else m[0] + VIDE, {'gras': c, 'ital': c}), (b, {})]], 14, nom=f'Phrase {i + 1}', marge=(1, 0))
    L.exo(122, 2, 'Réponds par une phrase.', 'p-loupe')
    REP = ['Elle s\'assoit le dos droit.', 'Ils touchent le sol.', 'Elle forme chaque lettre lentement.']
    for i in range(3): y = 132 + i * 28; L.pastille(14, y + 1, 'abc'[i], 7, False); L.forme('rect', 24, y, 170, 9, None, None, QR[i][0], 13, marge=(0, 0), nom='Question'); reglure(L, 14, y + 9, 184, 2, 'r2a', [REP[i]], c)
    prod(L, 218, 3, 'Écris deux conseils pour bien écrire. Commence par « Je ».', c, 4); L.pied_('FR 01 · fiche 2B')
def prod(L, y, n, t, c, nb):
    L.exo(y, n, t, 'p-ampoule'); reglure(L, 14, y + 11, 128, nb, f'rp{nb}', ['Je pose mes pieds au sol.', 'Je tiens mon stylo avec trois doigts.', 'Je penche un peu ma feuille.', 'Je relis ma phrase.'][:max(2, nb - 2)] if nb < 6 else None, c)
    L.boite(146, y + 11, 52, 30, [[('Je vérifie', {'gras': True})], '☐ une majuscule', '☐ un point', '☐ un espace entre les mots'], r=4, pt=10, fill=G3, marge=(3, 1), interl=1.15)
def f2c(L, c):
    L.page(); L.entete(CODE, '2C', 'Je comprends, défi', 'p-etoile', '9 min', 'Pendant le travail seul'); guide(L, 'salma', 'Je prouve ma réponse avec une phrase du texte de la fiche 1.')
    L.exo(60, 1, 'Remets les mots en ordre et écris la phrase.', 'p-ciseaux')
    for i, (m, r) in enumerate(DESORDRE):
        y = 70 + i * 26; x = 14
        for q in m.split(' / '): w = larg(q, 13, True) + 7; L.boite(x, y, w, 9, q, r=2.5, pt=13, gras=True, al='c', marge=(0, 0), tirets=True, nom='Étiquette'); x += w + 3
        reglure(L, 14, y + 10, 184, 2, 'r2a', [r], c)
    L.exo(150, 2, 'Réponds, puis recopie la preuve.', 'p-loupe')
    for i, (q, r, p) in enumerate(QR[2:]): y = 160 + i * 30; L.pastille(14, y + 1, 'ab'[i], 7, False); L.forme('rect', 24, y, 170, 9, None, None, q, 13, marge=(0, 0), nom='Question'); reglure(L, 14, y + 9, 184, 2, 'r2a', [['Elle forme chaque lettre lentement.', 'Elle vérifie que tout le monde peut la lire.'][i], ['« Ensuite, elle forme chaque lettre lentement. »', '« À la fin, elle relit : tout le monde peut lire sa phrase ! »'][i]], c)
    prod(L, 222, 3, 'Écris trois ou quatre conseils pour bien écrire. Commence par « Je ».', c, 5); L.pied_('FR 01 · fiche 2C')
def f3(L, c):
    L.page(); L.entete(CODE, 3, 'J\'écris', 'p-stylo', '4 + 3 min', 'Exercice 1 : ensemble. Exercice 2 : seul.')
    for i, (im, t) in enumerate([('bureau', 'Pieds au sol'), ('dos', 'Dos droit'), ('feuille', 'Feuille penchée'), ('main', 'Trois doigts')]): x = 12 + i * 47; L.boite(x, 37, 45, 24, r=3); L.image(im, x + 2, 39, 18, 20, t); L.forme('rect', x + 20, 39, 24, 20, None, None, t, 11, True, marge=(0, 0), nom=t)
    L.exo(64, 1, 'Pars du point blanc, repasse, puis écris la ligne 3 seul.', 'p-main'); f, w, h = bande('f3a' + ('c' if c else 'v'), 186, 3, [(0, 5, 'l l l i i i t t t', 'point'), (1, 5, 'lit lit lit', 'point'), (2, 5, 'lit', 'plein')] + ([(2, 40, 'lit lit', 'eleve')] if c else []), haut=14, bas=8, e=2); L.image(f, 12, 74, w=w, alt='Lignes du cahier avec l, i, t et le mot lit à repasser')
    y = 74 + h + 3; L.exo(y, 2, 'Le modèle est caché : écris « un lit », « la date », « le dos ».', 'p-cerveau')
    f2, w, h = bande('f3b' + ('c' if c else 'v'), 186, 6, [(0, 4, 'un lit', 'eleve'), (2, 4, 'la date', 'eleve'), (4, 4, 'le dos', 'eleve')] if c else [], haut=8, bas=4); L.image(f2, 12, y + 10, w=w, alt='Lignes du cahier vides'); y += 10 + h + 3
    L.boite(12, y, 186, 11, [[('Je vérifie en vert :  ', {'gras': True}), ('☐ mes lettres touchent la ligne    ☐ le i a son point    ☐ il y a un espace entre les mots', {})]], r=5, pt=10.5, fill=G3); y += 14
    L.exo(y, 3, 'Tu as fini ? Copie la phrase.', 'p-etoile'); f, w, h = bande('f3c' + ('c' if c else 'v'), 186, 5, [(1, 4, PHRASES[0], 'plein')] + ([(3, 4, PHRASES[0], 'eleve')] if c else []), haut=4, bas=4); L.image(f, 12, y + 10, w=w, alt='Phrase modèle et lignes'); print('f3 bas', y + 10 + h); L.pied_('FR 01 · fiche 3')
def f4(L, c):
    L.page()
    for k in (0, 1):
        o = k * 141; L.boite(12, 9 + o, 186, 15, r=5, ep=1.5); L.forme('ellipse', 15, 10.5 + o, 12, 12, NOIR, None, '4', 16, True, BL, 'c', marge=(0, 0), nom='Numéro'); L.forme('rect', 31, 9.5 + o, 104, 14, None, None, 'Mon billet de sortie', 17, True, marge=(0, 0), nom='Titre'); L.image('p-porte', 138, 11 + o, 11, 11, 'Porte'); L.boite(153, 11 + o, 42, 11, [[('FR 01', {'gras': True}), (' · 4 min', {})]], fill=G3, trait=None, al='c', r=5)
        L.forme('rect', 12, 25 + o, 186, 8, None, None, 'Prénom et nom : ………………………………………………………………      Date : …… / …… / …………', 11, marge=(1, 0), nom='Nom et date')
        L.exo(35 + o, 1, 'Écris les trois mots que tu entends.', 'p-oreille')
        f, w, h = bande('f4' + ('c' if c else 'v'), 128, 6, [(0, 2, 'un lit', 'eleve'), (2, 2, 'la date', 'eleve'), (4, 2, 'le dos', 'eleve')] if c else [], marge=14, haut=8, bas=4); L.image(f, 14, 45 + o, w=w, alt='Lignes du cahier'); L.image('samir', 152, 50 + o, 40, 42, 'Samir écrit')
        y = 45 + h + 3 + o; L.exo(y, 2, 'Où sont les deux pieds de Lila ? Réponds par une phrase.', 'p-loupe'); reglure(L, 14, y + 10, 184, 2, 'r2a', ['Ils touchent le sol.'], c)
        y += 28; L.forme('rect', 12, y, 186, 8, None, None, 'Je colorie :', 11, marge=(1, 0), nom='Autoévaluation')
        for i, (t, v) in enumerate([('J\'ai réussi', 4653), ('J\'ai presque réussi', 0), ('J\'ai besoin d\'aide', -4653)]): L.forme('smileyFace', 38 + i * 54, y, 8, 8, BL, NOIR, adj={'adj': v}, nom='Visage'); L.forme('rect', 48 + i * 54, y, 42, 8, None, None, t, 11, marge=(0, 0), nom=t)
        if k == 0: L.trait(8, 145, 198, 145, .75, True, G1); L.image('p-ciseaux', 10, 141.5, 7, 7, 'Ciseaux')
def f5(L, c):
    L.page(); L.entete(CODE, 5, 'Je reprends pas à pas', 'p-duo', '10 min', 'Au rituel de la séance suivante, avec l\'enseignant'); guide(L, 'samir', 'Je lis chaque mot trois fois. Je colorie un rond à chaque lecture.')
    L.exo(60, 1, 'Lis et colorie.', 'p-oeil')
    for i, m in enumerate(MOTS[:6]):
        x, y = 12 + (i % 2) * 94, 70 + (i // 2) * 15; L.boite(x, y, 92, 13, None, r=4); L.forme('rect', x + 4, y, 50, 13, None, None, m, 16, True, marge=(0, 0), nom='Mot'); [L.forme('ellipse', x + 58 + k * 11, y + 2.5, 8, 8, BL, NOIR, nom='Rond') for k in range(3)]
    L.exo(118, 2, 'Trace avec le doigt, puis avec le crayon.', 'p-main'); f, w, h = bande('f5a', 186, 2, [(0, 5, 'l l i i t t', 'point'), (1, 5, 'un lit un lit', 'point')], haut=14, bas=8, e=2); L.image(f, 12, 128, w=w, alt='Lettres à repasser')
    y = 128 + h + 4; L.exo(y, 3, 'Lis la phrase, groupe par groupe.', 'p-bulle'); x = 14
    for g in ['D\'abord,', 'elle s\'assoit', 'le dos droit.']: w = larg(g, 16, True) + 12; L.boite(x, y + 11, w, 13, g, r=6, pt=16, gras=True, al='c', marge=(1, 0)); x += w + 4
    y += 27; L.exo(y, 4, 'Relie chaque mot à son image.', 'p-loupe'); IM = ['etoile', 'lit', 'colle']; MO = ['un lit', 'la colle', 'une étoile']
    for i in range(3):
        yy = y + 10 + i * 14; L.boite(24, yy, 46, 11, MO[i], r=4, pt=15, gras=True, al='c', marge=(1, 0)); L.forme('ellipse', 74, yy + 4, 3, 3, NOIR, NOIR, nom='Point'); L.forme('ellipse', 132, yy + 4, 3, 3, NOIR, NOIR, nom='Point'); L.boite(139, yy - .5, 30, 13, r=3); L.image(IM[i], 141, yy + .5, 26, 11, IM[i])
    if c: L.fleche(77, y + 15.5, 132, y + 29.5); L.fleche(77, y + 29.5, 132, y + 43.5); L.fleche(77, y + 43.5, 132, y + 15.5)
    y += 53; L.exo(y, 5, 'Regarde, cache, écris : « un lit ».', 'p-cerveau'); f, w, h = bande('f5b' + ('c' if c else 'v'), 186, 2, [(1, 4, 'un lit', 'eleve')] if c else [], haut=4, bas=3); L.image(f, 12, y + 10, w=w, alt='Lignes du cahier'); print('f5 bas', y + 10 + h); L.pied_('FR 01 · fiche 5')
def f6(L):
    L.page(); L.entete(CODE, 6, 'Étiquettes à découper', 'p-ciseaux', '1 pour 2', 'Avec le groupe 2A, ou au rituel de la séance suivante'); L.forme('rect', 12, 37, 186, 8, None, None, 'Découpe sur les pointillés. Mélange les étiquettes. Remets chaque phrase en ordre avec ton voisin.', 11, marge=(1, 0), nom='Consigne'); y = 48
    for i, m in enumerate(MOTS): L.forme('rect', 12 + (i % 4) * 46.5, y + (i // 4) * 24, 46.5, 24, BL, G1, m, 20, True, al='c', tirets=True, nom='Étiquette mot', marge=(0, 0))
    y = 104
    for i, p in enumerate(PHRASES):
        L.pastille(12, y + 6, i + 1, 8); m = p.split(' '); ws = [larg(q, 18, True) + 9 for q in m]; k = 174 / sum(ws); k = min(k, 1.35); x = 24
        for q, w in zip(m, ws): L.forme('rect', x, y, w * k, 20, BL, G1, q, 18 if k > .98 else 16, True, al='c', tirets=True, nom='Étiquette', marge=(0, 0)); x += w * k
        y += 27
    L.boite(12, 216, 186, 26, [[('Pour l\'enseignant. ', {'gras': True}), ('Les phrases sont données dans l\'ordre : les découper et les mélanger avant la séance. Ranger chaque série dans une enveloppe pour la réutiliser au rituel. Correction : les quatre phrases ci-dessus.', {})]], r=4, pt=11, fill=G3, interl=1.15); 
def f7(L, g, noms):
    L.page(); L.entete(CODE, 7, f'Grille d\'observation, groupe {g}', 'p-loupe', '16 élèves', 'Pour l\'enseignant, pendant la séance', eleve=False); L.forme('rect', 12, 37, 186, 9, None, None, [[('Je note :  ', {'gras': True}), ('+  réussi seul       ±  réussi avec aide       −  non réussi', {})]], 11, marge=(1, 0), nom='Codes')
    C = [('N°', 9), ('Élève', 57), ('Installation', 24), ('Lettres l, i, t', 24), ('Dictée', 24), ('Lecture', 24), ('Billet sur 2', 24)]; x = 12
    for j, (t, w) in enumerate(C):
        L.forme('rect', x, 48, w, 10, G3, NOIR, t, 10, True, al='c', marge=(0, 0), nom=t)
        for i in range(16): L.forme('rect', x, 58 + i * 10, w, 10, BL, NOIR, str(i + 1) if j == 0 else noms[i] if j == 1 and noms else '', 10.5, j == 0, al='c' if j == 0 else 'g', marge=(1.5, 0), ep=.75, nom='Case')
        x += w
    L.boite(12, 222, 186, 52, [[('Décisions pour la séance suivante', {'gras': True, 'pt': 12})], '0 sur 2 : fiche 5 avec l\'enseignant.   1 sur 2 : fiche 5 en autonomie.   2 sur 2 : fiche 2C.', ' ', 'Élèves à revoir : ………………………………………………………………………………………', ' ', '………………………………………………………………………………………………………………'], r=4, pt=11, an='h', marge=(4, 3), interl=1.15)

if __name__ == '__main__':
    out = sys.argv[1]; noms = json.load(open(sys.argv[2])) if len(sys.argv) > 2 else {}
    import fr_compact; s = fr_compact.seance1()
    for c, nom in ((False, 'Fiches de l\'élève'), (True, 'Corrigé')): L = Livret(f'FR 01 - {nom}', CODE); fr_compact.deux(L, s, c); L.sauver(f'{out}/FR 01 - {nom}.docx')
    L = Livret('FR 01 - Matériel et grilles', CODE); f6(L); [f7(L, g, noms.get(str(g))) for g in (1, 2)]; L.sauver(out + '/FR 01 - Matériel et grilles.docx')
