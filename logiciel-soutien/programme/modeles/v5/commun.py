"""Outils communs aux séances : images OpenMoji, texte arabe, toile (mêmes dessins dans PowerPoint et dans Word)."""
import json, os, subprocess, re
from moteur import *
from lxml import etree
OM = os.environ.get('OPENMOJI', '/tmp/om/x/package'); IDX = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'openmoji-idx.json')))
ICI = os.path.dirname(os.path.abspath(__file__))
def preparer(noms):
    """Rend les pictogrammes OpenMoji (CC BY-SA 4.0) en couleur et au trait noir ; nom = annotation anglaise."""
    t = []
    for n in sorted(set(noms)):
        h = IDX[n]; f = f'{IMG}/om-{n.replace(" ", "_")}'
        if not os.path.exists(f + '-nb.png'): t += [[f'{OM}/color/svg/{h}.svg', f + '.png'], [f'{OM}/black/svg/{h}.svg', f + '-nb.png']]
    if t: subprocess.run(['node', ICI + '/svg.js'], input=json.dumps(t), text=True, check=True)
def om(n):
    """Nom de fichier d'une image : « bus » (OpenMoji) ou « =lila » (dessin de la maison)."""
    if n[0] == '=': return n[1:]
    preparer([n]); return 'om-' + n.replace(' ', '_')

def arabe(sh):
    """Passe une zone de texte de droite à gauche, en arabe."""
    for p in sh._element.iter(qn('a:p')):
        pp = p.find(qn('a:pPr'))
        if pp is None: pp = etree.SubElement(p, qn('a:pPr')); p.remove(pp); p.insert(0, pp)
        pp.set('rtl', '1')
        for r in p.iter(qn('a:rPr')): r.set('lang', 'ar-MA'); [r.remove(z) for z in r.findall(qn('a:cs'))]; etree.SubElement(r, qn('a:cs')).set('typeface', 'Arial')
    return sh

class Toile:
    """Surface de dessin : (0, 0) en haut à gauche, unité = 1 px de diapositive multiplié par k. Rend des objets natifs."""
    def __init__(s, x, y, k=1): s.x, s.y, s.k = x, y, k
class ToilePPT(Toile):
    couleurs = True
    def __init__(s, d, x, y, k=1): super().__init__(x, y, k); s.d = d
    def rect(s, x, y, w, h, fill=BLANC, trait=ENCRE, ep=1.5, ray=None, nom='Case', tirets=False, transp=None): return s.d.forme(F.ROUNDED_RECTANGLE if ray else F.RECTANGLE, s.x + x * s.k, s.y + y * s.k, w * s.k, h * s.k, fill, trait, ep=ep, ray=ray, nom=nom, tirets=tirets, transp=transp)
    def rond(s, x, y, w, h, fill=BLANC, trait=ENCRE, ep=1.5, nom='Rond'): return s.d.forme(F.OVAL, s.x + x * s.k, s.y + y * s.k, w * s.k, h * s.k, fill, trait, ep=ep, nom=nom)
    def trait(s, x1, y1, x2, y2, coul=ENCRE, ep=3, nom='Trait', tirets=False): return s.d.ligne(s.x + x1 * s.k, s.y + y1 * s.k, s.x + x2 * s.k, s.y + y2 * s.k, coul, ep, tirets, nom=nom)
    def tri(s, pts, fill, trait=ENCRE, ep=2, nom='Figure'):
        a, b, c = pts; return [s.trait(*a, *b, trait, ep, nom), s.trait(*b, *c, trait, ep, nom), s.trait(*c, *a, trait, ep, nom)]
    def texte(s, x, y, w, h, t, pt, gras=True, coul=ENCRE, al='c', nom=None): return s.d.texte(s.x + x * s.k, s.y + y * s.k, w * s.k, h * s.k, t, max(9, round(pt * s.k * 2) / 2), gras, coul, al, 'm', nom=nom or f'Texte : {t}', plie=False)
    def image(s, n, x, y, w, h, alt=''): return s.d.image(om(n), s.x + x * s.k, s.y + y * s.k, w * s.k, h * s.k, alt or n)
