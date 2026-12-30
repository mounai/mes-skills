"""Diapositives de la règle : rappel, sens et vocabulaire, « Je retiens », effacement progressif, vérification, autre représentation."""
from commun_ppt import *
from calcul import *
ETAPES_MA = ['Rappel', 'Objectif', 'Je découvre', 'Je retiens', 'Ensemble', 'Seul', 'Dans la vie', 'Bilan']; DUREES = [10, 3, 20, 14, 10, 18, 6, 9]
def rappel(D, R, mn=3):
    def f(d):
        for i, (p, m) in enumerate(R):
            y = 174 + i * 152; d.carte(48, y, 1184, 138, nom=f'Rappel {i + 1}'); d.pastille(66, y + 51, i + 1, 18); fin = '.' if m[-1] not in '.?!' else ''; T_ = lambda x, c: [[(p + ' ', {}), (x, {'gras': True, 'coul': c, 'sou': c == VERT}), (fin, {})]]
            a = d.texte(126, y + 4, 1080, 130, T_('……………', ORANGE), 32, an='m', nom=f'Phrase à trou {i + 1}'); b = d.texte(126, y + 4, 1080, 130, T_(m, VERT), 32, an='m', nom=f'Phrase complète {i + 1}'); d.clic(f'La phrase {i + 1} se complète, après la réponse sur l\'ardoise.', p + '… ?', p + ' ' + m + fin); d.sort(a, 'net'); d.entre(b, 'fondu')
        d.clics[0].update(fais='Les phrases à trou sont affichées. Dix secondes de réflexion, sans cahier.', dis='Qui se souvient ? Écrivez le mot sur l\'ardoise.', rep='')
    D.diapo(f, titre='Je me souviens', etape=0, minutes=mn, activite='Rappel des règles', consigne='Complète de mémoire, sur l\'ardoise.')
