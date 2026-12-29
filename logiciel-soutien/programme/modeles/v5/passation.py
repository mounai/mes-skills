"""PowerPoint de passation des quatre bilans, et dossier complet de la séance.
Usage : python3 passation.py ma|fr numéro dossier [e]"""
import sys, json, subprocess
from commun_ppt import *
C = json.loads(subprocess.run(['node', '-e', "const a=require('../../../tests-positionnement/contenu'),c=require('../../../tests-positionnement/version-c');console.log(JSON.stringify({A:{fr:a.fr.A,ma:a.ma.A},B:{fr:a.fr.B,ma:a.ma.B},C:{fr:c.fr,ma:c.ma}}))"], capture_output=True, text=True, cwd=ICI, check=True).stdout)
BILANS = {('ma', 10): ('intermédiaire', ['B', 'A']), ('ma', 19): ('final', ['C', 'C']), ('fr', 13): ('intermédiaire', ['B', 'A']), ('fr', 27): ('final', ['C', 'C'])}
ET = ['Accueil', 'Ensemble', 'Seul', 'Je relis']
SUITE = {'ma': [('1 et 2', 'Numération', 'S3'), ('3', 'Calcul mental', 'rituel de S1 à S9'), ('4', 'Additions, soustractions', 'S1 et S2'), ('5', 'Multiplications, divisions', 'S4, S5, S6, S7'), ('6', 'Fractions', 'S8 et S9'), ('7', 'Nombres décimaux', 'S11 et S12'), ('8', 'Mesures', 'S13 et S14'), ('9', 'Géométrie', 'S15 et S16'), ('10', 'Données', 'S18'), ('11', 'Problèmes', 'S17 et S18')],
         'fr': [('1', 'Sons et mots', 'S2 à S12'), ('2', 'Vocabulaire', 'S12, S14 et S19'), ('3', 'Comprendre à l\'oral', 'S19 et S20'), ('4', 'Comprendre à l\'écrit', 'S20 et S21'), ('5', 'Langue', 'S18 et S22'), ('6', 'Copie', 'S1 à S12'), ('7', 'Mots dictés', 'S2 à S12, S18'), ('8', 'Écrire des phrases', 'S16, S24 et S25'), ('Lecture', 'Lire à voix haute', 'S15 à S17, S26'), ('Oral', 'Répondre par une phrase', 'S19 et S26')]}
def cartes(D, titre, etape, mn, act, cons, X, fais, dis, clic, chrono=None):
    def f(d):
        w = 1184 if not chrono else 860; n = len(X); h = (470 - 12 * (n - 1)) / n; d.clics[0].update(fais=fais, dis=dis)
        for i, (im, a, b) in enumerate(X):
            y = 168 + i * (h + 12); g = [d.carte(48, y, w, h, nom=f'Carte {i + 1}'), d.pastille(64, y + h / 2 - 20, i + 1, 20, pt=18), d.image(om(im), 122, y + 12, 84, h - 24, a), d.texte(226, y + (6 if b else 0), w - 200, h * (.52 if b else 1), a, ajuste(a, w - 215, h * .46, 29), True, BRUN, an='m', nom=f'Titre {i + 1}')] + ([d.texte(226, y + h * .52, w - 200, h * .44, b, ajuste(b, w - 215, h * .4, 22, gras=False), an='m', nom=f'Détail {i + 1}')] if b else [])
            d.clic(f'La carte {i + 1} apparaît.', clic, f'{a} {b or ""}'.strip()); d.entre(g, 'gauche', 0, 500)
        if chrono: d.clic(chrono[1], chrono[2], ''); d.chrono(1072, 330, 110, 0, chrono[0] * 60, 60, mode='m', etiq=chrono[3])
    D.diapo(f, titre=titre, etape=etape, minutes=mn, activite=act, consigne=cons)
