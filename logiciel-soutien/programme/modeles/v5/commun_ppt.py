"""Diapositives communes au français et aux mathématiques."""
from visuels import *
ETAPES = ['Rituel', 'Objectif', 'Modelage', 'Ensemble', 'Seul', 'Je réutilise', 'Bilan']
def riche(t, coul=TEAL): return [(p, {'gras': True, 'coul': coul}) if i % 2 else (p, {}) for i, p in enumerate(t.split('**')) if p]
def bandeau(d, x, y, w, h, t, f=VERTC, c=VERT, pt=26, nom='Bandeau', al='c'): return d.forme(F.ROUNDED_RECTANGLE, x, y, w, h, f, c, t, ajuste(t if isinstance(t, str) else ' '.join(t), w - 40, h - 10, pt), True, c, al, ray=16, nom=nom, marge=(18, 4))
def couverture(D, disc, n, titre, sous, imgs, dis, rep):
    def f(d):
        d.carte(48, 96, 600, 400, BRUN, None, nom='Tableau'); d.forme(F.ROUNDED_RECTANGLE, 76, 124, 330, 36, OR, None, f'{disc} · séance {n}' if isinstance(n, int) else n, 17, True, BRUN, ray=.5, nom='Discipline')
        t = d.s.shapes.title; t.left, t.top, t.width, t.height = [Emu(v * PX) for v in (76, 176, 544, 220)]; r = t.text_frame.paragraphs[0].runs[0]; p = 46
        while p > 28:
            lig, cur = 1, 0
            for m in titre.split(' '):
                l = largeur(m + ' ', p, True, True)
                if cur + l > 540 and cur: lig += 1; cur = 0
                cur += l
            if lig * p / .75 * 1.2 < 210: break
            p -= 2
        r.font.size = Pt(p); r.font.color.rgb = RGBColor.from_string(BLANC); d.s.shapes._spTree.append(t._element); d.texte(76, 420, 540, 50, '90 minutes', 22, True, OR, an='m', nom='Durée')
        d.forme(F.OVAL, 720, 70, 500, 500, OR, None, nom='Fond de la scène'); b = [om(i) for i in imgs]; pers = [i for i, q in enumerate(imgs) if q[0] == '=']; k = pers[0] if pers else 0; ord_ = [i for i in range(len(b)) if i != k]
        if ord_: d.image(b[ord_[0]], 730, 120, 210, 210, sous)
        if len(ord_) > 1: d.image(b[ord_[1]], 1010, 100, 200, 200, sous)
        d.image(b[k], 820, 250, 300, 310, 'Un personnage de la séance')
        d.carte(48, 560, 1184, 84, nom='Annonce'); d.texte(80, 566, 1120, 72, f'Aujourd\'hui : {sous}', ajuste(f'Aujourd\'hui : {sous}', 1110, 66, 24), True, BRUN, an='m', nom='Annonce de la séance')
        d.clics[0].update(fais='La page reste affichée pendant l\'installation et l\'appel.', dis=dis, rep=rep)
    D.diapo(f, titre=titre, nu=True)
def page_guide(D, det, dur, mat, pilotage, etapes=ETAPES, groupes='2A avec aide, 2B commun, 2C défi. Le niveau vient du test.'):
    def f(d):
        d.carte(48, 116, 580, 540); d.texte(68, 126, 540, 30, 'Le déroulement des 90 minutes', 18, True, BRUN); y, h0 = 162, 0
        for i, (e, m) in enumerate(zip(etapes, dur)): d.pastille(66, y + 4, i + 1, 15, pt=13); d.texte(108, y, 400, 42, [[(e + ' : ', {'gras': True}), det[i]]], 14, an='m'); d.texte(500, y, 116, 40, f'{h0} à {h0 + m} min', 14, True, TEAL, 'd', 'm'); h0 += m; y += 50 if len(etapes) < 8 else 45
        d.texte(68, 520 if len(etapes) < 8 else 532, 540, 120, [[('Matériel : ', {'gras': True}), mat], [('Groupes : ', {'gras': True}), groupes]], 15)
        d.carte(652, 116, 580, 540); d.texte(672, 126, 540, 30, 'Comment piloter le diaporama', 18, True, BRUN)
        for i, t in enumerate(pilotage): d.pastille(672, 166 + i * 66, i + 1, 15, TEAL, pt=13); d.texte(716, 154 + i * 66, 500, 58, t, 16, an='m')
    D.diapo(f, titre='Pour l\'enseignant (page masquée en classe)', cachee=True)
