"""PowerPoint des séances de mathématiques. Usage : python3 seance_ma.py numéro dossier [e]"""
import sys, json, subprocess
from commun_ppt import *; from ma_plus import P, MA01, DESSINS, PBX
DUREES = [10, 5, 20, 15, 20, 10, 10]
_r = subprocess.run(['node', '-e', "console.log(JSON.stringify(require('../../contenus/ma-seances')))"], capture_output=True, text=True, cwd=ICI)
PRENOMS = {'Adam': 'Samir', 'Rayan': 'Samir', 'Malak': 'Salma', 'Yahya': 'Amine', 'Fatima': 'Salma', 'Sara': 'Lila', 'Ali': 'Samir', 'Ilyas': 'Samir', 'سارة': 'ليلى', 'علي': 'سمير', 'إلياس': 'سمير'}  # personnages dessinés, jamais un prénom de la classe
Z = {z['n']: z for z in json.loads(re.sub('|'.join(rf'\b{k}\b' for k in PRENOMS), lambda m: PRENOMS[m[0]], _r.stdout))}; Z[1] = json.loads(re.sub('|'.join(rf'\b{k}\b' for k in PRENOMS), lambda m: PRENOMS[m[0]], json.dumps(MA01, ensure_ascii=False)))
OBJ = {n: json.loads(subprocess.run(['node', '-e', f"console.log(JSON.stringify(require('../../contenus/objectifs')({{disc:'ma',numero:{n}}},{{}})))"], capture_output=True, text=True, cwd=ICI).stdout) for n in range(1, 20)}
rep = lambda r: fr(r) if isinstance(r, (int, float)) and not isinstance(r, bool) else str(r)
maj = lambda t: t[0].upper() + t[1:]
def explic(n, k, i): return P[n].get('X', {}).get(k, [None] * 9)[i]
def signe(q):
    """Question complète à afficher : « 3/7 + 1/7 = … »."""
    return q if re.search(r'[?…:.]|trace|quel', q, re.I) or not re.search(r'\d', q) or re.search(r'[a-zé]{4}', q) else q + ' = …'
def phrases(t): return re.findall(r'[^.?!]+[.?!]+(?=\s|$)', t.replace('…', '')) or [t]
def carte_exo(d, x, y, w, h, i, q, r, ex, dis='', fais=None):
    """Un exercice corrigé : l'énoncé, puis l'opération posée ou l'explication."""
    d.carte(x, y, w, h, nom=f'Exercice {i + 1}'); d.pastille(x + 12, y + 12, 'abcd'[i], 16); O = poser_op(q)
    if O:
        W, HH = taille(O); d.texte(x + 54, y + 8, w - 70, 40, q, 23, True, an='m', nom='Énoncé'); k = min((h - 64) / HH, (w * .56) / W, .8); G = dessiner(ToilePPT(d, x + 26, y + 56, k), O); rr = d.texte(x + w * .6, y + h / 2 - 34, w * .39, 90, rep(r).replace('quotient ', '').replace(', reste', ' reste'), 30 if len(rep(r)) < 9 else 20, True, VERT, 'c', 'm', nom='Résultat')
        d.clic(fais or f'L\'opération {i + 1} apparaît posée et corrigée.', dis or f'Qui explique son calcul : {q} ?', f'{rep(r)}'); d.entre([z for g in G.values() for z in g], 'fondu', 0, 500); d.entre(rr, 'zoom', 500)
    else:
        d.texte(x + 54, y + 8, w - 70, h * .4, signe(q), ajuste(signe(q), w - 80, h * .38, 25), True, an='m', nom='Énoncé'); a = bandeau(d, x + 20, y + h * .44, w - 40, h * .24, rep(r), pt=28, nom='Réponse'); b = d.texte(x + 24, y + h * .7, w - 48, h * .28, ex or '', ajuste(ex or '', w - 50, h * .26, 19, gras=False), coul=GRIS, al='c', an='m', nom='Explication') if ex else None
        d.clic(fais or f'La réponse {i + 1} et son explication apparaissent.', dis or 'Comment as-tu trouvé ?', f'{rep(r)}. {ex or ""}'); d.entre([a] + ([b] if b else []), 'fondu')