def ecoute(D, titre, mn, cons, noms, lus, sec, fiche, dis='J\'écoute deux fois, puis j\'écris.', cols=4, pas=5):
    """Un clic par élément dicté : la carte s'allume, puis le temps d'écriture part. Rien de ce qui est dicté n'est affiché."""
    def f(d):
        n = len(noms); lig = -(-n // cols); w = (860 - 14 * (cols - 1)) / cols; h = min(210, (440 - 14 * (lig - 1)) / lig); y0 = 176 + (440 - lig * h - 14 * (lig - 1)) / 2; prec = None
        P_ = [(48 + (i % cols) * (w + 14), y0 + (i // cols) * (h + 14)) for i in range(n)]
        for i, (x, y) in enumerate(P_): d.carte(x, y, w, h, nom=f'Case {noms[i]}'); d.texte(x, y, w, h, noms[i], 48, True, 'BBAA9A', 'c', 'm', nom=f'Repère {noms[i]}')
        d.clics[0].update(fais=f'Les élèves ouvrent le cahier à l\'{fiche}. La réponse n\'est jamais affichée.', dis=dis)
        for i, (x, y) in enumerate(P_):
            g = [d.forme(F.ROUNDED_RECTANGLE, x, y, w, h, OR, ORANGE, None, ep=4, ray=16, nom=f'En cours {noms[i]}'), d.texte(x, y + h * .06, w, h * .5, noms[i], 48, True, BRUN, 'c', 'm', nom=f'Lettre {noms[i]}'), d.image('p-oreille' if os.path.exists(f'{IMG}/p-oreille.png') else om('ear'), x + w / 2 - 28, y + h * .56, 56, h * .36, 'J\'écoute')]
            d.clic(f'Lire deux fois, puis cliquer : la case {noms[i]} s\'allume et {sec} secondes partent.' if i == 0 else f'Même chose pour {noms[i]}.', f'{maj(titre)} : {noms[i]}.', ' '.join(f'Groupe {k + 1} : {l[i]}.' for k, l in enumerate(lus)) if lus[0] != lus[-1] else f'{lus[0][i]}.')
            if prec: ok = d.pastille(P_[i - 1][0] + w - 44, P_[i - 1][1] + 10, '✓', 17, VERT, nom=f'Fait {noms[i - 1]}'); d.sort(prec, 'net'); d.entre(ok, 'fondu')
            d.entre(g, 'fondu', 0, 300)
            if i: d.sort(vieux, 'net')
            d.chrono(1072, 330, 110, 100, sec, 1 if sec <= 10 else pas, etiq='J\'écris'); vieux = d.dernier_chrono; prec = g
    D.diapo(f, titre=titre, etape=1, minutes=mn, activite=maj(fiche), consigne=cons)
maj = lambda t: t[0].upper() + t[1:]
def construire(disc, n, etats=False):
    genre, vs = BILANS[disc, n]; ma = disc == 'ma'; nom = 'Mathématiques' if ma else 'Français'; code = f'{disc.upper()} {n:02d}'; titre = f'Bilan {genre}'; G = [C[v][disc] for v in vs]; der = genre == 'final'
    D = Deck(f'{code} - {titre} de {nom.lower()}', ET, f'{nom}, séance {n}', etats); D.entete = f'{code} · {titre}'; dur = [5, 15, 60, 10] if ma else [10, 20, 50, 10]
    couverture(D, nom, n, titre, 'je montre tout ce que j\'ai appris.', ['=lila', 'memo', 'eight-pointed star'], 'À quoi sert ce travail, à votre avis ?', 'À savoir ce que je réussis et ce que je dois encore apprendre.')
    page_guide(D, ['cahiers, nom, règles', 'exercices 1 et 3, dictés' if ma else 'exercices 1, 3 et 7, dictés', 'exercices 2 et 4 à 11' if ma else 'exercices 2, 4, 5, 6, 8 et lecture', 'vérifier, puis rendre'], dur, 'cahier de l\'élève du bon groupe, dossier de l\'enseignant, grille de saisie Excel' + ('' if ma else ', feuille de lecture') + '.', ['Imprimer les cahiers du groupe : groupe 1 et groupe 2 ont chacun leur fichier.' if not der else 'Imprimer un cahier par élève. Les deux groupes ont les mêmes questions.', 'Ce qui se dicte est dans les notes et dans le dossier, partie 4. Il n\'est jamais projeté.', 'Dictées : lire deux fois, puis cliquer. Le temps d\'écriture part et la cloche sonne.', 'Travail seul : le chronomètre indique les minutes qui restent.', 'Pas de calculatrice. Laisser les calculs visibles.' if ma else 'Pendant le travail seul, recevoir chaque élève trois minutes pour la lecture.', 'Un clic avant la fin du chronomètre passe à la suite.', 'Après la séance : corriger avec le dossier, puis remplir la grille.'], ET, 'même durée et mêmes exercices pour tous, sans niveaux 2A, 2B, 2C.')
    def suite(d):
        S = SUITE[disc]; d.texte(60, 108, 1150, 40, f'Sous 80 % : reprendre la fiche 5 des séances déjà faites (avant S{n}). Les autres notions arrivent ensuite.' if not der else 'Un élève sous 80 % emporte la fiche 5 des séances indiquées pour les vacances.', 19, True, BRUN, an='m')
        for i, (e, c, s) in enumerate(S):
            x, y = 48 + (i % 2) * 598, 158 + (i // 2) * 96; d.carte(x, y, 586, 86, nom=f'Compétence {i + 1}'); d.etiquette(x + 14, y + 12, f'Exercice {e}' if e[0].isdigit() and ' ' not in e else f'Exercices {e}' if e[0].isdigit() else e, TEAL); d.texte(x + 16, y + 44, 300, 36, c, ajuste(c, 296, 32, 19), True, an='m'); d.texte(x + 320, y + 8, 254, 70, s, ajuste(s, 250, 60, 20), True, BRUN, 'd', 'm')
    D.diapo(suite, titre='Après le bilan : que reprendre ? (page masquée)', cachee=True)
    cartes(D, 'Je travaille au calme', 0, dur[0], 'Accueil', 'Écris ton nom et la date sur le cahier.', [('memo', 'J\'écris mon nom et la date.', None), ('ear', 'J\'écoute la consigne avant de répondre.', None), ('raised hand', 'Je lève la main si j\'ai besoin d\'aide.', None), ('right arrow', 'Si je ne sais pas, je passe à la question suivante.', None)], 'Distribuer les cahiers du groupe et faire l\'appel. Dire que ce travail ne compte pas pour la note.', 'Ce travail sert à savoir comment vous aider.', 'Qui répète cette règle ?')
    if ma:
        ecoute(D, 'Exercice 1 : la dictée de nombres', 6, 'Écoute le nombre, puis écris-le en chiffres.', list('abcd'), [g['dict'] for g in G], 15, 'exercice 1', cols=2)
        ecoute(D, 'Exercice 3 : le calcul mental', 9, 'Écoute le calcul et écris seulement le résultat.', [str(i) for i in range(1, 9)], [[m[0] for m in g['mental']] for g in G], 10, 'exercice 3', 'Pas de calcul posé. J\'écoute deux fois, puis j\'écris le résultat.')
        cartes(D, 'Je travaille seul : première partie', 2, 35, 'Travail individuel', 'Fais les exercices 2, 4, 5, 6 et 7.', [('balance scale', 'Exercice 2', 'Je compare avec < ou >, puis je complète.'), ('pencil', 'Exercices 4 et 5', 'Je pose l\'opération, avec les retenues.'), ('pie', 'Exercice 6', 'Je lis, je colorie et je compare des fractions.'), ('memo', 'Exercice 7', 'Je place bien la virgule.')], 'Présenter les exercices, puis lancer le chronomètre.', 'Travaillez en silence. Je peux relire une consigne.', 'Qu\'est-ce qu\'il faut faire ?', (35, 'Le chronomètre de 35 minutes part. Circuler et noter les méthodes observées avec les codes d\'erreur.', 'Laissez tous vos calculs visibles.', 'Première partie'))
        cartes(D, 'Je travaille seul : deuxième partie', 2, 25, 'Travail individuel', 'Fais les exercices 8, 9, 10 et 11.', [('straight ruler', 'Exercice 8', 'Je convertis et je calcule une durée.'), ('triangular ruler', 'Exercice 9', 'Je nomme les figures et je calcule.'), ('bar chart', 'Exercice 10', 'Je lis le diagramme avant de répondre.'), ('coin', 'Exercice 11', 'J\'écris le calcul et la phrase réponse, avec DH.')], 'Les élèves lents finissent d\'abord la première partie.', 'Passez à la page 3.', 'Qu\'est-ce qu\'il faut faire ?', (25, 'Le chronomètre de 25 minutes part. Lire les problèmes à voix haute aux élèves qui le demandent.', 'Lisez deux fois avant de calculer.', 'Deuxième partie'))
        relu = ['Mon nom est écrit.', 'Mes calculs sont visibles.', 'J\'ai vérifié mes retenues.', 'Mes réponses aux problèmes ont une unité.']
    else:
        ecoute(D, 'Exercice 1 : j\'entends et j\'entoure', 6, 'Écoute, puis entoure ce que tu entends.', [str(i) for i in range(1, 9)], [[s[0] for s in g['syll'] + g['mots']] for g in G], 5, 'exercice 1', 'J\'écoute deux fois, puis j\'entoure.')
        def histoire(d):
            d.image('maitre_parle', 60, 190, 250, 260, 'Le maître lit'); d.bulle(340, 180, 560, 120, 'Écoutez bien l\'histoire. Je la lis deux fois.', (300, 300), 26, BRUN); d.clics[0].update(fais='Lire le texte une première fois, lentement. Les crayons sont posés.', dis='Posez les crayons. Écoutez.', rep=' '.join(f'Groupe {k + 1} : {g["oralTexte"]}' for k, g in enumerate(G)) if vs[0] != vs[1] else G[0]['oralTexte'])
            e = d.etiquette(340, 330, 'Deuxième lecture', TEAL, pt=24, h=48); d.clic('L\'étiquette apparaît. Relire le texte.', 'J\'écoute encore une fois.'); d.entre(e, 'fondu'); w = 136; old = None
            for i in range(4):
                x = 340 + i * (w + 8); c = d.carte(x, 420, w, 150, OR, ORANGE, nom=f'Phrase {i + 1}'); t = d.texte(x, 420, w, 70, str(i + 1), 34, True, BRUN, 'c', 'm'); t2 = d.texte(x, 490, w, 70, 'vrai ou faux ?', 17, True, ENCRE, 'c', 'm'); d.clic(f'Lire la phrase {i + 1} deux fois, puis cliquer : dix secondes partent.', 'Vrai ou faux ? Cochez dans le cahier.', ' '.join(f'Groupe {k + 1} : {g["vf"][i][0]}' for k, g in enumerate(G)) if vs[0] != vs[1] else G[0]['vf'][i][0])
                if old: d.sort(old, 'net')
                d.entre([c, t, t2], 'fondu', 0, 300); d.chrono(1080, 330, 100, 100, 10, 1, etiq='Je réponds'); old = d.dernier_chrono
        D.diapo(histoire, titre='Exercice 3 : j\'écoute une histoire', etape=1, minutes=8, activite='Exercice 3', consigne='Écoute l\'histoire, puis réponds par vrai ou faux.')
        ecoute(D, 'Exercice 7 : les mots dictés', 6, 'Écoute le mot, puis écris-le.', [str(i) for i in range(1, 5)], [g['dictee'] for g in G], 20, 'exercice 7', cols=2)
        cartes(D, 'Je travaille seul', 2, 50, 'Travail individuel et lecture', 'Fais les exercices 2, 4, 5, 6 et 8.', [('magnifying glass tilted left', 'Exercice 2', 'J\'entoure l\'intrus.'), ('open book', 'Exercices 4 et 5', 'Je lis le texte, je réponds, puis je choisis le bon mot.'), ('pencil', 'Exercices 6 et 8', 'Je copie la phrase, puis j\'écris mes trois phrases.'), ('speaking head', 'La lecture', 'Le maître m\'appelle : je lis à voix haute.')], 'Présenter les exercices, puis lancer le chronomètre.', 'Travaillez en silence. Je vous appelle un par un.', 'Qu\'est-ce qu\'il faut faire ?', (50, 'Le chronomètre de 50 minutes part. Recevoir chaque élève trois minutes avec la feuille de lecture. Si l\'élève échoue aux cinq premiers mots, ne pas faire lire le texte.', 'Le premier élève vient avec moi.', 'Travail seul'))
        relu = ['Mon nom est écrit.', 'J\'ai répondu à tout ce que je sais.', 'Mes phrases ont une majuscule et un point.', 'Mon écriture est lisible.']
    def relis(d):
        d.image('amine_pense', 930, 440, 280, 200, 'Amine relit'); d.clics[0].update(fais='Les élèves gardent le cahier ouvert et vérifient un point à la fois.', dis='On relit ensemble, page par page.')
        for i, t in enumerate(relu):
            y = 168 + i * 118; d.carte(48, y, 860, 106, nom=f'Point {i + 1}'); d.forme(F.ROUNDED_RECTANGLE, 72, y + 27, 52, 52, BLANC, BRUN, None, ep=3, ray=8, nom=f'Case à cocher {i + 1}'); d.texte(150, y, 740, 106, t, 28, True, an='m', nom=f'Vérification {i + 1}'); v = d.texte(72, y + 23, 52, 58, '✓', 36, True, VERT, 'c', 'm', nom=f'Coche {i + 1}'); d.clic(f'La coche {i + 1} apparaît quand toute la classe a vérifié.', 'Montrez avec le doigt sur votre cahier.', t); d.entre(v, 'zoom', 0, 400)
        d.clic('Le dernier chronomètre part : cinq minutes pour finir et relire seul.', 'Encore cinq minutes, puis je ramasse.'); d.chrono(1072, 290, 100, 0, 300, 10, mode='ms', etiq='Je relis')
    D.diapo(relis, titre='Je relis avant de rendre', etape=3, minutes=9, activite='Relecture', consigne='Vérifie ton cahier, point par point.')
    bravo(D, 'Rends ton cahier. Dis à ton voisin un exercice que tu as bien réussi.', etape=3); D.diapos[-1].clics[0]['rep'] = 'Ramasser les cahiers et noter les absents. Garder les cahiers pour la correction.'
    for i, m in enumerate(dur): t = sum(x.minutes or 0 for x in D.diapos if x.etape == i); assert t == m, (ET[i], t, m)
    return D
if __name__ == '__main__':
    disc, n, out = sys.argv[1], int(sys.argv[2]), sys.argv[3]; os.makedirs(out, exist_ok=True); D = construire(disc, n); D.sauver(f'{out}/{disc.upper()} {n:02d}.pptx'); print(disc, n, len(D.diapos), 'diapositives', sum(len(d.clics) - 1 for d in D.diapos), 'clics')
    if len(sys.argv) > 4: construire(disc, n, True).sauver(f'{out}/etats.pptx')