def objectif(D, phrase, etapes, defi, cons='Écoute ce que tu vas apprendre.', mn=2):
    def f(d):
        d.image('maitre_parle', 60, 180, 250, 260, 'Le maître explique'); d.bulle(340, 170, 860, 144, phrase, (300, 300), ajuste(phrase, 810, 118, 28, gras=False), BRUN); d.clics[0]['dis'] = 'Voici ce que vous saurez faire à la fin de la séance.'
        for i, (p, t) in enumerate(etapes):
            y = 334 + i * 70; g = [d.carte(340, y, 860, 58), d.image(p, 362, y + 13, 32, 32, t), d.texte(416, y, 760, 58, t, ajuste(t, 750, 40, 23, gras=False), an='m')]; d.clic(f'L\'étape {i + 1} apparaît.', t); d.entre(g, 'gauche', 0, 500)
        g = [d.forme(F.ROUNDED_RECTANGLE, 48, 562, 1152, 80, ORANGEC, ORANGE, [[('Le défi : ', {'gras': True, 'coul': ORANGE}), defi]], ajuste('Le défi : ' + defi, 1040, 66, 24), ray=16, nom='Défi', marge=(70, 4)), d.image('p-etoile', 66, 584, 36, 36, 'Étoile')]; d.clic('Le défi de la séance apparaît.', 'Qui veut relever le défi ?'); d.entre(g, 'zoom', 0, 500)
    D.diapo(f, titre='Aujourd\'hui, j\'apprends à…', etape=1, minutes=mn, activite='Objectif', consigne=cons)
def seul(D, N, fini, mn, travail='Voir le corrigé des fiches 2A, 2B et 2C.', plus=None, etape=4):
    def f(d):
        for i, (fi, t, e, im, co) in enumerate(N): x = 48 + i * 292; d.carte(x, 170, 276, 330); d.image(im, x + 78, 182, 120, 120, t); d.etiquette(x + 24, 314, f'Fiche {fi} · {t}', co, pt=16, h=32); d.texte(x + 16, 352, 244, 142, e, min(ajuste(t_, 232, 134 / len(e), 21, 10) for t_ in e) if isinstance(e, list) else ajuste(e, 238, 134, 21, gras=False), isinstance(e, list), al='c', an='m', nom=f'Fiche {fi} : exercices')
        bandeau(d, 48, 520, 860, 100, fini, pt=21, nom='Quand j\'ai fini')
        d.clic(f'Le chronomètre de {mn} minutes part. L\'enseignant reste avec le groupe 2A. La cloche sonne à la fin.' + (' ' + plus if plus else ''), 'Lisez la consigne. Travaillez seuls. Levez la main si besoin.', travail); d.chrono(1070, 330, 120, 0, mn * 60, 60, mode='m', etiq='Travail seul')
    D.diapo(f, titre='Je travaille seul', etape=etape, minutes=mn, activite='Exercices différenciés', consigne='Prends ta fiche 2 et travaille en silence.')
