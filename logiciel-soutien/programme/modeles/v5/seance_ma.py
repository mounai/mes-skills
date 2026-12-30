"""PowerPoint des séances de mathématiques. Usage : python3 seance_ma.py numéro dossier [e]"""
import sys, json, langue, subprocess, glob
from commun_ppt import *; from ma_plus import P, MA01, DESSINS, PBX; from ma_anim import MANIP, EC, SCH
from mods import MODS; from regles import *; from ma_regles import REGLES
_r = subprocess.run(['node', '-e', "console.log(JSON.stringify(require('../../contenus/ma-seances')))"], capture_output=True, text=True, cwd=ICI)
PRENOMS = {'Adam': 'Samir', 'Rayan': 'Samir', 'Malak': 'Salma', 'Yahya': 'Amine', 'Fatima': 'Salma', 'Sara': 'Lila', 'Ali': 'Samir', 'Ilyas': 'Samir', 'سارة': 'ليلى', 'علي': 'سمير', 'إلياس': 'سمير'}  # personnages dessinés, jamais un prénom de la classe
Z = {z['n']: z for z in json.loads(re.sub('|'.join(rf'\b{k}\b' for k in PRENOMS), lambda m: PRENOMS[m[0]], _r.stdout))}; Z[1] = json.loads(re.sub('|'.join(rf'\b{k}\b' for k in PRENOMS), lambda m: PRENOMS[m[0]], json.dumps(MA01, ensure_ascii=False)))
Z.update({n: {'n': n, **m['z']} for n, m in MODS.items()}); code_ = lambda n: f'MA {n:02d}' if n < 20 else f'MOD {n - 20:02d}'          # modules hors calendrier : 21 à 30
for n_, r_ in REGLES.items(): Z[n_]['retenir'] = [nue(p) for p in r_['regle']]; P[n_]['mots'] = [re.search(r'[\[{]([^\]}]*)', p)[1] for p in r_['regle']]  # une seule formulation partout
OBJ = {n: json.loads(subprocess.run(['node', '-e', f"console.log(JSON.stringify(require('../../contenus/objectifs')({{disc:'ma',numero:{n}}},{{}})))"], capture_output=True, text=True, cwd=ICI).stdout) for n in range(1, 20)}; OBJ.update({n: m['objectif'] for n, m in MODS.items()})
rep = lambda r: fr(r) if isinstance(r, (int, float)) and not isinstance(r, bool) else str(r)
maj = lambda t: t[0].upper() + t[1:]
def explic(n, k, i): return P[n].get('X', {}).get(k, [None] * 9)[i]
def signe(q):
    """Question complète à afficher : « 3/7 + 1/7 = … »."""
    if re.match(r'De \d', q): return q + ' : quelle durée ?'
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
def animee(d, x, y, k): T = ToilePPT(d, x, y, k); T.anime = True; T.sorties = d.sorties = {}; return T
def pas_a_pas(d, pas, x, y, w, hmax, objets, reponse, dires=None):
    """Cartes d'étapes à droite ; à chaque clic, une étape du dessin et sa phrase."""
    n = len(pas); h = min(112, (hmax - 8 * (n - 1)) / n)
    for i, (a, b) in enumerate(pas):
        yy = y + i * (h + 8); pa = ajuste(a, w - 80, h * .4, 23); g = [d.carte(x, yy, w, h, nom=f'Étape {i + 1}'), d.pastille(x + 12, yy + h / 2 - 17, i + 1), d.texte(x + 60, yy + 5, w - 74, h * .42, a, pa, True, BRUN, an='m', nom=f'Calcul {i + 1}'), d.texte(x + 60, yy + h * .44, w - 74, h * .54, b, ajuste(b, w - 78, h * .5, 20, 13, gras=False), an='m', nom=f'Phrase {i + 1}')]
        d.clic(f'L\'étape {i + 1} apparaît sur le calcul, puis l\'explication.', f'{a.split(" : ")[0]} : que fait-on ?' if ' : ' in a else 'Que fait-on maintenant ?', f'{a}. {b}'); o = objets.get(i + 1, [])
        if getattr(d, 'sorties', {}).get(i + 1): d.sort(d.sorties[i + 1], 'net')
        if o: d.entre(o, 'fondu', 0, 500)
        d.entre(g, 'gauche', 500 if o else 0, 500)
    reste = [z for e, o in objets.items() if e > n for z in o]
    return reste

VID = os.environ.get('MANIM_OUT', '/tmp/manim/v'); PHASES = ['Je manipule', 'Je dessine', 'J\'écris', 'Je retiens']
def duree_video(f): return round(float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f])) * 1000)
def phases(d, k):
    """Du concret à l'écrit : où en est la classe ?"""
    ws = [largeur(t, 13, True) + 30 for t in PHASES[:3]]; x = L - 48 - sum(ws) - 12
    for i, (t, w) in enumerate(zip(PHASES, ws)): d.forme(F.ROUNDED_RECTANGLE, x, 60, w, 28, TEAL if i == k else TEALC, TEAL, t, 13, True, BLANC if i == k else TEAL, ray=.5, ep=.75, nom=f'Phase : {t}', marge=(2, 0)); x += w + 6