if AR:
    import itertools; _num = itertools.count(1)
    def cle(s):
        if not hasattr(s, 'cle_'): s.cle_ = next(_num)      # id() est réutilisé par Python : numéro propre à chaque dessin
        return s.cle_
    def _garde(f):
        def g(s, *a, **k):
            with Bloc(s.d, f't{cle(s)}'): return f(s, *a, **k)
        return g
    for _n in ('rect', 'rond', 'trait', 'texte', 'image'): setattr(ToilePPT, _n, _garde(getattr(ToilePPT, _n)))
    def _gardew(f):
        def g(s, *a, **k):
            av, s.L.ltr = s.L.ltr, s.L.ltr or cle(s)
            try: return f(s, *a, **k)
            finally: s.L.ltr = av
        return g
GRIS_NB = {'EBC765': 'D9D9D9', 'DCE1E5': 'FFFFFF', 'C6D6EF': 'D9D9D9', 'F4CFB8': 'BDBDBD', ORANGE: '8A8A8A', TEAL: 'C9C9C9', ORF: 'D9D9D9', OR: 'EDEDED', ORANGEC: 'EDEDED', TEALC: 'EDEDED', VERTC: 'EDEDED', BLEUC: 'EDEDED', ROSE: 'EDEDED', ROUGEC: 'FFFFFF'}
class ToileWord(Toile):
    """k = millimètres par unité."""
    mini = 8
    def __init__(s, L, x, y, k): super().__init__(x, y, k); s.L = L; s.f = k / .264583
    def rect(s, x, y, w, h, fill=BLANC, trait=ENCRE, ep=1.5, ray=None, nom='Case', tirets=False, transp=None):
        if ray: s.L.boite(s.x + x * s.k, s.y + y * s.k, w * s.k, h * s.k, r=ray * s.k, fill=GRIS_NB.get(fill, fill if fill in (None, BLANC) else 'EDEDED'), trait='1A1A1A' if trait else None, ep=max(.75, ep * .6), tirets=tirets, nom=nom)
        else: s.L.forme('rect', s.x + x * s.k, s.y + y * s.k, w * s.k, h * s.k, GRIS_NB.get(fill, fill if fill in (None, BLANC) else 'EDEDED'), '1A1A1A' if trait else None, ep=max(.75, ep * .6), tirets=tirets, nom=nom)
    def rond(s, x, y, w, h, fill=BLANC, trait=ENCRE, ep=1.5, nom='Rond'): s.L.forme('ellipse', s.x + x * s.k, s.y + y * s.k, w * s.k, h * s.k, GRIS_NB.get(fill, BLANC if fill == BLANC else '1A1A1A') if fill else None, '1A1A1A', ep=max(.75, ep * .6), nom=nom)
    def trait(s, x1, y1, x2, y2, coul=ENCRE, ep=3, nom='Trait', tirets=False):
        q = max(.75, ep * .6); g = q * .3528; cl = 'BDBDBD' if coul == 'C9BDB1' else '1A1A1A'
        if abs(x2 - x1) < .5: return s.L.forme('rect', s.x + x1 * s.k - g / 2, s.y + min(y1, y2) * s.k, g, abs(y2 - y1) * s.k, cl, None, nom=nom)
        if abs(y2 - y1) < .5: return s.L.forme('rect', s.x + min(x1, x2) * s.k, s.y + y1 * s.k - g / 2, abs(x2 - x1) * s.k, g, cl, None, nom=nom)
        if x2 < x1: x1, y1, x2, y2 = x2, y2, x1, y1
        s.L.fleche(s.x + x1 * s.k, s.y + y1 * s.k, s.x + max(x2, x1 + .02) * s.k, s.y + (y2 if y2 != y1 else y1 + .02) * s.k, ep=max(.75, ep * .6))
    def tri(s, pts, fill, trait=ENCRE, ep=2, nom='Figure'): a, b, c = pts; s.trait(*a, *b, ep=ep); s.trait(*b, *c, ep=ep); s.trait(*c, *a, ep=ep)
    def texte(s, x, y, w, h, t, pt, gras=True, coul=ENCRE, al='c', nom=None):
        s.L.forme('rect', s.x + x * s.k - (1 if al == 'c' else 0), s.y + y * s.k - .6, w * s.k + (2 if al == 'c' else 0), h * s.k + 1.2, None, None, t, max(s.mini, round(pt * s.f * 2) / 2), gras, al=al, marge=(0, 0), nom=nom or 'Texte')
    def image(s, n, x, y, w, h, alt=''): s.L.image(om(n), s.x + x * s.k, s.y + y * s.k, w * s.k, h * s.k, alt or n)
if AR:
    for _n in ('rect', 'rond', 'trait', 'texte', 'image'): setattr(ToileWord, _n, _gardew(getattr(ToileWord, _n)))