def retiens(D, P, mots, mn=3, etape=6, titre='Je retiens'):
    def f(d):
        d.image('maitre', 56, 190, 230, 250, 'Le maître'); d.etiquette(124, 446, 'Le maître', BRUN)
        for i, (p, m) in enumerate(zip(P, mots)):
            y = 172 + i * 152; d.carte(320, y, 912, 138); d.pastille(336, y + 51, i + 1, 18); a, b = p.split(m, 1); w = max(largeur(m, 26, True) + 34, 90); trou = '\u00a0' * max(6, int(w / largeur('\u00a0', 26, True))); pt = ajuste(a + 'M' * int(w / 24) + b, 800, 110, 26)
            q = d.texte(392, y + 4, 820, 130, [[(a, {}), ('……………'[:max(3, len(m) // 2 + 1)], {'gras': True, 'coul': ORANGE}), (b, {})]], pt, an='m', nom=f'Phrase à trou {i + 1}'); r = d.texte(392, y + 4, 820, 130, [[(a, {}), (m, {'gras': True, 'coul': VERT, 'sou': True}), (b, {})]], pt, an='m', nom=f'Phrase complète {i + 1}')
            d.clic(f'La phrase {i + 1} se complète après la réponse des élèves.', 'Qui complète ?', p); d.sort(q, 'net'); d.entre(r, 'fondu', 0, 400)
    D.diapo(f, titre=titre, etape=etape, minutes=mn, activite='Synthèse', consigne='Complète chaque phrase à voix haute.')
def billet(D, Q, seuil, dis, mn=6, chrono=240, avant='', etape=6, corriges=None):
    def f(d, part=0):
        for i, (q, r) in enumerate(Q): y = 172 + i * 228; d.carte(48, y, 860, 214); d.pastille(64, y + 22, i + 1); d.texte(116, y + 6, 770, 80, q, ajuste(q, 760, 74, 26), True, an='m', nom=f'Question {i + 1}'); d.ligne(116, y + 184, 880, y + 184, 'CDBBAE', 1.5, True)
        if part < 2: d.clic(f'Les élèves font la fiche 4, seuls, pendant {chrono // 60} minutes. La cloche sonne à la fin.' + avant, dis, ' '.join(r for _, r in Q)); d.chrono(1072, 300, 100, 0, chrono, 10, mode='ms', etiq='Fiche 4')
        if part == 1: return
        if part == 2: d.image('p-coche', 1012, 220, 140, 140, 'Réussite')
        for i, (q, r) in enumerate(Q): y = 172 + i * 228; g = bandeau(d, 116, y + 94, 770, 80, r, pt=27, nom=f'Correction {i + 1}'); d.clic(f'La correction {i + 1} apparaît, après le ramassage des fiches.', '', r); d.entre(g, 'gauche', 0, 700)
        s = d.forme(F.ROUNDED_RECTANGLE, 930, 480, 302, 134, OR, BRUN, seuil, ajuste(seuil, 270, 120, 21), True, BRUN, ray=16, nom='Seuil'); d.clic('Le seuil de réussite apparaît.', 'Comptez vos réussites.', seuil); d.entre(s, 'fondu')
    D.diapo(lambda d: f(d, 1 if corriges else 0), titre='Mon billet de sortie', etape=etape, minutes=mn, activite='Évaluation', consigne='Prends la fiche 4 et réponds seul.')
    if corriges: corriges(); D.diapo(lambda d: f(d, 2), titre='Je compte mes réussites', etape=etape, activite='Évaluation', consigne='Compare avec ta fiche et compte tes réponses justes.')
def bravo(D, maison='À la maison : relis la fiche 1 et montre-la à ta famille.', etape=6):
    def f(d):
        for i, (n, x) in enumerate((('lila', 80), ('amine', 320), ('samir', 750), ('salma', 990))): d.image(n, x, 200, 210, 220, n.capitalize())
        e = d.image('etoile', 550, 200, 180, 180, 'Une étoile'); d.insiste(e, 0, 900, 2, 115)
        for i, (t, c, f_) in enumerate([('J\'ai réussi', VERT, VERTC), ('J\'ai presque réussi', '8A6400', 'FFF3C4'), ('J\'ai besoin d\'aide', ROUGE, ROUGEC)]): d.forme(F.ROUNDED_RECTANGLE, 48 + i * 398, 460, 388, 70, f_, c, t, 24, True, c, ray=16, nom=f'Choix {i + 1}')
        d.forme(F.ROUNDED_RECTANGLE, 48, 550, 1184, 70, BLANC, 'E3D3C3', maison, ajuste(maison, 1130, 40, 24), True, BRUN, ray=16, nom='À la maison'); d.clics[0].update(fais='L\'étoile bouge deux fois. Chaque élève montre où il en est.', dis='Montrez avec un, deux ou trois doigts.', rep='Les élèves « besoin d\'aide » feront la fiche 5 au prochain rituel.')
    D.diapo(f, titre='Bravo !', etape=etape, minutes=1, activite='Autoévaluation', consigne='Dis où tu en es.')
def controler(D, dur):
    for i, m in enumerate(dur): t = sum(d.minutes or 0 for d in D.diapos if d.etape == i); assert t == m, (ETAPES[i], t, m)
