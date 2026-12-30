"""Cahier de l'élève des bilans en deux pages (une feuille recto verso), à partir du cahier Word d'origine : mêmes exercices, mêmes numéros, même barème.
python3 bilan_compact.py ma|fr numéro groupe cahier.docx sortie.docx [ar]   (maths : consignes en français et en arabe ; « ar » : tout en arabe)"""
import sys, os, re, io
disc, n, g, src, sortie = sys.argv[1:6]; SEULAR = len(sys.argv) > 6; MA = disc == 'ma'
if MA: os.environ['SOUTIEN_LANGUE'] = 'ar'
import langue
if MA: langue.runs = lambda p: [(langue.bidi(t), {}) for t in p] if isinstance(p[0], str) else [(langue.bidi(t), o) for t, o in p]
from feuille import *; import feuille
from bilan_lire import lire
def graphe_ar():
    """Le même diagramme, avec le titre et les jours en arabe seulement."""
    import json, subprocess
    from PIL import ImageFont
    v = {('10', '1'): 'B', ('10', '2'): 'A'}.get((n, g), 'C'); G = json.loads(subprocess.run(['node', '-e', f"console.log(JSON.stringify(require('../../../tests-positionnement/contenu').ma.{v}.graphe))"], capture_output=True, text=True, check=True, cwd=os.path.dirname(os.path.abspath(__file__))).stdout)
    J = {'Lundi': 'الاثنين', 'Mardi': 'الثلاثاء', 'Mercredi': 'الأربعاء', 'Jeudi': 'الخميس', 'Vendredi': 'الجمعة', 'Samedi': 'السبت', 'Dimanche': 'الأحد', 'Pommes': 'تفاح', 'Oranges': 'برتقال', 'Bananes': 'موز', 'Raisins': 'عنب', **{f'{i}AEP': f'المستوى {i}' for i in range(1, 7)}}
    ab = [k for k, _ in G['d'] if k not in J]; assert not ab, ab
    F = lambda t: ImageFont.truetype(subprocess.run(['fc-match', '-f', '%{file}', 'DejaVu Sans'], capture_output=True, text=True).stdout, t); FL = lambda t: ImageFont.truetype(subprocess.run(['fc-match', '-f', '%{file}', 'Liberation Sans'], capture_output=True, text=True).stdout, t)
    W, H, x0, y0, y1 = 1320, 840, 90, 730, 150; im = Image.new('L', (W, H), 255); d = ImageDraw.Draw(im); mx = max(b for _, b in G['d']); pas = 10 if mx > 12 else 2 if mx > 5 else 1; ht_ = (mx // pas + 1) * pas; Y = lambda b: y0 - (y0 - y1) * b / ht_
    d.text((W / 2, 55), G['ta'].replace('(kg)', '(بالكيلوغرام)'), 0, F(44), 'mm', direction='rtl')
    for b in range(0, ht_ + 1, pas): d.line([(x0, Y(b)), (W - 20, Y(b))], 190 if b else 0, 2 if b else 4); d.text((x0 - 14, Y(b)), str(b), 0, FL(34), 'rm')
    d.line([(x0, y1 - 20), (x0, y0)], 0, 4); e = (W - 20 - x0) / len(G['d'])
    for i, (k, b) in enumerate(G['d']): c = x0 + e * (i + .5); d.rectangle([c - e * .28, Y(b), c + e * .28, y0], 150, 0, 3); d.text((c, y0 + 45), J[k], 0, F(40), 'mm', direction='rtl')
    f = f'{TMP}/graphe_ar.png'; im.save(f); return f
ARA = re.compile('[\u0600-\u06ff]'); I_ = 0
def fic(b):
    global I_; I_ += 1; f = f'{TMP}/b{I_}.png'; im = Image.open(io.BytesIO(b)).convert('RGBA'); fd = Image.new('RGBA', im.size, 'white'); fd.alpha_composite(im); im = fd.convert('L'); bb = Image.eval(im, lambda v: 255 - v).getbbox(); m = 10; e = Image.new('L', (bb[2] - bb[0] + 2 * m, bb[3] - bb[1] + 2 * m), 255); e.paste(im.crop(bb), (m, m)); e.save(f); return f
CORR = [('الدَّائِرَةُ', 'الدَّائِرَةَ'), ('الْمُرَبَّعُ', 'الْمُرَبَّعَ'), ('الْمُتَعَامِدَانِ', 'الْمُتَعَامِدَيْنِ'), ('الْمُتَوَازِيَانِ', 'الْمُتَوَازِيَيْنِ'), ('الْمُثَلَّثُ؟', 'الْمُثَلَّثَ؟'), ('الْمُسْتَطِيلُ؟', 'الْمُسْتَطِيلَ؟')]
def net(t):
    t = re.sub(' +', ' ', t.replace('\u00a0', ' ')).strip()
    for a, b in CORR + ([('يَاسِينَ', 'أَمِينٍ')] if SEULAR else []): t = t.replace(a, b)
    if SEULAR and ARA.search(t): t = re.sub(r'(\d)AEP', r'الْمُسْتَوَى \1', t)
    return t
X = [(k, v if k == 'i' else net(v) if k == 'p' else [[('\n'.join(net(z) for z in c.split('\n'))) for c in l] for l in v]) for k, v in lire(src)]; TITRE = X[1][1].split(' · ')[0]
EX = {}; cur = None
for k, v in X[3:]:
    m = re.match(r'Exercice (\d+)', v[0][0]) if k == 't' else None
    if m: cur = int(m[1]); EX[cur] = [v[0]]
    else: EX[cur].append((k, v))
L = Livret(f'{disc.upper()} {int(n):02d} - Groupe {g} - Cahier de l\'élève', ''); L.ltr = not SEULAR or None
def ht(P, w, pt, gras, interl):
    h = 0
    for p in P:
        lig, cur = 1, 0
        for m in re.findall(r'\S+\s*', typo(p)):
            a, b = larg(m, pt, gras), larg(m.rstrip(), pt, gras)
            if cur + b > w and cur: lig += 1; cur = 0
            cur += a
        h += lig * pt * (1.32 if ARA.search(p) else 1.17) * interl * .3528
    return h
def txt(x, y, w, h, t, pt=10, gras=False, marge=(1, .3), interl=1.05, boite=False, **k):
    P = t if isinstance(t, list) else [t]
    while pt > 7 and ht(P, (w - 2 * marge[0]) / 1.05, pt, gras, interl) > h - 2 * marge[1]: pt -= .5
    if not SEULAR and all(ARA.search(p) for p in P) and k.get('al') != 'c': k['al'] = 'd'
    if boite: L.boite(x, y, w, h, P, r=k.pop('r', 2), pt=pt, gras=gras, marge=marge, interl=interl, **k)
    else: L.forme('rect', x, y, w, h, None, None, P, pt, gras, marge=marge, interl=interl, nom=k.pop('nom', 'Texte'), **k)
def tete(p):
    L.page(); L.nom = f'page {p}'; L.boite(8, 7, 194, 10, r=3, ep=1.25); L.forme('roundRect', 10, 8.6, 17, 6.8, NOIR, None, f'{disc.upper()} {int(n):02d}', 11, True, BL, 'c', marge=(0, 0), nom='Code')
    if SEULAR: txt(29, 7.6, 62, 8.8, {'Bilan intermédiaire': 'التقويم المرحلي', 'Bilan final': 'التقويم النهائي'}[TITRE] + f'، المجموعة {g}', 11.5, True, marge=(0, 0)); txt(92, 8, 108, 8, 'الاسم والنسب: ……………………………………      التاريخ: …… / ……', 9.5, marge=(0, 0))
    else: txt(29, 7.6, 62, 8.8, f'{TITRE}, groupe {g}', 11.5, True, marge=(0, 0)); txt(92, 8, 108, 8, 'Prénom et nom : ……………………………………      Date : …… / ……', 9.5, marge=(0, 0))
    return 19
def exo(y, i):
    e = EX[i][0]; L.forme('roundRect', 8, y, 194, 7.4, G3, None, nom='Bandeau'); L.pastille(9, y + .7, i, 6, pt=10)
    if len(e) == 1 or not MA: txt(17, y, 184, 7.4, e[0].split(' : ', 1)[1], 10.5, True, marge=(0, 0), nom='Consigne')
    elif SEULAR: txt(17, y, 184, 7.4, e[1].split('\n')[1], 11.5, True, marge=(0, 0), nom='Consigne')
    else: a, b = e[0].split('\n')[1], e[1].split('\n')[1]; k = min(.62, max(.42, larg(a, 10.5, True) * 1.12 / 184)); txt(17, y, 184 * k, 7.4, a, 10.5, True, marge=(0, 0), nom='Consigne'); txt(17 + 184 * k, y, 184 * (1 - k), 7.4, b, 11.5, marge=(0, 0), nom='Consigne en arabe')
    return y + 8.6
hh = lambda t: t.replace(' h ', ':').replace(' h', ':00')
LET = dict(zip('abcd', 'أبجد'))
def deux(x, y, w, a, b, pt=10, haut=None):
    """Question en deux langues, l'une sous l'autre ; en arabe seul dans la version arabe."""
    if SEULAR: h = haut or max(5.4, ht([b], (w - 2) / 1.05, pt + 1, False, 1.05) + .6); txt(x, y, w, h, b, pt + 1, nom='Question'); return y + h
    h1, h2 = max(4.8, ht([a], (w - 2) / 1.05, pt, False, 1) + .4), max(5.2, ht([b], (w - 2) / 1.05, pt + 1, False, 1) + .4)
    if haut: h1, h2 = haut * h1 / (h1 + h2), haut * h2 / (h1 + h2)
    txt(x, y, w, h1, a, pt, interl=1, nom='Question'); txt(x, y + h1, w, h2, b, pt + 1, interl=1, nom='Question en arabe'); return y + h1 + h2
def cell(x, y, w, h, t, pt=11, an='m'):
    while t and larg(t.replace('(< ou >)', '(< أو >)') if SEULAR else t, pt) * 1.07 > w - (9 if SEULAR else 3.5) and pt > 7.5: pt -= .5
    if SEULAR:
        m = re.match(r'([a-d])\) ?(.*)', t); t = m[2] if m else t; t = t.replace('(< ou >)', '(< أو >)')
        if m: L.boite(x, y, w, h, r=2); L.pastille(x + 1, y + 1, LET[m[1]], 5, False, 8.5); t and txt(x + 7, y, w - 8, h if an == 'm' else 7, t, pt, al='d', nom='Calcul'); return
        if re.fullmatch(r'\d\.', t): t = t[0]
    L.boite(x, y, w, h, r=2); t and txt(x + .5, y, w - 1, h if an == 'm' else 7, t, pt, nom='Case')
def carreaux(x, y, w, h, pas=5):
    a, m = max(1, int(w // pas)), max(1, int(h // pas)); f = f'{TMP}/car{a}x{m}.png'; K = 40; im = Image.new('L', (a * K + 2, m * K + 2), 255); d = ImageDraw.Draw(im); [d.line([(i * K, 0), (i * K, m * K)], 205, 2) for i in range(a + 1)]; [d.line([(0, j * K), (a * K, j * K)], 205, 2) for j in range(m + 1)]; im.save(f, dpi=(200, 200)); L.image(f, x + (w - a * pas) / 2, y, w=a * pas, alt='Quadrillage')
def lign(x, y, w): L.trait(x, y, x + w, y, .75, 1, G1)
def seyes(x, y, w, nb, lp=8.0, marge=None):
    k = lp / 8; f, _, h = bande(f's{w}-{nb}-{lp}', w / k, nb, marge=marge, haut=5, bas=1.5); L.image(f, x, y, w=w, alt='Lignes du cahier'); return y + h * k
def rangee(y, h, T, pt=11, **k): w = (194 - 2 * (len(T) - 1)) / len(T); [cell(8 + i * (w + 2), y, w, h, t, pt, **k) for i, t in enumerate(T)]; return y + h + 2.4
T_ = lambda i, j: EX[i][j][1]
if MA:
    y = exo(tete(1), 1); y = rangee(y, 8, T_(1, 1)[0]); y = exo(y, 2); a = T_(2, 1)[0] + T_(2, 2)[0]; ar = T_(2, 3)
    if SEULAR: c = re.match(r'd\) Chiffre des centaines de ([\d ]+)', a[3])[1].strip(); w = 47; y0 = y; rangee(y, 8, a[:3] + ['']); txt(8 + 3 * 49, y, 47, 8, f'د) رقم المئات في {c.replace(' ', chr(160))}: ……', 10)
    else: w = [36, 38, 42, 72]; [cell(8 + sum(w[:i]) + 2 * i, y, w[i], 8, t, 10.5) for i, t in enumerate(a)]; txt(8, y + 8, 194, 5, ar, 10); y += 4.6
    y += 10.4; y = exo(y, 3); y = rangee(y, 9, T_(3, 1)[0] + T_(3, 2)[0]); H = 62 if not SEULAR else 66
    for i in (4, 5):
        y = exo(y, i); a = T_(i, 1)[0] + T_(i, 2)[0]; y1 = rangee(y, H, a, 11, an='h'); [carreaux(8 + k * 49 + 1, y + 7, 45, H - 7.5) for k in range(4)]; y = y1
    y = exo(y, 6); a, im1, b, im2, cd = [v for _, v in EX[6][1:]]
    for k, (q, im) in enumerate(((a[0], im1), (b[0], im2))): z = deux(8 + k * 98, y, 96, *q); L.image(fic(im), 8 + k * 98 + 8, z + .6, 80, 9.5, 'Bande à lire' if k == 0 else 'Bande à colorier')
    y = rangee(z + 11.6, 8, cd[0]); y = exo(y, 7); a = T_(7, 1)[0]; w = 72
    if SEULAR: L.boite(8, y, w, 11, r=2); txt(8.5, y, w - 1, 11, a[1] + ' = ………', 10.5)
    else: L.boite(8, y, w, 11, r=2); deux(8.5, y + .2, w - 1, a[0], a[1], 9.5, 10.6)
    ww = [46, 34, 36]; [cell(8 + w + 2 + sum(ww[:i]) + 2 * i, y, ww[i], 11, t, 10) for i, t in enumerate(T_(7, 2)[0])]; print('page 1', y + 11)
    y = exo(tete(2), 8); a = T_(8, 1)[0]; d = T_(8, 2)[0]; y = rangee(y, 8, a); L.boite(8, y, 194, 8, r=2)
    if SEULAR: h = re.findall(r'\d+ h(?: \d+)?', d[0]); txt(9, y, 192, 8, f'د) يبدأ الشريط على الساعة {hh(h[0])} وينتهي على الساعة {hh(h[1])}. مدة الشريط: ………… دقيقة', 11)
    else: k = 98; txt(9, y, k, 8, d[0], 10, marge=(0, 0)); txt(9 + k, y, 192 - k, 8, d[1], 10.5, marge=(0, 0))
    y = exo(y + 10.4, 9); a = [v for _, v in EX[9][1:]]
    for k, (im, q) in enumerate(((a[0], a[1][0]), (a[2], a[3][0]))): L.boite(8 + k * 98, y, 96, 38, r=2); L.ltr, sv = True, L.ltr; L.image(fic(im), (8 + (1 - k if SEULAR else k) * 98) + 8, y + 1.5, 80, 22, 'Figures' if k == 0 else 'Droites'); L.ltr = sv; deux(9 + k * 98, y + 25, 94, q[0], (q[1] + ' ……' if SEULAR else q[1]), 10, 12)
    y += 40; r = a[4][0]; txt(8, y, 100 if not SEULAR else 194, 6, r[1] if SEULAR else r[0], 10); SEULAR or txt(108, y, 94, 6, r[1], 11); y += 7; pa = a[5][0]
    if SEULAR: [L.boite(8 + i * 98, y, 96, 8, r=2) for i in (0, 1)]; txt(9, y, 94, 8, 'ج) المحيط: ………… cm', 11); txt(107, y, 94, 8, 'د) المساحة: ………… cm²', 11)
    else: [(cell(8 + i * 98, y, 96, 8, t, 11), txt(8 + i * 98 + 60, y, 34, 8, ['الْمُحِيطُ', 'الْمِسَاحَةُ'][i], 11)) for i, t in enumerate(pa)]
    y = exo(y + 10.4, 10); im, q = [v for _, v in EX[10][1:]]; L.image(graphe_ar() if SEULAR else fic(im), 8, y, 88, 56, 'Diagramme')
    for i, (a, b, _) in enumerate(q): yy = y + i * 14.2; L.boite(99, yy, 103, 13.2, r=2); deux(100, yy + .4, 72, a, (f'{LET["abcd"[i]]}) ' if SEULAR else '') + b, 9.5, 12.4); lign(174, yy + 10, 26)
    y = exo(y + 58.6, 11); H = 289 - y
    for k, v in enumerate([v for _, v in EX[11][1:]]):
        x = 8 + k * 98; L.boite(x, y, 96, H, r=2.5); z = deux(x + 1, y + 1, 94, *v[0]) + 1; hh = y + H - 11 - z; carreaux(x + 1, z + 5.4, 94, hh - 5.4)
        if SEULAR: txt(x + 1, z, 60, 5, 'العملية', 10, True); txt(x + 1, y + H - 10, 22, 8, 'الجواب:', 10, True)
        else: txt(x + 1, z, 60, 5, 'Calcul', 9.5, True); txt(x + 60, z, 35, 5, 'الْعَمَلِيَّةُ', 10); txt(x + 1, y + H - 10, 20, 8, 'Réponse', 9.5, True); txt(x + 77, y + H - 10, 18, 8, 'الْجَوَابُ', 10)
        lign(x + 20, y + H - 3.6, 72 if SEULAR else 56)
    print('page 2', round(H), 'mm pour les problèmes')
else:
    y = exo(tete(1), 1); R = T_(1, 1)
    def grille(R, y, h, cols, w0=8):
        for i, r in enumerate(R):
            x = 8 + (i // -(-len(R) // 2)) * 98; yy = y + (i % -(-len(R) // 2)) * h; txt(x, yy, w0, h - .6, r[0], 9.5, True, al='c', marge=(0, 0)); w = (96 - w0) / cols; [L.forme('rect', x + w0 + j * w, yy, w, h - .6, BL, NOIR, t, 11.5 if larg(t, 11.5) < w - 2 else 10, al='c', marge=(0, 0), ep=.75, nom='Mot') for j, t in enumerate(r[1:])]
        return y + h * -(-len(R) // 2) + 1.8
    y = grille(R, y, 7.4, 3); y = exo(y, 2); y = grille(T_(2, 1), y, 7.4, 4); y = exo(y, 3)
    for i, r in enumerate(T_(3, 1)[1:]):
        x, yy = 8 + (i % 2) * 98, y + (i // 2) * 7.4; txt(x, yy, 68, 7, r[0], 10)
        for j, t in enumerate(('vrai', 'faux')): L.forme('rect', x + 69 + j * 14, yy + 1.7, 3.6, 3.6, BL, NOIR, nom='Case ' + t); txt(x + 73.4 + j * 14, yy, 10, 7, t, 9.5, marge=(0, 0))
    y = exo(y + 16.6, 4); P = T_(4, 1)[0][0].split('\n'); h = min(56, ht(P, 184, 12, False, 1.2) + 5); L.boite(8, y, 194, h, [[(P[0], {'gras': True})]] + P[1:], r=3, pt=12, interl=1.15, marge=(4, 1), ep=1.25); y += h + 2; Q = EX[4][2:]
    for i in range(6):
        q, r = Q[2 * i][1], Q[2 * i + 1][1][0]; x, yy = 8 + (i % 2) * 98, y + (i // 2) * 17; txt(x, yy, 96, 6, q, 10.5, True, marge=(0, 0))
        if len(r) == 3: [txt(x + j * 32.3, yy + 6.6, 31.4, 7, t, 10.5, boite=True, al='c', marge=(.5, 0)) for j, t in enumerate(r)]
        else: lign(x, yy + 13.4, 96)
    y = exo(y + 52, 5); h = (289 - y) / 5
    for i, (a, b) in enumerate(T_(5, 1)): txt(8, y + i * h, 104, h, a, 11.5); B = re.split(r'\s*/\s*', b); [txt(114 + j * 29.3, y + i * h + .6, 28.4, h - 1.2, t, 11, boite=True, al='c', marge=(0, 0)) for j, t in enumerate(B)]
    print('page 1', round(h, 1)); y = exo(tete(2), 6); txt(8, y, 194, 8, T_(6, 1), 14, al='c'); y = seyes(8, y + 9, 194, 4) + 3; y = exo(y, 7)
    for i in range(4): txt(8 + i * 49, y, 47, 5, f'{i + 1}.', 10, True, marge=(0, 0)); z = seyes(8 + i * 49, y + 5, 47, 2)
    y = exo(z + 3, 8); nb = 17; y = seyes(8, y, 194, nb) + 3; txt(8, y, 194, 18, ['Je relis avant de rendre :', '☐ Mon nom est écrit.        ☐ Chaque phrase commence par une majuscule et finit par un point.', '☐ J\'ai laissé un espace entre les mots.        ☐ J\'ai répondu à tous les exercices.'], 10.5, boite=True, fill=G3, trait=None, marge=(4, 1), interl=1.2); print('page 2', y + 18)
L.sauver(sortie)