def pas_a_pas(d, pas, x, y, w, hmax, objets, reponse, dires=None):
    """Cartes d'étapes à droite ; à chaque clic, une étape du dessin et sa phrase."""
    n = len(pas); h = min(112, (hmax - 8 * (n - 1)) / n)
    for i, (a, b) in enumerate(pas):
        yy = y + i * (h + 8); pa = ajuste(a, w - 80, h * .4, 23); g = [d.carte(x, yy, w, h, nom=f'Étape {i + 1}'), d.pastille(x + 12, yy + h / 2 - 17, i + 1), d.texte(x + 60, yy + 5, w - 74, h * .42, a, pa, True, BRUN, an='m', nom=f'Calcul {i + 1}'), d.texte(x + 60, yy + h * .44, w - 74, h * .54, b, ajuste(b, w - 78, h * .5, 20, 13, gras=False), an='m', nom=f'Phrase {i + 1}')]
        d.clic(f'L\'étape {i + 1} apparaît sur le calcul, puis l\'explication.', f'{a.split(" : ")[0]} : que fait-on ?' if ' : ' in a else 'Que fait-on maintenant ?', f'{a}. {b}'); o = objets.get(i + 1, [])
        if o: d.entre(o, 'fondu', 0, 500)
        d.entre(g, 'gauche', 500 if o else 0, 500)
    reste = [z for e, o in objets.items() if e > n for z in o]
    return reste