def animer(D, base0, titre, S, mn, activite, k0=0, phase=0, consigne='Prévois, regarde, puis explique.', etape=2, seul=False):
    """Une diapositive par clip : la question, puis au clic l'animation, puis la remarque."""
    if not k0 and base0[0] == 'C': nv = len(glob.glob(f'{VID}/{base0}-*.mp4')); assert nv == len(S), f'{base0} : {nv} vidéos pour {len(S)} questions'
    N = len(S); M = min(N, 4); h = min(80, (342 - 6 * (M - 1)) / M)          # quatre remarques au plus : texte lisible du fond de la classe
    for i, (q, rq) in enumerate(S):
        def f(d):
            base = f'{VID}/{base0}-{k0 + i + 1}'; phase is None or phases(d, phase); d.forme(F.ROUNDED_RECTANGLE, 48, 166, 812, 462, 'FFFEFB', 'E3D3C3', ray=10, nom='Cadre de l\'animation'); v = d.video(base, 54, 172, 800, 450, f'Animation {i + 1} sur {N} : {titre}. {rq}'); dur = duree_video(base + '.mp4')
            d.forme(F.ROUNDED_RECTANGLE, 880, 166, 352, 104, OR, BRUN, q, ajuste(q, 270, 88, 23), True, BRUN, 'g', ray=16, nom='Question', marge=(0, 4)).text_frame.margin_left = Emu(62 * PX); d.pastille(890, 199, '?', 19, pt=20)
            for j in range(max(0, i + 1 - M), i + 1):
                y = 284 + (j - max(0, i + 1 - M)) * (h + 6); g = [d.carte(880, y, 352, h, VERTC if j == i else BLANC, VERT if j == i else 'E3D3C3', nom=f'Remarque {j + 1}'), d.pastille(888, y + h / 2 - 14, j + 1, 14, VERT if j == i else GRIS, pt=12), d.texte(924, y + 2, 300, h - 4, S[j][1], ajuste(S[j][1], 292, h - 8, 18, 12, gras=j == i), j == i, ENCRE, an='m', nom=f'Remarque {j + 1} : texte')]
            d.clics[0].update(fais='L\'image est arrêtée. Lire la question. Les élèves prévoient avant de regarder.', dis=q, rep='Réponses libres : on vérifie avec l\'animation.')
            d.clic(f'L\'animation {i + 1} se lance ({max(1, round(dur / 1000))} secondes). Pour la revoir, cliquer sur le bouton « Revoir l\'animation ».', 'Regardez bien. Qui avait raison ?', rq if seul else ''); d.joue(v, dur)
            if seul: d.entre(g, 'gauche', dur, 500); d.clics[-1]['fais'] += ' La phrase apparaît à la fin de l\'animation.'
            else: d.clic('La remarque apparaît, après les réponses des élèves.', 'Que remarquez-vous ?', rq); d.entre(g, 'gauche', 0, 500)
            bt = d.forme(F.ROUNDED_RECTANGLE, 48, 638, 190, 32, TEAL, None, 'Revoir l\'animation', 14, True, BLANC, ray=.5, nom='Bouton : revoir l\'animation', marge=(2, 0))
            if not D.etats: d.joue(v, dur, ou=d.au_clic_sur(bt))
        D.diapo(f, titre=titre, etape=etape, minutes=mn if i == 0 else None, activite=activite, consigne=consigne, fluide=i > 0)
# ---- correction d'une opération avec le zoom : nommer, poser, effectuer rang par rang, lire le résultat
CORR = {}
NOMS_OP = {'+': ('Terme 1', 'Terme 2', 'La somme'), '−': ('Diminuende', 'Diminuteur', 'La différence'), '×': ('Facteur 1', 'Facteur 2', 'Le produit'), '÷': ('Dividende', 'Diviseur', 'Le quotient')}
def corr_ops(n):
    from corr_ops import liste
    from corr_autres import toutes
    C = {k: v for k, v in liste(n, Z[n], lambda c, i: explic(n, c, i)).items()}; C.update({k: v for k, v in toutes().items() if k.startswith(f'C{n:02d}') and k not in C})
    return {k: v for k, v in C.items() if os.path.exists(f'{VID}/{k}-1.mp4')}
autre = lambda c: isinstance(c[1], dict)     # correction par scène propre à la notion (corr_autres.py)
def noms_corr(n, place): return [k for k in sorted(CORR) if re.fullmatch(f'C{n:02d}{place}\\d?', k)]
def corriger(D, nom, titre, mn, activite, etape, consigne='Dis l\'étape avant de la voir. Corrige en vert.', guide=False):
    if largeur(titre, 30, True, True) > 1184: titre, _, consigne = titre.partition(' : ')
    if autre(CORR[nom]):
        _, _, S, seul_ = CORR[nom]; S = [('Qui explique la correction ?', S[-1][1])] if seul_ else S; animer(D, nom, titre, S, mn, activite, 0, None, consigne, etape, not guide); return
    op, a, b, mode = CORR[nom]
    if op == '×' and len(a) < len(b): a, b = b, a
    q = f'{fr(nb(a))} {op} {fr(nb(b))}'; O = poser_op(q); t1, t2, res = NOMS_OP[op]; phr = f'{t1} : {fr(nb(a))}. {t2} : {fr(nb(b))}.'; lire = f'{q} = {O.res}. {res} est {O.res}.' if op != '÷' else f'{res} est {O.quot}' + (f', le reste est {O.reste}. ' if O.reste else '. ') + O.verif + '.'
    if mode == 'seul': S = [('Qui dicte les étapes ?', lire)]
    else:
        S = [('Comment nommer et poser les nombres ?', phr + (' Je commence à gauche.' if op == '÷' else ' La virgule sous la virgule.' if ',' in a + b else ' Les unités sous les unités.'))]; RGS = ['unités', 'dizaines', 'centaines', 'mille']
        for i, (c, p) in enumerate(O.pas):
            Q = f'Dans {O.div[i]["v"]}, combien de fois {b} ?' if op == '÷' else ['Par quel chiffre commencer ?', 'Que vaut le chiffre des dizaines ?', 'Que faire des deux lignes ?'][i] if op == '×' and len(b) > 1 else ('Par quel rang commencer ?' if i == 0 else f'Et maintenant, les {RGS[i] if op == "×" else c.split(" : ")[0].lower()} ?'); S.append((Q, f'{c}. {p}'.replace('?.', '?').replace(' ? ', ' ? ')))
        S.append((f'Qui lit {res[0].lower()}{res[1:]} ?', lire))
    animer(D, nom, titre, S, mn, activite, 0, None, consigne, etape, not guide)