def sens(D, S, mn=4):
    def f(d):
        for j, (im, a, b, t, *mo) in enumerate(S['situations']):
            mo = mo[0] if mo else 'plus'; y = 168 + j * 162; g = [d.carte(48, y, 500, 150, nom=f'Situation {j + 1}')]; tx = d.texte(66, y + 82, 466, 62, t, ajuste(t, 460, 56, 22), True, BRUN, an='m', nom=f'Situation {j + 1} : texte'); ob = lambda x, w=38, yy=y + 12, h=60: d.image(om(im), x, yy, w, h, im)
            if mo == 'plus':
                g += [ob(62 + i * 40) for i in range(a)]; h = [ob(372 + i * 40) for i in range(b)]; d.clic(f'La situation {j + 1} apparaît, puis les deux groupes se rapprochent.', 'Que se passe-t-il ?', t); d.entre(g + h, 'fondu', 0, 400)
                for o in h: x0, y0 = o.left / PX, o.top / PX; d.chemin(o, [(x0, y0), (x0 - 92, y0)], 900, 900, (x0, y0))
            elif mo == 'moins':                      # a objets, b s'en vont
                g += [ob(62 + i * 40) for i in range(a - b)]; h = [ob(62 + i * 40) for i in range(a - b, a)]; d.clic(f'La situation {j + 1} apparaît, puis une partie s\'en va.', 'Que se passe-t-il ?', t); d.entre(g + h, 'fondu', 0, 400)
                for o in h: x0, y0 = o.left / PX, o.top / PX; d.chemin(o, [(x0, y0), (x0 + 110, y0)], 900, 900, (x0, y0)); d.sort(o, 'fondu', 1900, 400)
            else:                                    # a groupes de b objets
                w = 468 / a; d.clic(f'La situation {j + 1} apparaît, puis les groupes arrivent un par un.', 'Que se passe-t-il ?', t); d.entre(g, 'fondu', 0, 400); s_ = min(30, (w - 22) / min(b, 3)); l_ = -(-b // 3)
                for k in range(a): X = 64 + k * w; f_ = [d.forme(F.ROUNDED_RECTANGLE, X, y + 10, w - 10, 70, OR if mo == 'groupes' else TEALC, BRUN if mo == 'groupes' else TEAL, ray=12, ep=1.5, nom=f'Groupe {k + 1}')] + [ob(X + (w - 10 - s_ * min(b, 3)) / 2 + (i % 3) * s_, s_ - 2, y + 45 - l_ * 15 + (i // 3) * 30, 28) for i in range(b)]; d.entre(f_, 'fondu', 400 + k * 400, 350)
            d.entre(tx, 'fondu', 1900 if mo in ('plus', 'moins') else 500 + a * 400)
        d.carte(566, 168, 666, 312, nom='Écriture'); pe = 60
        while True:
            ws = [max(largeur(n, 17, True) + 22, 84, largeur(t, pe, True) + 12) if t[0].isalnum() else 48 for t, n, _ in S['expr']]
            if sum(ws) + 8 * (len(ws) - 1) <= 640 or pe < 30: break
            pe -= 2
        bl = d.bloc(); bl.__enter__(); tot = sum(ws) + 8 * (len(ws) - 1); x = 566 + (666 - tot) / 2; pos = []
        for (t, n, c), w in zip(S['expr'], ws): pos.append((t, n, c, x, w)); x += w + 8
        E = [d.texte(x, 186, w, 100, t, pe, True, c, 'c', 'm', nom=f'Écriture : {t}') for t, n, c, x, w in pos]; d.clic('L\'écriture mathématique apparaît.', 'Comment l\'écrit-on ?', ' '.join(p[0] for p in pos)); d.entre(E, 'fondu')
        nb_ = [p for p in pos if p[0][0].isdigit()]; k = 0
        for grp, dis, rep_ in ((nb_[:-1], 'Comment s\'appellent ces nombres ?', S['dire'][1]), (nb_[-1:], 'Comment s\'appelle le résultat ?', S['dire'][2])):
            d.clic('Les noms apparaissent.' if k == 0 else 'Le nom du résultat apparaît.', dis, rep_); k += 1
            for t, n, c, x, w in grp: d.entre([d.trace([(x + w / 2, 296), (x + w / 2, 330)], c, 3, f'Lien {n}'), d.forme(F.ROUNDED_RECTANGLE, x, 330, w, 54, BLANC, c, n, 17, True, c, ray=14, ep=2.5, nom=f'Nom : {n}', marge=(2, 2))], 'fondu')
        bl.__exit__(); q = d.forme(F.ROUNDED_RECTANGLE, 590, 402, 618, 62, OR, BRUN, [[('Elle répond à : ', {}), (S['question'], {'coul': ORANGE})]], ajuste('Elle répond à : ' + S['question'], 570, 40, 27), True, BRUN, ray=16, nom='Question'); d.clic('La question à laquelle l\'opération répond apparaît.', 'À quelle question répond-elle ?', S['question']); d.entre(q, 'zoom')
        p = S['propriete']; d.clic('La propriété apparaît.', S.get('qprop', 'Et si on change l\'ordre ?'), p); d.entre([d.forme(F.ROUNDED_RECTANGLE, 48, 500, 1184, 92, 'FFF3C4', ORF, p, ajuste(p, 1050, 76, 27), True, ENCRE, ray=16, nom='Propriété', marge=(76, 4)), d.image('p-ampoule', 66, 526, 40, 40, 'Ampoule')], 'gauche', 0, 600)
        d.clics[0].update(fais='Demander d\'abord ce que les élèves savent déjà.', dis=S['titre'], rep=S['dire'][0])
    D.diapo(f, titre=S['titre'], etape=2, minutes=mn, activite='Sens et vocabulaire', consigne='Regarde l\'histoire, puis nomme chaque nombre.')
def vocab(D, S, mn=4):
    """Séance sans opération : quatre mots, leur sens dit par la classe, puis un exemple."""
    def f(d):
        for i, (m, sens_, ex, c) in enumerate(S['lignes']):
            x, y = 48 + (i % 2) * 598, 168 + (i // 2) * 236; d.carte(x, y, 586, 224, nom=f'Mot {i + 1}'); d.forme(F.ROUNDED_RECTANGLE, x + 16, y + 14, 554, 58, c, None, m, 28, True, BLANC, ray=14, nom=f'Mot : {m}')
            a = d.texte(x + 22, y + 78, 542, 78, sens_, ajuste(sens_, 530, 72, 25), an='m', al='c', nom=f'{m} : sens'); b = d.forme(F.ROUNDED_RECTANGLE, x + 60, y + 160, 466, 52, OR, None, ex, ajuste(ex, 440, 44, 26), True, c, ray=14, nom=f'{m} : exemple', marge=(6, 2))
            d.clic(f'Le sens du mot « {m} » apparaît, puis un exemple.', f'« {maj1(m)} » : qui explique avec ses mots ?', f'{sens_} Exemple : {ex}.'); d.entre(a, 'fondu'); d.entre(b, 'zoom', 700)
        d.clics[0].update(fais='Les quatre mots sont affichés. Demander d\'abord ce que les élèves savent déjà.', dis='Quels mots connaissez-vous ?', rep='Réponses libres.')
    D.diapo(f, titre=S['titre'], etape=2, minutes=mn, activite='Sens et vocabulaire', consigne='Dis le sens de chaque mot, puis donne un exemple.')
maj1 = lambda t: t[0].upper() + t[1:]
def morceaux(p, niv, coul=TEAL):
    """Une phrase de règle : niveau 0 complète (mots clés en couleur), 1 = [mot] caché, 2 = [mot] et {mot} cachés."""
    out = []
    for t in re.split(r'(\[[^\]]*\]|\{[^}]*\})', p):
        if not t: continue
        k = 1 if t[0] == '[' else 2 if t[0] == '{' else 0; m = t[1:-1] if k else t; out.append((m, {}) if not k else (m, {'gras': True, 'coul': coul}) if niv < k else ('……' + '…' * max(1, len(m) // 3), {'gras': True, 'coul': ORANGE}))
    return out
nue = lambda p: re.sub(r'[\[\]{}]', '', p)
def bloc_regle(d, R, x, y, w, h, pt, niv, nom):
    return d.texte(x, y, w, h, [morceaux(p, niv) for p in R], pt, an='m', interl=1.25, nom=nom)
def formule(d, F_, x, y, w, h, cache, nom):
    """La forme écrite : mots visibles ou cases vides."""
    T_ = [t if not (k and cache) else '……' for t, k in F_]; pf = 30
    while True:
        ws = [max(largeur(t, pf, True) + 30, 90) if k else largeur(t, pf + 4, True) + 14 for t, k in F_]; tot = sum(ws) + 8 * (len(ws) - 1)
        if tot <= w or pf < 16: break
        pf -= 1
    X = x + (w - tot) / 2; g = []; bl = d.bloc(); ltr = AR and not any(ARA.search(tr(t, False)) for t, _ in F_); ltr and bl.__enter__()
    for (t, k), tx, W in zip(F_, T_, ws): c = VERT if k and t == F_[-1][0] else BRUN; g.append(d.forme(F.ROUNDED_RECTANGLE, X, y, W, h, BLANC, c, tx, pf, True, ORANGE if cache else c, ray=14, ep=2.5, nom=f'{nom} : {t}', marge=(2, 2)) if k else d.texte(X, y, W, h, t, pf + 4, True, ENCRE, 'c', 'm', nom=f'{nom} : {t}')); X += W + 8
    ltr and bl.__exit__(); return g
def je_retiens(D, R, illus, mn=2):
    """illus(d, x, y, w, h) dessine l'exemple, dans le cadre de droite."""
    P = R['regle']
    def f(d):
        d.forme(F.ROUNDED_RECTANGLE, 48, 178, 770, 330, 'FFFDF7', BRUN, ep=4, ray=20, nom='Cadre de la règle'); d.etiquette(76, 160, 'La règle', BRUN, pt=19, h=38); d.carte(838, 168, 394, 340, nom='Exemple'); illus(d, 850, 180, 370, 316)
        h = 290 / len(P); pt = min(ajuste(nue(p), 640, h - 14, 30) for p in P)
        for i, p in enumerate(P): y = 206 + i * h; g = [d.pastille(68, y + h / 2 - 17, i + 1), d.texte(120, y, 680, h - 4, [morceaux(p, 0)], pt, an='m', nom=f'Règle {i + 1}')]; d.clic(f'La phrase {i + 1} de la règle apparaît. La montrer sur l\'exemple.', 'Où le voit-on sur l\'exemple ?', nue(p)); d.entre(g, 'gauche', 0, 700)
        d.clic('L\'écriture courte apparaît.', 'Comment l\'écrit-on en une ligne ?', ' '.join(t for t, _ in R['formule'])); d.entre(formule(d, R['formule'], 48, 530, 770, 62, False, 'Écriture'), 'fondu')
        d.clic('Lecture : toute la classe, puis chaque rangée, puis trois élèves.', 'On lit ensemble. Puis une rangée. Puis toi.', ' '.join(nue(p) for p in P)); d.entre([o for i, (p, t) in enumerate((('p-groupe', 'La classe'), ('p-duo', 'Rangée'), ('p-seul', 'Un élève'))) for o in (d.forme(F.ROUNDED_RECTANGLE, 838 + i * 133, 530, 128, 100, TEALC, TEAL, t, 14.5, True, TEAL, an='b', ray=14, nom=t), d.image(p, 880 + i * 133, 542, 44, 44, t))], 'zoom')
        d.clics[0].update(fais='Le cadre est vide. La classe propose la règle avec ses mots avant de la lire.', dis='Qu\'avons-nous découvert ? Qui propose une règle ?', rep='Réponses libres, puis la règle exacte.')
    D.diapo(f, titre='Je retiens', etape=3, minutes=mn, activite='Règle à retenir', consigne='Lis la règle et montre-la sur l\'exemple.')
def memorise(D, R, mn=4):
    P = R['regle']; pt = min(ajuste(nue(p) + '……', 960, 80, 32) for p in P); N = ['Je lis', 'Des mots cachés', 'Presque tout caché', 'L\'écriture courte', 'De mémoire']
    def f(d):
        d.forme(F.ROUNDED_RECTANGLE, 48, 178, 1184, 330, 'FFFDF7', BRUN, ep=4, ray=20, nom='Cadre de la règle'); x = 48
        for i, t in enumerate(N): d.forme(F.ROUNDED_RECTANGLE, 48 + i * 238, 540, 230, 46, BLANC, 'CDBBAE', f'{i + 1}. {t}', 15, True, GRIS, ray=14, nom=f'Affichage {i + 1}', marge=(2, 2))
        act = [d.forme(F.ROUNDED_RECTANGLE, 48 + i * 238, 540, 230, 46, BRUN, None, f'{i + 1}. {t}', 15, True, BLANC, ray=14, nom=f'Affichage {i + 1} en cours', marge=(2, 2)) for i, t in enumerate(N)]
        E = [[bloc_regle(d, P, 90, 190, 1100, 306, pt, k, f'Règle, affichage {k + 1}')] for k in range(3)]; E.append(formule(d, R['formule'], 90, 300, 1100, 84, True, 'Écriture à compléter')); E.append([d.image('p-bulle', 330, 298, 84, 84, 'Bulle'), d.texte(440, 270, 600, 140, 'Dis la règle sans regarder.', 36, True, BRUN, an='m', nom='Consigne orale')])
        C = [('Des mots disparaissent.', 'Qui lit la phrase entière ?'), ('D\'autres mots disparaissent.', 'Fermez les yeux, puis redites la règle.'), ('Il ne reste que l\'écriture courte, avec des cases vides.', 'Quel mot va dans chaque case ?'), ('Tout disparaît. Vingt secondes pour redire la règle à son voisin.', 'Dites la règle à votre voisin. Puis avec vos mots.')]
        for k, (fa, di) in enumerate(C): d.clic(fa, di, ' '.join(nue(p) for p in P) if k != 2 else ' '.join(t for t, _ in R['formule'])); d.sort(E[k] + [act[k]], 'fondu', 0, 400); d.entre(E[k + 1] + [act[k + 1]], 'fondu', 450, 400)
        d.chrono(1120, 330, 62, 900, 20, 1); ch = d.dernier_chrono
        d.clic('La règle revient : chaque élève vérifie.', 'Avez-vous tout dit ? Que manquait-il ?', ' '.join(nue(p) for p in P)); d.sort(E[4] + ch, 'net'); d.entre(bloc_regle(d, P, 90, 190, 1100, 306, pt, 0, 'Règle, vérification'), 'fondu')
        d.clics[0].update(fais='La règle entière est affichée. La classe la répète deux fois, puis trois élèves.', dis='Toute la classe. Encore une fois. Maintenant, toi.', rep=' '.join(nue(p) for p in P))
        for a in act[1:]: pass
    D.diapo(f, titre='Je mémorise', etape=3, minutes=mn, activite='Mémorisation active', consigne='Lis, cache, redis la règle.')
def compris(D, R, mn=3):
    def f(d):
        for i, (q, r) in enumerate(R['questions']):
            x, y = 48 + (i % 3) * 400, 168 + (i // 3) * 236; d.carte(x, y, 384, 224, nom=f'Question {i + 1}'); d.pastille(x + 12, y + 14, i + 1, 16); d.texte(x + 56, y + 8, 316, 84, q, ajuste(q, 306, 78, 24), True, BRUN, an='m', nom=f'Question {i + 1} : texte'); d.clic(f'La réponse {i + 1} apparaît, après deux réponses d\'élèves.', q, r); d.entre(d.forme(F.ROUNDED_RECTANGLE, x + 14, y + 100, 356, 110, VERTC, VERT, r, ajuste(r, 326, 96, 23), True, VERT, ray=14, nom=f'Réponse {i + 1}', marge=(12, 4)), 'fondu')
        d.clics[0].update(fais='Interroger un élève différent à chaque question. Repérer trois profils : il redit la règle sans l\'expliquer ; il explique mais oublie les mots ; il redit et explique.', dis='Je ne veux pas seulement la règle. Je veux savoir pourquoi.', rep='Noter les élèves à aider sur la fiche 7.')
    D.diapo(f, titre='Est-ce que j\'ai compris ?', etape=3, minutes=mn, activite='Vérification de la compréhension', consigne='Réponds avec tes mots.')
def remediation(D, M, mn=1):
    L_, C = M['lignes'], M['coul']; n = len(L_[0]); w, h = 1184 / n, 74
    def f(d):
        bl = d.bloc(); bl.__enter__()
        for j, t in enumerate(M['tete']): 
            if t: d.forme(F.ROUNDED_RECTANGLE, 48 + j * w + 4, 172, w - 8, 44, C[j], None, t, 21, True, BLANC, ray=12, nom=f'Colonne {t}')
        for i, l in enumerate(L_):
            y = 226 + i * (h + 8); der = i == len(L_) - 1; g = [d.forme(F.ROUNDED_RECTANGLE, 48 + j * w + 4, y, w - 8, h, OR if der and j else BLANC, C[j], v, ajuste(v, w - 24, h - 10, 36), True, C[j], ray=12, ep=2, nom=f'Ligne {i + 1} : {v}') for j, v in enumerate(l)]; d.clic(f'La ligne {i + 1} apparaît.', M['dire'][i], ' ; '.join(l)); d.entre(g[0], 'fondu'); [d.entre(o, 'zoom', 300 + 350 * j, 350) for j, o in enumerate(g[1:])]
        bl.__exit__(); d.clic('Le résultat apparaît.', 'Trouve-t-on le même résultat ?', M['dire'][-1]); d.entre(bandeau(d, 48, 226 + len(L_) * (h + 8) + 14, 1184, 92, M['fin'], pt=38, nom='Résultat'), 'gauche', 0, 700)
        d.clics[0].update(fais='Cette page sert si quatre élèves ou plus n\'ont pas compris. Sinon, passer aux exercices.', dis='On regarde le même calcul d\'une autre façon.', rep='')
    D.diapo(f, titre='On reprend autrement', etape=3, minutes=mn, activite='Remédiation immédiate', consigne=M['consigne'])