def construire(n, etats=False):
    z, p = Z[n], P[n]; code = f'MA {n:02d}'; D = Deck(f'{code} - {z["t"]}', ETAPES, f'Mathématiques, séance {n}', etats); D.entete = f'{code} · {z["t"]}'; S = z['sit']; M = z['modele']; pas = M.get('pas') if M['vis']['type'] not in ('op', 'sous', 'mult', 'mult2', 'div', 'addec') else poser_op(M['q']).pas
    couverture(D, 'Mathématiques', n, z['t'], z['obj'] + '.', p['couv'], 'Que voyez-vous ? Quand utilise-t-on ces nombres dans la vie ?' if n not in (8, 9, 14, 15, 16) else 'Que voyez-vous ? Où rencontre-t-on cela dans la vie ?', 'Réponses libres : au souk, à la maison, à l\'école.')
    page_guide(D, ['astuce, calcul mental', 'objectif, prérequis', 'problème, modèle, erreur à trouver', 'trois exercices guidés', 'fiche 2, puis correction', 'un problème de la vie', 'je retiens, billet de sortie'], DUREES, f'ardoises, stylo vert, fiches 1 à 7, {z["mat"]}.', ['Un clic ou la flèche droite : l\'élément suivant apparaît.', 'Flèche gauche : l\'élément précédent revient.', 'Chaque calcul se construit étape par étape. Laisser parler les élèves avant de cliquer.', 'Le bouton « عربي » affiche le problème en arabe, puis le cache.', 'Les chronomètres et la cloche se lancent seuls après le clic.', 'Un clic avant la fin du chronomètre passe à la correction.', 'Les paroles et les réponses attendues sont dans les notes de chaque diapositive.'])
    C = z['cm']
    def astuce(d):
        d.image('maitre_parle', 56, 178, 220, 230, 'Le maître'); d.bulle(310, 176, 920, 120, C['regle'], (270, 290), ajuste(C['regle'], 870, 96, 30), BRUN); d.clics[0].update(fais='L\'astuce est affichée.', dis='Qui lit l\'astuce ?', rep=C['regle']); a = d.carte(310, 326, 920, 84, OR, BRUN, nom='Exemple'); b = d.texte(330, 326, 880, 84, C['ex'][0], 38, True, BRUN, 'c', 'm', nom='Calcul'); d.clic('Le calcul d\'exemple apparaît.', f'Comment calculer {C["ex"][0]} ?'); d.entre([a, b], 'fondu')
        for i, e in enumerate(C['ex'][1:]): y = 430 + i * 96; der = i == len(C['ex']) - 2; g = [d.forme(F.ROUNDED_RECTANGLE, 440, y, 660, 82, VERTC if der else BLANC, VERT if der else 'E3D3C3', e, ajuste(e, 600, 60, 34), True, VERT if der else ENCRE, ray=16, nom=f'Étape {i + 1}'), d.pastille(384, y + 24, i + 1)]; d.clic(f'L\'étape {i + 1} apparaît.', 'Que fait-on ensuite ?' if i else 'Que fait-on d\'abord ?', e); d.entre(g, 'gauche', 0, 500)
    D.diapo(astuce, titre='Une astuce pour calculer vite', etape=0, minutes=4, activite='Astuce de calcul', consigne='Lis l\'astuce et suis l\'exemple.')
    def mental(d):
        for i, (q, r) in enumerate(C['items']):
            x, y = 48 + (i % 2) * 432, 168 + (i // 2) * 156; d.carte(x, y, 420, 144, nom=f'Carte {i + 1}'); d.pastille(x + 12, y + 12, i + 1, 15, pt=13); sg = signe(q); a = d.texte(x + 50, y + 8, 356, 62, sg, ajuste(sg, 350, 50, 30), True, al='c', an='m', nom=f'Calcul {i + 1}'); b = d.forme(F.ROUNDED_RECTANGLE, x + 110, y + 78, 200, 54, VERTC, VERT, rep(r), 28, True, VERT, ray=14, nom=f'Réponse {i + 1}')
            d.clic(f'Le calcul {i + 1} apparaît. Les élèves ont dix secondes, puis la cloche sonne.', 'Écrivez le résultat sur l\'ardoise.' if i == 0 else '', ''); 
            if i: d.sort(av, 'net')
            d.entre(a, 'fondu'); d.chrono(1072, 330, 118, 0, 10, 1, etiq='J\'écris'); av = d.dernier_chrono
            d.clic(f'La réponse {i + 1} apparaît.', 'Ardoises levées ! Comment as-tu fait ?', f'{q.replace("…", rep(r)) if "…" in q else q + " = " + rep(r)}'); d.entre(b, 'zoom')
    D.diapo(mental, titre='Calcul mental', etape=0, minutes=6, activite='Calcul mental', consigne='Calcule, écris sur l\'ardoise, lève à la cloche.')
    objectif(D, f'Aujourd\'hui, tu vas {z["obj"]}.', [('p-oeil', 'Je regarde comment faire, étape par étape.'), ('p-duo', 'Je calcule avec la classe, puis avec mon voisin.'), ('p-stylo', 'Je m\'entraîne seul sur ma fiche.')], 'réussir seul les deux questions du billet de sortie.')
    def prereq(d):
        q, r = z['pre']; d.carte(48, 176, 800, 190); d.texte(76, 186, 744, 170, q, ajuste(q, 730, 150, 36), True, al='c', an='m', nom='Question'); d.image('p-stylo', 1052, 540, 40, 40, 'Ardoise') if False else None
        d.clic('Vingt secondes pour répondre sur l\'ardoise. La cloche sonne.', q, ''); d.chrono(1060, 300, 118, 0, 20, 1, etiq='J\'écris'); d.clic('La réponse apparaît.', 'Ardoises levées !', r); d.entre(bandeau(d, 48, 392, 800, 100, r, pt=38, nom='Réponse'), 'gauche', 0, 600)
        t = 'Plus de quatre erreurs dans le groupe ? On refait l\'exemple ensemble avant de continuer.'; d.entre(d.forme(F.ROUNDED_RECTANGLE, 48, 520, 1184, 84, OR, BRUN, t, 21, True, BRUN, ray=16, nom='Conseil'), 'fondu', 700)
    D.diapo(prereq, titre='Je vérifie ce que je sais', etape=1, minutes=3, activite='Prérequis à l\'ardoise', consigne='Réponds sur l\'ardoise, puis lève-la à la cloche.')
    def situation(d):
        d.carte(48, 168, 760, 210); d.texte(76, 176, 704, 194, S['txt'], ajuste(S['txt'], 696, 180, 27, gras=False), an='m', nom='Problème'); d.forme(F.ROUNDED_RECTANGLE, 830, 168, 402, 210, OR, None, ray=20, nom='Fond'); w = 402 / len(p['sit']); [d.image(om(i), 838 + j * w, 184, w - 16, 178, 'Illustration du problème') for j, i in enumerate(p['sit'])]
        bt = d.forme(F.ROUNDED_RECTANGLE, 690, 128, 118, 34, TEAL, None, 'عربي', 16, True, BLANC, ray=.5, nom='Bouton : texte en arabe'); a = arabe(d.forme(F.ROUNDED_RECTANGLE, 48, 168, 760, 210, 'FFFDF7', TEAL, S['ar'], 26, False, ENCRE, 'd', ray=16, ep=2.5, nom='Problème en arabe', marge=(26, 6))); e = d.au_clic_sur(bt); d.entre(a, 'fondu', 0, 300, ou=e); d.sort(a, 'fondu', 12000, 300, ou=e)
        cher = ' '.join(x.strip() for x in phrases(S['txt']) if '?' in x) or phrases(S['txt'])[-1].strip(); K = [('Je cherche', cher, TEAL), ('J\'estime', S['est'], ORANGE), ('Je choisis', S['op'], BRUN)]
        Q = [('Que cherche-t-on ?', cher), ('Sans calculer, quel est l\'ordre de grandeur ?', S['est']), ('Quel calcul ou quelle méthode choisir ?', S['op'])]
        for i, (t, v, c) in enumerate(K): x = 48 + i * 400; g = [d.carte(x, 400, 384, 214, nom=t), d.etiquette(x + 16, 414, t, c, pt=17, h=34), d.texte(x + 20, 456, 344, 150, v, ajuste(v, 336, 140, 26 if i < 2 else 32), i == 2, ENCRE if i < 2 else BRUN, 'c', 'm', nom=f'{t} : texte')]; d.clic(f'« {t} » apparaît.', Q[i][0], Q[i][1]); d.entre(g, 'fondu')
        d.clics[0].update(fais='Lire le problème deux fois. Un élève le raconte avec ses mots.', dis='Que sait-on dans cette histoire ?', rep=' '.join(phrases(S['txt'])[:-1]).strip() or S['txt'])
    D.diapo(situation, titre='Je cherche', etape=2, minutes=5, activite='Problème de départ', consigne='Écoute l\'histoire et trouve la question.')
    def modele(d):
        d.carte(48, 168, 600, 462, nom='Zone de calcul'); T0 = ToilePPT(d, 0, 0, 1); w, h = dims(z); tit = largeur(M['q'], 24, True) < 560; k = min(1.45, 550 / w, 350 / h); oh = 30 * k if M['vis']['type'] not in ('div',) and M['vis']['type'] in ('op', 'sous', 'mult', 'mult2', 'addec') else 0
        d.texte(64, 174, 568, 46, M['q'], ajuste(M['q'], 560, 40, 24), True, BRUN, 'c', 'm', nom='Calcul à faire'); _, _, G = visuel(ToilePPT(d, 48 + (600 - w * k) / 2, 226 + oh + (400 - oh - h * k) / 2, k), z); r = pas_a_pas(d, pas, 668, 168, 564, 372, G, M['rep']); b = bandeau(d, 668, 548, 564, 84, M['rep'], pt=24, nom='Réponse'); d.clic('La réponse complète apparaît.', 'Le résultat est-il proche de l\'estimation ?' if re.search(r'\d.*=', S['est']) else 'Qui redit les étapes ?', M['rep']); 
        if r: d.entre(r, 'fondu')
        d.entre(b, 'zoom', 200); d.clics[0].update(fais='Penser à voix haute. Montrer l\'endroit avec le doigt avant chaque clic.', dis='Je vous montre. Vous regardez, stylo posé.', rep='')
    D.diapo(modele, titre='Je montre, étape par étape', etape=2, minutes=10, activite='Modelage', consigne='Regarde et écoute. Dis ensuite l\'étape avec moi.')
    E = z['err']
    def erreur(d):
        d.image('samir', 60, 176, 170, 180, 'Un élève'); d.carte(250, 172, 560, 110); d.texte(270, 178, 520, 98, E['q'], ajuste(E['q'], 510, 90, 34), True, al='c', an='m', nom='Question'); f_ = d.forme(F.ROUNDED_RECTANGLE, 250, 296, 560, 84, ROUGEC, ROUGE, E['faux'], ajuste(E['faux'], 510, 64, 34), True, ROUGE, ray=16, nom='Réponse fausse')
        d.clic('Une minute pour chercher à deux. La cloche sonne.', 'Un élève a répondu cela. Où est l\'erreur ?', ''); d.chrono(1050, 278, 98, 0, 60, 5, etiq='Je cherche à deux')
        d.clic('L\'explication apparaît.', 'Qui montre l\'endroit de l\'erreur ?', E['pourquoi']); d.entre([d.forme(F.ROUNDED_RECTANGLE, 48, 412, 1184, 92, 'FFF3C4', ORF, E['pourquoi'], ajuste(E['pourquoi'], 1060, 76, 25, gras=False), ray=16, nom='Explication', marge=(76, 4)), d.image('p-ampoule', 66, 438, 40, 40, 'Ampoule')], 'fondu')
        d.clic('La bonne réponse apparaît.', 'Quelle est la bonne réponse ?', E['juste']); d.entre(bandeau(d, 48, 522, 1184, 92, E['juste'], pt=34, nom='Bonne réponse'), 'gauche', 0, 600)
    D.diapo(erreur, titre='Où est l\'erreur ?', etape=2, minutes=5, activite='Erreur à trouver', consigne='Cherche l\'erreur avec ton voisin.')
    for i, (q, r) in enumerate(z['guide']):
        def guide_(d):
            O = poser_op(q); mode = [('p-groupe', 'Avec la classe', 45), ('p-duo', 'À deux', 60), ('p-seul', 'Seul', 60)][i]; d.forme(F.ROUNDED_RECTANGLE, 1012, 108, 220, 42, TEAL, None, mode[1], 18, True, BLANC, ray=.5, nom='Façon de travailler', marge=(4, 2)); sg = signe(q)
            d.carte(48, 168, 600, 462, nom='Zone de calcul'); qz = d.texte(70, 180, 556, 150 if not O else 56, sg, ajuste(sg, 540, 140 if not O else 50, 34), True, BRUN, 'c', 'm', nom='Question'); d.clic(f'Les élèves cherchent {mode[1].lower()} pendant {mode[2]} secondes. La cloche sonne.', sg, ''); ce = 456; d.chrono(348, ce, 118, 0, mode[2], 5, etiq='Je cherche'); cr = d.dernier_chrono
            if O:
                w, h = taille(O); k = min(1.4, 540 / w, 360 / h); G = dessiner(ToilePPT(d, 48 + (600 - w * k) / 2, 240 + (386 - h * k) / 2, k), O); pp = O.pas
            else:
                w, h, _ = dessin(Muette(), *DESSINS[n][i]); k = min(1.02, 270 / h); G, pp = {0: dessin(ToilePPT(d, 48 + (600 - w * k) / 2, 346 + (274 - h * k) / 2, k), *DESSINS[n][i])[2]}, p['G'][i]
            c0 = len(d.clics); 
            d.clic('L\'énoncé posé apparaît : la correction commence.' if O else 'Un dessin apparaît : la correction commence.', 'Qui propose une première étape ?', ''); d.sort(cr, 'net'); d.entre(G.pop(0), 'fondu')
            pas_a_pas(d, pp, 668, 168, 564, 372, G, r); rr = rep(r); d.clic('La réponse apparaît. Les élèves corrigent en vert.', 'Qui a trouvé ?', rr + (f'. Je vérifie : {O.verif}' if O and hasattr(O, 'verif') else '')); d.entre(bandeau(d, 668, 548, 564, 84, rr + (f'   (je vérifie : {O.verif})' if O and hasattr(O, 'verif') else ''), pt=34, nom='Réponse'), 'zoom')
        D.diapo(guide_, titre=['On calcule ensemble', 'À deux', 'À toi, sur l\'ardoise'][i], etape=3, minutes=5, activite='Exercices guidés', consigne=['Explique chaque étape à la classe.', 'Un élève calcule, l\'autre vérifie.', 'Calcule seul, puis compare.'][i])
    seul(D, [('2A', 'Avec aide', 'Les calculs sont préparés. Je suis la règle.', 'lila', TEAL), ('2B', 'Commun', 'Je fais quatre exercices et un problème.', 'amine', BRUN), ('2C', 'Défi', 'Je cherche des exercices plus difficiles.', 'salma', ORANGE)], 'Quand j\'ai fini : je vérifie chaque réponse, puis j\'invente un problème pour mon voisin.', 12)
    def corr(d):
        for i, (q, r) in enumerate(z['B']): carte_exo(d, 48 + (i % 2) * 598, 164 + (i // 2) * 238, 586, 230, i, q, r, explic(n, 'B', i))
    D.diapo(corr, titre='Je corrige la fiche 2B', etape=4, minutes=4, activite='Correction', consigne='Compare, puis corrige en vert.')
    def corrpb(d):
        q, r = z['pb']['B']; ph = phrases(r); cal, ans = (' '.join(x.strip() for x in ph[:-1]), ph[-1].strip()) if len(ph) > 1 else ('', r); cal, ans, _ = PBX.get((n, 'B'), (cal, ans, 0)); d.carte(48, 168, 1184, 140); d.texte(76, 174, 1128, 128, q, ajuste(q, 1110, 116, 27, gras=False), an='m', nom='Problème'); L_ = [('Je cherche', ' '.join(x.strip() for x in phrases(q) if '?' in x) or phrases(q)[-1].strip(), TEAL), ('Je calcule', cal, BRUN), ('Je réponds', ans, VERT)]; L_ = [l for l in L_ if l[1]]
        for i, (t, v, c) in enumerate(L_): y = 320 + i * 80; g = [d.carte(48, y, 1184, 72, nom=t), d.etiquette(66, y + 17, t, c, pt=18, h=38), d.texte(250, y + 2, 960, 68, v, ajuste(v, 940, 64, 26), i > 0, c if i else ENCRE, an='m', nom=f'{t} : texte')]; d.clic(f'« {t} » apparaît.', ['Quelle est la question ?', 'Quel calcul as-tu fait ?', 'Qui dit la phrase réponse ?'][i], v); d.entre(g, 'gauche', 0, 500)
        t = 'Je compte mes réponses justes de la fiche 2. Objectif atteint : 3 sur 4 ou plus.'; d.clic('Le seuil de réussite apparaît. Relever le nombre de réponses justes sur la grille (fiche 7).', 'Combien de réponses justes sur les quatre exercices ? En 2C, comptez aussi le problème.', '3 réponses justes sur 4 ou plus.'); d.entre(d.forme(F.ROUNDED_RECTANGLE, 48, 566, 1184, 66, OR, BRUN, t, 23, True, BRUN, ray=16, nom='Seuil de réussite'), 'fondu')
    D.diapo(corrpb, titre='Je corrige le problème', etape=4, minutes=4, activite='Correction du problème', consigne='Vérifie le calcul et la phrase réponse.')
    def vie(d):
        q, r, ind = z['reinv']; d.carte(48, 168, 700, 200); d.texte(74, 174, 648, 188, q, ajuste(q, 640, 176, 27, gras=False), an='m', nom='Problème'); d.forme(F.ROUNDED_RECTANGLE, 768, 168, 270, 200, OR, None, ray=20, nom='Fond'); im = p['vie'][:2]; w = 262 / len(im); [d.image(om(x), 772 + j * w, 184, w - 6, 168, 'Illustration') for j, x in enumerate(im)]
        d.clic('Trois minutes à deux sur la fiche 3. La cloche sonne.', 'Dessinez, calculez, puis écrivez une phrase.', ''); d.chrono(1140, 262, 84, 0, 180, 10, mode='ms', etiq='Fiche 3, à deux')
        d.clic('Un indice apparaît.', 'Voici un indice.', ind); d.entre([d.forme(F.ROUNDED_RECTANGLE, 48, 400, 1184, 84, 'FFF3C4', ORF, ind, ajuste(ind, 1060, 68, 25, gras=False), ray=16, nom='Indice', marge=(76, 4)), d.image('p-ampoule', 66, 422, 40, 40, 'Ampoule')], 'fondu'); d.clic('La solution apparaît.', 'Quel groupe explique sa méthode ?', r); d.entre(bandeau(d, 48, 504, 1184, 112, r, pt=29, nom='Solution'), 'gauche', 0, 700)
    D.diapo(vie, titre='Dans la vie', etape=5, minutes=10, activite='Problème de la vie', consigne='Cherche avec ton voisin et prépare une phrase réponse.')
    retiens(D, z['retenir'], p['mots']); billet(D, [(signe(q), rep(r)) for q, r in z['billet']], 'Deux réponses justes : bravo !', 'C\'est votre billet de sortie. Travaillez seuls.'); bravo(D); controler(D, DUREES); return D
class Muette:
    """Toile qui ne dessine rien : sert à connaître la taille d'un dessin."""
    k = 1
    def __getattr__(s, _): return lambda *a, **k: None
def dims(z): return visuel(Muette(), z)[:2]
if __name__ == '__main__':
    n, out = int(sys.argv[1]), sys.argv[2]; os.makedirs(out, exist_ok=True); D = construire(n); D.sauver(f'{out}/MA {n:02d}.pptx'); print('MA', n, 'diapositives', len(D.diapos), 'clics', sum(len(d.clics) - 1 for d in D.diapos))
    if len(sys.argv) > 3: construire(n, True).sauver(f'{out}/etats.pptx'); i = 0; fin = [(i := i + len(d.clics)) for d in D.diapos if not getattr(d, 'cachee', False)]; open(f'{out}/fin.txt', 'w').write(' '.join(map(str, fin)))