def manipuler(D, n, mn): animer(D, f'S{n:02d}', *MANIP[n], mn, 'Manipulation')
def posee(D, n, G, mn):
    k = 0
    for i, (t, S) in enumerate(G): animer(D, f'P{n:02d}', t, S, mn if i == 0 else None, 'Technique opératoire', k, 2, 'Réponds à la question avant l\'animation.'); k += len(S)
def exemples(D, n):
    Q, crit = EC[n]
    def f(d):
        V = []
        for i, (t, ok, rs) in enumerate(Q):
            x, y = 48 + (i % 2) * 598, 168 + (i // 2) * 186; c, fo = (VERT, VERTC) if ok else (ROUGE, ROUGEC); a = d.carte(x, y, 586, 174, nom=f'Affirmation {i + 1} (cliquer pour la réponse)'); d.pastille(x + 14, y + 14, 'abcd'[i], 16); d.texte(x + 58, y + 8, 512, 84, t, ajuste(t, 500, 78, 27), True, an='m', nom=f'Affirmation {i + 1} : texte')
            g = [d.forme(F.ROUNDED_RECTANGLE, x + 14, y + 98, 558, 64, fo, c, rs, ajuste(rs, 470, 56, 21, gras=False), al='g', ray=14, nom=f'Raison {i + 1}', marge=(0, 2)), d.pastille(x + 22, y + 109, '✓' if ok else '✗', 21, c, pt=22, nom='Juste' if ok else 'Faux')]; g[0].text_frame.margin_left = Emu(64 * PX); V.append((a, g, ok))
        for a, g, _ in V:
            if not D.etats: d.entre(g, 'fondu', 0, 400, ou=d.au_clic_sur(a))
        d.clics[0].update(fais='Lire les quatre affirmations. Pour chacune : pouce levé si c\'est vrai, pouce baissé si c\'est faux. Cliquer sur une carte montre sa réponse, dans l\'ordre choisi par la classe.', dis='Vrai ou faux ? Pouce levé, pouce baissé.', rep=' ; '.join(f'{"abcd"[i]} {"vrai" if o else "faux"}' for i, (_, o, _) in enumerate(Q)) + '.')
        d.clic('Toutes les réponses apparaissent (sans souris, ce clic suffit).', 'Qui corrige une phrase fausse ?', ' '.join(f'{"abcd"[i]}. {rs}' for i, (_, _, rs) in enumerate(Q))); [d.entre(g, 'fondu', i * 150, 400) for i, (_, g, _) in enumerate(V)]
        d.clic('Ce qu\'il faut toujours vérifier apparaît.', 'Comment savoir si c\'est juste ?', crit); d.entre([d.forme(F.ROUNDED_RECTANGLE, 48, 546, 1184, 82, 'FFF3C4', ORF, crit, ajuste(crit, 1050, 66, 26), True, BRUN, ray=16, nom='Critère', marge=(76, 4)), d.image('p-ampoule', 66, 567, 40, 40, 'Ampoule')], 'gauche', 0, 600)
    D.diapo(f, titre='Vrai ou faux ?', etape=3, minutes=2, activite='Exemples et contre-exemples', consigne='Pouce levé si c\'est vrai, pouce baissé si c\'est faux.')
def schema(d, x, y, w, h, S):
    """Schéma en barres : (objets du schéma, objets « ? » à retirer, objets de la réponse)."""
    parts, tot = S; hb = h * .42; som = sum(p[1] for p in parts); X = x; base, q, r = [], [], []; pal = lambda t, X, W, c: d.texte(X, y, W, hb, t, ajuste(t, W - 4, hb - 6, 22, 9), True, c, 'c', 'm', nom=f'Étiquette {t}')
    for l, p, c, *rv in parts:
        W = w * p / som; base.append([d.forme(F.RECTANGLE, X, y, W, hb, c, ENCRE, nom=f'Partie {l}', ep=1.75)]); rv = rv[0] if rv else None
        if l: z = pal(l, X, W, ENCRE); base[-1].append(z); (q.append(z) if rv else None)
        if rv: r.append(pal(rv, X, W, VERT))
        X += W
    yb = y + hb + 6; ac = [d.trace([(x, yb), (x, yb + 9), (x + w, yb + 9), (x + w, yb)], BRUN, 2.5, 'Accolade'), d.trace([(x + w / 2, yb + 9), (x + w / 2, yb + 17)], BRUN, 2.5, 'Accolade')]; pt = lambda t, c: d.texte(x, yb + 17, w, h - hb - 23, t, ajuste(t, w - 10, h - hb - 25, 23, 11), True, c, 'c', 'm', nom=f'Total : {t}'); t0 = pt(tot[0], BRUN); base.append(ac + [t0])
    if len(tot) > 1: q.append(t0); r.append(pt(tot[1], VERT))
    return base, q, r
def montre_schema(d, base):
    t = 0
    for g in base: d.entre(g, 'gauche', t, 350); t += min(350, 1800 / len(base))
def reponse_schema(d, q, r, t=300):
    if q: d.sort(q, 'net', t)
    if r: d.entre(r, 'zoom', t, 500)
def construire(n, etats=False):
    z, p = Z[n], P[n]; code = code_(n); R = REGLES[n]; G_ = R.get('posee'); D = Deck(f'{code} - {z["t"]}', ETAPES_MA, f'Mathématiques, séance {n}' if n < 20 else f'Mathématiques, module {n - 20}', etats); D.entete = f'{code} · {z["t"]}'; S = z['sit']; M = z['modele']; pas = M.get('pas') if M['vis']['type'] not in ('op', 'sous', 'mult', 'mult2', 'div', 'addec') else poser_op(M['q']).pas
    CORR.clear(); CORR.update(corr_ops(n)); couverture(D, 'Mathématiques', n if n < 20 else f'Mathématiques · module {n - 20}', z['t'], z['obj'] + '.', p['couv'], 'Que voyez-vous ? Quand utilise-t-on ces nombres dans la vie ?' if n not in (8, 9, 14, 15, 16) and n < 20 else 'Que voyez-vous ? Où rencontre-t-on cela dans la vie ?', 'Réponses libres : au souk, à la maison, à l\'école.')
    page_guide(D, ['règles d\'avant, astuce, calcul mental', 'objectif, prérequis', 'problème, sens, matériel, technique', 'règle, mémoire, questions, erreurs', 'trois exercices guidés', 'fiche 2, puis correction', 'un problème à deux', 'règle redite, billet de sortie'], DUREES, f'ardoises, stylo vert, fiches 1 à 7, {z["mat"]}.', ['Un clic ou la flèche droite : l\'élément suivant apparaît.', 'Flèche gauche : l\'élément précédent revient.', 'Animations : lire la question, faire parler, puis cliquer. « Revoir » la montre encore.', *([] if langue.AR else ['Le bouton « عربي » affiche le problème en arabe, puis le cache.']), 'Les chronomètres et la cloche se lancent seuls après le clic.', 'Un clic avant la fin du chronomètre passe à la correction.', 'Les paroles et les réponses attendues sont dans les notes de chaque diapositive.'], ETAPES_MA); rappel(D, R['rappel'])
    C = z['cm']
    def astuce(d):
        d.image('maitre_parle', 56, 178, 220, 230, 'Le maître'); d.bulle(310, 176, 920, 120, C['regle'], (270, 290), ajuste(C['regle'], 870, 96, 30), BRUN); d.clics[0].update(fais='L\'astuce est affichée.', dis='Qui lit l\'astuce ?', rep=C['regle']); a = d.carte(310, 326, 920, 84, OR, BRUN, nom='Exemple'); b = d.texte(330, 326, 880, 84, C['ex'][0], 38, True, BRUN, 'c', 'm', nom='Calcul'); d.clic('Le calcul d\'exemple apparaît.', f'Comment calculer {C["ex"][0]} ?'); d.entre([a, b], 'fondu')
        for i, e in enumerate(C['ex'][1:]): y = 430 + i * 96; der = i == len(C['ex']) - 2; g = [d.forme(F.ROUNDED_RECTANGLE, 440, y, 660, 82, VERTC if der else BLANC, VERT if der else 'E3D3C3', e, ajuste(e, 600, 60, 34), True, VERT if der else ENCRE, ray=16, nom=f'Étape {i + 1}'), d.pastille(384, y + 24, i + 1)]; d.clic(f'L\'étape {i + 1} apparaît.', 'Que fait-on ensuite ?' if i else 'Que fait-on d\'abord ?', e); d.entre(g, 'gauche', 0, 500)
    D.diapo(astuce, titre='Une astuce pour calculer vite', etape=0, minutes=2, activite='Astuce de calcul', consigne='Lis l\'astuce et suis l\'exemple.')
    def mental(d):
        for i, (q, r) in enumerate(C['items']):
            x, y = 48 + (i % 2) * 432, 168 + (i // 2) * 156; d.carte(x, y, 420, 144, nom=f'Carte {i + 1}'); d.pastille(x + 12, y + 12, i + 1, 15, pt=13); sg = signe(q); a = d.texte(x + 50, y + 8, 356, 62, sg, ajuste(sg, 350, 50, 30), True, al='c', an='m', nom=f'Calcul {i + 1}'); b = d.forme(F.ROUNDED_RECTANGLE, x + 110, y + 78, 200, 54, VERTC, VERT, rep(r), 28, True, VERT, ray=14, nom=f'Réponse {i + 1}')
            d.clic(f'Le calcul {i + 1} apparaît. Les élèves ont dix secondes, puis la cloche sonne.', 'Écrivez le résultat sur l\'ardoise.' if i == 0 else '', ''); 
            if i: d.sort(av, 'net')
            d.entre(a, 'fondu'); d.chrono(1072, 330, 118, 0, 10, 1, etiq='J\'écris'); av = d.dernier_chrono
            d.clic(f'La réponse {i + 1} apparaît.', 'Ardoises levées ! Comment as-tu fait ?', f'{q.replace("…", rep(r)) if "…" in q else q + " = " + rep(r)}'); d.entre(b, 'zoom')
    D.diapo(mental, titre='Calcul mental', etape=0, minutes=5, activite='Calcul mental', consigne='Calcule, écris sur l\'ardoise, lève à la cloche.')
    objectif(D, f'Aujourd\'hui, tu vas {z["obj"]}.', [('p-oeil', 'Je regarde comment faire, étape par étape.'), ('p-duo', 'Je calcule avec la classe, puis avec mon voisin.'), ('p-stylo', 'Je m\'entraîne seul sur ma fiche.')], 'dire la règle, l\'expliquer et réussir seul le billet de sortie.', mn=1)
    def prereq(d):
        q, r = z['pre']; d.carte(48, 176, 800, 190); d.texte(76, 186, 744, 170, q, ajuste(q, 730, 150, 36), True, al='c', an='m', nom='Question'); d.image('p-stylo', 1052, 540, 40, 40, 'Ardoise') if False else None
        d.clic('Vingt secondes pour répondre sur l\'ardoise. La cloche sonne.', q, ''); d.chrono(1060, 300, 118, 0, 20, 1, etiq='J\'écris'); d.clic('La réponse apparaît.', 'Ardoises levées !', r); d.entre(bandeau(d, 48, 392, 800, 100, r, pt=38, nom='Réponse'), 'gauche', 0, 600)
        t = 'Plus de quatre erreurs dans le groupe ? On refait l\'exemple ensemble avant de continuer.'; d.entre(d.forme(F.ROUNDED_RECTANGLE, 48, 520, 1184, 84, OR, BRUN, t, 21, True, BRUN, ray=16, nom='Conseil'), 'fondu', 700)
    D.diapo(prereq, titre='Je vérifie ce que je sais', etape=1, minutes=2, activite='Prérequis à l\'ardoise', consigne='Réponds sur l\'ardoise, puis lève-la à la cloche.')
    def situation(d):
        d.carte(48, 168, 760, 210); d.texte(76, 176, 704, 194, S['txt'], ajuste(S['txt'], 696, 180, 27, gras=False), an='m', nom='Problème'); d.forme(F.ROUNDED_RECTANGLE, 830, 168, 402, 210, OR, None, ray=20, nom='Fond'); w = 402 / len(p['sit']); [d.image(om(i), 838 + j * w, 184, w - 16, 178, 'Illustration du problème') for j, i in enumerate(p['sit'])]
        if not langue.AR:
            bt = d.forme(F.ROUNDED_RECTANGLE, 690, 128, 118, 34, TEAL, None, 'عربي', 16, True, BLANC, ray=.5, nom='Bouton : texte en arabe'); a = arabe(d.forme(F.ROUNDED_RECTANGLE, 48, 168, 760, 210, 'FFFDF7', TEAL, S['ar'], 26, False, ENCRE, 'd', ray=16, ep=2.5, nom='Problème en arabe', marge=(26, 6))); e = d.au_clic_sur(bt); d.entre(a, 'fondu', 0, 300, ou=e); d.sort(a, 'fondu', 12000, 300, ou=e)
        cher = ' '.join(x.strip() for x in phrases(S['txt']) if '?' in x) or phrases(S['txt'])[-1].strip(); K = [('Je cherche', cher, TEAL), ('J\'estime', S['est'], ORANGE), ('Je choisis', S['op'], BRUN)]
        Q = [('Que cherche-t-on ?', cher), ('Sans calculer, quel est l\'ordre de grandeur ?', S['est']), ('Quel calcul ou quelle méthode choisir ?', S['op'])]
        for i, (t, v, c) in enumerate(K): x = 48 + i * 400; g = [d.carte(x, 400, 384, 214, nom=t), d.etiquette(x + 16, 414, t, c, pt=17, h=34), d.texte(x + 20, 456, 344, 150, v, ajuste(v, 336, 140, 26 if i < 2 else 32), i == 2, ENCRE if i < 2 else BRUN, 'c', 'm', nom=f'{t} : texte')]; d.clic(f'« {t} » apparaît.', Q[i][0], Q[i][1]); d.entre(g, 'fondu')
        d.clics[0].update(fais='Lire le problème deux fois. Un élève le raconte avec ses mots.', dis='Que sait-on dans cette histoire ?', rep=' '.join(phrases(S['txt'])[:-1]).strip() or S['txt'])
    D.diapo(situation, titre='Je cherche', etape=2, minutes=3, activite='Problème de départ', consigne='Écoute l\'histoire et trouve la question.')
    if 'sens' in R: sens(D, R['sens'])
    elif 'vocab' in R: vocab(D, R['vocab'])
    manipuler(D, n, 4 if G_ else 8)
    if G_: posee(D, n, G_, 7)
    def modele(d):
        phases(d, 2)
        d.carte(48, 168, 600, 462, nom='Zone de calcul'); T0 = ToilePPT(d, 0, 0, 1); w, h = dims(z); tit = largeur(M['q'], 24, True) < 560; k = min(1.45, 550 / w, 350 / h); oh = 30 * k if M['vis']['type'] not in ('div',) and M['vis']['type'] in ('op', 'sous', 'mult', 'mult2', 'addec') else 0
        d.texte(64, 174, 568, 46, M['q'], ajuste(M['q'], 560, 40, 24), True, BRUN, 'c', 'm', nom='Calcul à faire'); _, _, G = visuel(animee(d, 48 + (600 - w * k) / 2, 226 + oh + (400 - oh - h * k) / 2, k), z); r = pas_a_pas(d, pas, 668, 168, 564, 372, G, M['rep']); b = bandeau(d, 668, 548, 564, 84, M['rep'], pt=24, nom='Réponse'); d.clic('La réponse complète apparaît.', 'Le résultat est-il proche de l\'estimation ?' if re.search(r'\d.*=', S['est']) else 'Qui redit les étapes ?', M['rep']); 
        if r: d.entre(r, 'fondu')
        d.entre(b, 'zoom', 200); d.clics[0].update(fais='Un élève dicte l\'étape, la classe confirme, puis cliquer.', dis='À vous de dicter. Quelle est la première étape ?', rep='')
    D.diapo(modele, titre='Je dicte les étapes', etape=2, minutes=2 if G_ else 5, activite='Étapes redites', consigne='Dis l\'étape avant de la voir.')
    def illus(d, x, y, w, h): W, H = dims(z); k = min(1.1, w / W, h / H); visuel(ToilePPT(d, x + (w - W * k) / 2, y + (h - H * k) / 2, k), z)
    je_retiens(D, R, illus); memorise(D, R); compris(D, R); exemples(D, n); E = z['err']
    def erreur(d):
        d.image('samir', 60, 176, 170, 180, 'Un élève'); d.carte(250, 172, 560, 110); d.texte(270, 178, 520, 98, E['q'], ajuste(E['q'], 510, 90, 34), True, al='c', an='m', nom='Question'); f_ = d.forme(F.ROUNDED_RECTANGLE, 250, 296, 560, 84, ROUGEC, ROUGE, E['faux'], ajuste(E['faux'], 510, 64, 34), True, ROUGE, ray=16, nom='Réponse fausse')
        d.clic('Quarante secondes pour chercher à deux. La cloche sonne.', 'Un élève a répondu cela. Où est l\'erreur ?', ''); d.chrono(1050, 278, 98, 0, 40, 5, etiq='Je cherche à deux')
        d.clic('L\'explication apparaît.', 'Qui montre l\'endroit de l\'erreur ?', E['pourquoi']); d.entre([d.forme(F.ROUNDED_RECTANGLE, 48, 412, 1184, 92, 'FFF3C4', ORF, E['pourquoi'], ajuste(E['pourquoi'], 1060, 76, 25, gras=False), ray=16, nom='Explication', marge=(76, 4)), d.image('p-ampoule', 66, 438, 40, 40, 'Ampoule')], 'fondu')
        d.clic('La bonne réponse apparaît.', 'Quelle est la bonne réponse ?', E['juste']); d.entre(bandeau(d, 48, 522, 1184, 92, E['juste'], pt=34, nom='Bonne réponse'), 'gauche', 0, 600)
    D.diapo(erreur, titre='Où est l\'erreur ?', etape=3, minutes=2, activite='Erreur à trouver', consigne='Cherche l\'erreur avec ton voisin.'); 
    if noms_corr(n, 'e'): corriger(D, noms_corr(n, 'e')[0], 'L\'erreur corrigée', None, 'Erreur à trouver', 3)
    remediation(D, R['remed'])
    for i, (q, r) in enumerate(z['guide']):
        if f'C{n:02d}g{i + 1}' in CORR:
            mode = [('p-groupe', 'Avec la classe', 45), ('p-duo', 'À deux', 60), ('p-seul', 'Seul', 60)][i]; cons = (['Cherche, puis explique à la classe.', 'Un élève cherche, l\'autre vérifie.', 'Cherche seul, sans regarder ton voisin.'] if 'meth' in R else ['Pose et calcule. Explique à la classe.', 'Un élève calcule, l\'autre vérifie.', 'Calcule seul, sans regarder ton voisin.'])[i]
            def exo_(d):
                d.forme(F.ROUNDED_RECTANGLE, 1012, 108, 220, 42, TEAL, None, mode[1], 18, True, BLANC, ray=.5, nom='Façon de travailler', marge=(4, 2)); d.carte(48, 168, 800, 300, nom='Exercice'); d.etiquette(72, 186, f'Exercice {i + 1}', BRUN, pt=20, h=40); gr = n == 18 and i == 0; qa = {(8, 0): '1 part prise sur 3 : quelle fraction ?', (8, 2): '4 parts coloriées sur 9 : quelle fraction ?', (16, 1): 'Deux droites gardent la même distance. Comment sont-elles ?', (16, 2): 'Un triangle a un angle droit. Quel est son nom ?', (18, 2): 'J\'ai 100 DH. J\'achète 2 livres à 35 DH. Combien reste-t-il ?'}.get((n, i), signe(q)); cp = re.match(r'(Compare|Décompose|Écris) : (.+)', qa); lg = max(cp.groups(), key=len) if cp else qa; d.texte(72, 236, 300 if gr else 752, 210, [cp[1] + ' :', cp[2]] if cp else qa, min(56, ajuste(lg, 740, 90, 56)) if cp else ajuste(qa, 290 if gr else 720, 180, 30 if gr else 72 if len(qa) < 24 else 52), True, BRUN, 'c', 'm', nom='Énoncé')
                if gr: w_, h_, _ = dessin(Muette(), *DESSINS[n][i]); k_ = min(440 / w_, 270 / h_); dessin(ToilePPT(d, 390 + (440 - w_ * k_) / 2, 184 + (270 - h_ * k_) / 2, k_), *DESSINS[n][i])
                g = [bandeau(d, 48 + k * 272, 490, 256, 120, t, OR, BRUN, 23, nom=f'Rappel {k + 1}') for k, t in enumerate(['1. Je pense à un objet connu.', '2. Je compare les masses.', '3. Je choisis l\'unité.'] if (n, i) == (13, 2) else ['1. Je prends la règle.', '2. Je mesure l\'écart à deux endroits.', '3. Je compare.'] if (n, i) == (16, 1) else R['methg'][i] if i in R.get('methg', {}) else R.get('meth', ['1. Je pose l\'opération.', '2. Je calcule rang par rang.', '3. Je lis le résultat.']))]
                d.clic(f'Les élèves cherchent {mode[1].lower()} pendant {mode[2]} secondes. La cloche sonne. Ensuite, passer à la correction.', signe(q), rep(r)); d.chrono(1048, 330, 140, 0, mode[2], 5, etiq='Je cherche')
            D.diapo(exo_, titre=['On calcule ensemble', 'À deux', 'À toi, sur l\'ardoise'][i], etape=4, minutes=[4, 3, 3][i], activite='Exercices guidés', consigne=cons); corriger(D, f'C{n:02d}g{i + 1}', f'Correction : {signe(q) if autre(CORR[f"C{n:02d}g{i + 1}"]) else signe(q).replace(" = …", "")}', None, 'Correction guidée', 4, guide=i == 0); continue
        def guide_(d):
            O = poser_op(q); mode = [('p-groupe', 'Avec la classe', 45), ('p-duo', 'À deux', 60), ('p-seul', 'Seul', 60)][i]; d.forme(F.ROUNDED_RECTANGLE, 1012, 108, 220, 42, TEAL, None, mode[1], 18, True, BLANC, ray=.5, nom='Façon de travailler', marge=(4, 2)); sg = signe(q)
            d.carte(48, 168, 600, 462, nom='Zone de calcul'); qz = d.texte(70, 180, 556, 150 if not O else 56, sg, ajuste(sg, 540, 140 if not O else 50, 34), True, BRUN, 'c', 'm', nom='Question'); d.clic(f'Les élèves cherchent {mode[1].lower()} pendant {mode[2]} secondes. La cloche sonne.', sg, ''); ce = 456; d.chrono(348, ce, 118, 0, mode[2], 5, etiq='Je cherche'); cr = d.dernier_chrono
            if O:
                w, h = taille(O); k = min(1.4, 540 / w, 360 / h); G = dessiner(animee(d, 48 + (600 - w * k) / 2, 240 + (386 - h * k) / 2, k), O); pp = O.pas
            else:
                w, h, _ = dessin(Muette(), *DESSINS[n][i]); k = min(1.02, 270 / h); G, pp = {0: dessin(ToilePPT(d, 48 + (600 - w * k) / 2, 346 + (274 - h * k) / 2, k), *DESSINS[n][i])[2]}, p['G'][i]
            c0 = len(d.clics); 
            d.clic('L\'énoncé posé apparaît : la correction commence.' if O else 'Un dessin apparaît : la correction commence.', 'Qui propose une première étape ?', ''); d.sort(cr, 'net'); d.entre(G.pop(0), 'fondu')
            pas_a_pas(d, pp, 668, 168, 564, 372, G, r); rr = rep(r); d.clic('La réponse apparaît. Les élèves corrigent en vert.', 'Qui a trouvé ?', rr + (f'. Je vérifie : {O.verif}' if O and hasattr(O, 'verif') else '')); d.entre(bandeau(d, 668, 548, 564, 84, rr + (f'   (je vérifie : {O.verif})' if O and hasattr(O, 'verif') else ''), pt=34, nom='Réponse'), 'zoom')
        D.diapo(guide_, titre=['On calcule ensemble', 'À deux', 'À toi, sur l\'ardoise'][i], etape=4, minutes=[4, 3, 3][i], activite='Exercices guidés', consigne=['Explique chaque étape à la classe.', 'Un élève calcule, l\'autre vérifie.', 'Calcule seul, puis compare.'][i])
    EX = {k: [f'{"abcd"[i]}. {q}' for i, (q, r) in enumerate(z[k])] for k in 'ABC'}; EX = {k: v if all(len(t) < (25 if n < 20 else 22) for t in v) else dict(A='Les calculs sont préparés. Je suis la règle.', B='Je fais quatre exercices et un problème.', C='Je cherche des exercices plus difficiles.')[k] for k, v in EX.items()}
    seul(D, [('2A', 'Avec aide', EX['A'], 'lila', TEAL), ('2B', 'Commun', EX['B'], 'amine', BRUN), ('2C', 'Défi', EX['C'], 'salma', ORANGE)], 'Quand j\'ai fini : je vérifie chaque réponse, puis j\'invente un problème pour mon voisin.', 10, etape=5)
    def corr(d):
        for i, (q, r) in enumerate(z['B']): carte_exo(d, 48 + (i % 2) * 598, 164 + (i // 2) * 238, 586, 230, i, q, r, explic(n, 'B', i))
    if all(f'C{n:02d}b{i + 1}' in CORR for i in range(len(z['B']))):
        for i, (q, r) in enumerate(z['B']): tl = f'Fiche 2B, exercice {"abcd"[i]} : {q}'; long_ = largeur(tl, 30, True, True) > 1184; corriger(D, f'C{n:02d}b{i + 1}', tl if not long_ else tl.split(' :')[0], 5 if i == 0 else None, 'Correction', 5, *([q] if long_ else []))
    else: D.diapo(corr, titre='Je corrige la fiche 2B', etape=5, minutes=5, activite='Correction', consigne='Compare, puis corrige en vert.')
    PO = [k for k in noms_corr(n, 'p')]
    def corrpb(d, part=0):
        q, r = z['pb']['B']; ph = phrases(r); cal, ans = (' '.join(x.strip() for x in ph[:-1]), ph[-1].strip()) if len(ph) > 1 else ('', r); cal, ans, _ = PBX.get((n, 'B'), (cal, ans, 0)); hp = 122 if SCH.get(n, {}).get('pb') else 140; d.carte(48, 168, 1184, hp); d.texte(76, 172, 1128, hp - 8, q, ajuste(q, 1110, hp - 20, 27, gras=False), an='m', nom='Problème'); L_ = [('Je cherche', ' '.join(x.strip() for x in phrases(q) if '?' in x) or phrases(q)[-1].strip(), TEAL), ('Je vérifie' if n == 16 else 'Je calcule', cal, BRUN), ('Je réponds', ans, VERT)]; L_ = [l for l in L_ if l[1]]; sc = SCH.get(n, {}).get('pb'); haut = 56 if sc else 72; Y = [298, 480, 544] if sc else [320, 400, 480]; Y = Y if len(L_) == 3 else [Y[0], Y[2]]
        if sc: base, sq, sr = schema(d, 250, 366, 960, 100, sc); cs = [d.carte(48, 362, 1184, 108, nom='Je dessine'), d.etiquette(66, 397, 'Je dessine', ORANGE, pt=18, h=38)]; ref = base[0][0]._element; [ref.addprevious(k._element) for k in cs]
        for i, (t, v, c) in enumerate(L_):
            if part == 1 and i: break
            y = Y[i]; g = [d.carte(48, y, 1184, haut, nom=t), d.etiquette(66, y + haut / 2 - 19, t, c, pt=18, h=38), d.texte(250, y + 2, 960, haut - 4, v, ajuste(v, 940, haut - 8, 26), i > 0, c if i else ENCRE, an='m', nom=f'{t} : texte')]; d.clic(f'« {t} » apparaît.', ['Quelle est la question ?', 'Quel calcul as-tu fait ?', 'Qui dit la phrase réponse ?'][i], v); d.entre(g, 'gauche', 0, 500)
            if sc and i == 0: d.clic('Le schéma se construit : une partie après l\'autre, puis le tout.', 'Quelles parties connaît-on ? Que cherche-t-on ?', 'On montre les parties et le tout avec le doigt.'); d.entre(cs, 'fondu', 0, 300); montre_schema(d, base)
            if sc and i == len(L_) - 1: reponse_schema(d, sq, sr)
        if part == 1:
            if sc: [z_._element.getparent().remove(z_._element) for z_ in sr]
            c0 = CORR[PO[0]]; ch = R['pbm'] if 'pbm' in R else f'{fr(nb(c0[1]))} {c0[0]} {fr(nb(c0[2]))}'; et = 'Quelle opération ?  ' + ch if 'pbm' not in R else ch; y = 490 if sc else 420; g = [d.carte(48, y, 1184, 90, OR, BRUN, nom='Je choisis'), d.etiquette(66, y + 26, 'Je choisis', BRUN, pt=18, h=38), d.texte(250, y + 2, 960, 86, et, ajuste(et, 940, 78, 32), True, BRUN, an='m', nom='Opération choisie')]; d.clic('La méthode choisie apparaît. Ensuite, on l\'applique avec l\'animation.' if 'pbm' in R else 'L\'opération choisie apparaît. Ensuite, on la pose et on la calcule.', 'Comment chercher ? Pourquoi ?' if 'pbm' in R else 'Quelle opération faut-il faire ? Pourquoi ?', ch); d.entre(g, 'gauche', 0, 500); return
        t = 'Je compte mes réponses justes de la fiche 2. Objectif atteint : 3 sur 4 ou plus.'; d.clic('Le seuil de réussite apparaît. Relever le nombre de réponses justes sur la grille (fiche 7).', 'Combien de réponses justes sur les quatre exercices ? En 2C, comptez aussi le problème.', '3 réponses justes sur 4 ou plus.'); d.entre(d.forme(F.ROUNDED_RECTANGLE, 48, 610 if sc else 566, 1184, 46 if sc else 66, OR, BRUN, t, 21 if sc else 23, True, BRUN, ray=16, nom='Seuil de réussite'), 'fondu')
    if PO:
        D.diapo(lambda d: corrpb(d, 1), titre='Je corrige le problème', etape=5, minutes=3, activite='Correction du problème', consigne='Trouve la question, puis choisis la méthode.')
        for k, nom in enumerate(PO): corriger(D, nom, ('Je cherche la réponse' if autre(CORR[nom]) else 'Je calcule') + (f' : étape {k + 1}' if len(PO) > 1 else ''), None, 'Correction du problème', 5)
    D.diapo(corrpb, titre='Je corrige le problème' if not PO else 'J\'écris la phrase réponse', etape=5, minutes=None if PO else 3, activite='Correction du problème', consigne='Vérifie le calcul et la phrase réponse.')
    VO = noms_corr(n, 'v')
    def vie(d, part=0):
        q, r, ind = z['reinv']; d.carte(48, 168, 700, 200); d.texte(74, 174, 648, 188, q, ajuste(q, 640, 176, 27, gras=False), an='m', nom='Problème'); d.forme(F.ROUNDED_RECTANGLE, 768, 168, 270, 200, OR, None, ray=20, nom='Fond'); im = p['vie'][:2]; w = 262 / len(im); [d.image(om(x), 772 + j * w, 184, w - 6, 168, 'Illustration') for j, x in enumerate(im)]
        if part < 2: d.clic('Trois minutes à deux sur la fiche 3. La cloche sonne.', 'Dessinez, calculez, puis écrivez une phrase.', ''); d.chrono(1140, 262, 84, 0, 180, 10, mode='ms', etiq='Fiche 3, à deux')
        else: d.image('p-duo', 1090, 212, 100, 100, 'À deux')
        sc = SCH.get(n, {}).get('vie'); wi = 480 if sc else 1184; hi = 136 if sc else 84; yi = 380 if sc else 400
        if part < 2: d.clic('Un indice apparaît' + (', puis le schéma se construit.' if sc else '.'), 'Voici un indice.' + (' Quelles parties connaît-on ?' if sc else ''), ind)
        ind_ = [d.forme(F.ROUNDED_RECTANGLE, 48, yi, wi, hi, 'FFF3C4', ORF, ind, ajuste(ind, wi - 112, hi - 16, 25, gras=False), al='g' if sc else 'c', ray=16, nom='Indice', marge=(76, 4) if not sc else (62, 4)), d.image('p-ampoule', 62, yi + hi / 2 - 20, 40, 40, 'Ampoule')]
        if part < 2: d.entre(ind_, 'fondu')
        if sc:
            fs = d.carte(540, yi, 692, hi, nom='Fond du schéma'); base, sq, sr = schema(d, 562, yi + 12, 648, hi - 20, sc)
            if part < 2: d.entre(fs, 'fondu', 300, 300); montre_schema(d, base)
        if part == 1:
            if sc: [z._element.getparent().remove(z._element) for z in sr]
            return
        d.clic('La solution apparaît.', 'Quel groupe explique sa méthode ?', r); d.entre(bandeau(d, 48, 530 if sc else 504, 1184, 100 if sc else 112, r, pt=29, nom='Solution'), 'gauche', 0, 700)
        if sc: reponse_schema(d, sq, sr)
    if VO:
        D.diapo(lambda d: vie(d, 1), titre='Dans la vie', etape=6, minutes=6, activite='Problème de la vie', consigne='Cherche avec ton voisin et prépare une phrase réponse.')
        for nom in VO: corriger(D, nom, 'Je cherche la réponse' if autre(CORR[nom]) else 'Je calcule', None, 'Problème de la vie', 6)
    D.diapo(lambda d: vie(d, 2 if VO else 0), titre='Dans la vie' if not VO else 'Je réponds à la question', etape=6, minutes=None if VO else 6, activite='Problème de la vie', consigne='Cherche avec ton voisin et prépare une phrase réponse.')
    retiens(D, z['retenir'], p['mots'], 2, 7, 'Je redis la règle'); SO = noms_corr(n, 's'); billet(D, [(signe(q), rep(r)) for q, r in z['billet']], 'Deux réponses justes : bravo !', 'C\'est votre billet de sortie. Travaillez seuls.', etape=7, corriges=(lambda: [corriger(D, nom, f'Correction du billet, question {nom[-1]}', None, 'Évaluation', 7) for nom in SO]) if SO else None); bravo(D, etape=7); controler(D, DUREES); return D
class Muette:
    """Toile qui ne dessine rien : sert à connaître la taille d'un dessin."""
    k = 1; anime = False
    def __getattr__(s, _): return lambda *a, **k: None
def dims(z): return visuel(Muette(), z)[:2]
if __name__ == '__main__':
    n, out = int(sys.argv[1]), sys.argv[2]; os.makedirs(out, exist_ok=True); D = construire(n); D.sauver(f'{out}/{code_(n)}.pptx'); print('MA', n, 'diapositives', len(D.diapos), 'clics', sum(len(d.clics) - 1 for d in D.diapos))
    if len(sys.argv) > 3: construire(n, True).sauver(f'{out}/etats.pptx'); i = 0; fin = [(i := i + len(d.clics)) for d in D.diapos if not getattr(d, 'cachee', False)]; open(f'{out}/fin.txt', 'w').write(' '.join(map(str, fin)))
