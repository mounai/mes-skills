"""Moteur des PowerPoint du soutien : charte, formes, animations natives, chronomètres.
Unité : le pixel d'une diapositive 1280 × 720. Les effets reprennent les écritures produites par PowerPoint lui-même."""
import re, os, struct, math, io, wave
from lxml import etree
from pptx import Presentation
from pptx.util import Emu, Pt
from pptx.enum.shapes import MSO_SHAPE as F, MSO_CONNECTOR
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.dml.color import RGBColor
from pptx.oxml.ns import qn
from pptx.opc.package import Part
from pptx.opc.packuri import PackURI
from PIL import ImageFont, Image, ImageDraw, ImageFilter

import langue; from langue import AR, tr, ARA
ICI = os.path.dirname(os.path.abspath(__file__)); IMG = os.environ.get('SOUTIEN_IMG', '/tmp/gen/img5')
PX = 9525; L, H = 1280, 720
BRUN, OR, ORF, CREME, ENCRE = '713D1C', 'FDE9B8', 'D4A21E', 'FFF9EE', '2B211B'
ORANGE, TEAL, VERT, VERTC, ROUGE, ROUGEC, GRIS, BLANC = 'C2571A', '176068', '1F7A3D', 'E3F4E6', 'B3261E', 'FCE8E6', '6B625A', 'FFFFFF'
ROSE, BLEU, BLEUC, ORANGEC, TEALC = 'EBD9CC', '1F4FA3', 'E4ECFA', 'FCE7D9', 'DDF0F1'
TITRE, TEXTE = 'Cambria', 'Arial'
NOMBRES = 'zéro un deux trois quatre cinq six sept huit neuf dix onze douze treize quatorze quinze seize'.split()
def en_lettres(n):
    if n >= 100: return ('cent ' + (en_lettres(n - 100) if n > 100 else '')).strip()
    if n >= 80: return 'quatre-vingts' if n == 80 else 'quatre-vingt-' + en_lettres(n - 80)
    if n >= 70: return 'soixante et onze' if n == 71 else 'soixante-' + en_lettres(n - 60)
    if n < 17: return NOMBRES[n]
    if n < 20: return 'dix-' + NOMBRES[n - 10]
    d = {2: 'vingt', 3: 'trente', 4: 'quarante', 5: 'cinquante', 6: 'soixante'}[n // 10]; u = n % 10
    return d if not u else d + (' et un' if u == 1 else '-' + NOMBRES[u])

_pol = {}
def police(pt, gras=False, titre=False, ar=False):
    k = (round(pt * 10), gras, titre, ar)
    if k not in _pol:
        f = ('/Caladea-Bold.ttf' if gras else '/Caladea-Regular.ttf') if titre else ('/LiberationSans-Bold.ttf' if gras else '/LiberationSans-Regular.ttf')
        if ar: f = '/DejaVuSans-Bold.ttf' if gras else '/DejaVuSans.ttf'       # plus large que l'arabe d'Arial : marge de sécurité
        import subprocess
        if f not in _pol: _pol[f] = [l.split(':')[0] for l in subprocess.run(['fc-list'], capture_output=True, text=True).stdout.splitlines() if f in l][0]
        _pol[k] = ImageFont.truetype(_pol[f], round(pt * 10))
    return _pol[k]
def largeur(t, pt, gras=False, titre=False):
    if AR:
        t = tr(t, False)
        if ARA.search(t): return sum(police(pt, gras, titre, bool(ARA.search(m))).getlength(m) for m in re.split(r'(\s+)', t)) / 10 / .75
    return police(pt, gras, titre).getlength(t) / 10 / .75   # en px

def cloche(chemin):
    """Une cloche douce (deux partiels amortis), créée ici : aucun son extérieur."""
    n, fr = int(1.6 * 22050), 22050; w = wave.open(chemin, 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(fr)
    w.writeframes(b''.join(struct.pack('<h', int(9500 * sum(a * math.sin(2 * math.pi * f * i / fr) * math.exp(-i / fr * d) for f, a, d in ((880, 1, 3), (1760, .5, 4.5), (2640, .25, 6))) * min(1, i / 60))) for i in range(n))); w.close()

def sonnette(img, base):
    """La sonnerie d'arrêt : la cloche bouge et sonne deux coups francs, comme dans les dictées 3AC. Petite vidéo, lancée seule à la fin du temps."""
    import subprocess
    if os.path.exists(base + '.mp4'): return
    n, fr = int(1.9 * 44100), 44100; w = wave.open(base + '.wav', 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(fr); coup = lambda t: 0 if t < 0 else sum(a * math.sin(2 * math.pi * f * t) * math.exp(-t * d) for f, a, d in ((880, 1, 4.2), (1760, .35, 6), (2640, .15, 9))) * min(1, t * 400)
    v = [coup(i / fr) + coup(i / fr - .42) for i in range(n)]; m = max(abs(x) for x in v); w.writeframes(b''.join(struct.pack('<h', int(29000 * x / m)) for x in v)); w.close()
    os.makedirs(base + '-f', exist_ok=True); c = Image.open(img).convert('RGBA').resize((300, 300), Image.LANCZOS)
    for k in range(48): t = k / 25; a = 16 * math.sin(2 * math.pi * 5 * t) * math.exp(-1.6 * t) if k < 44 else 0; im = Image.new('RGB', (360, 360), 'white'); r = c.rotate(a, Image.BICUBIC, center=(150, 30)); im.paste(r, (30, 30), r); im.save(f'{base}-f/{k:03d}.png'); (k == 0 or k == 47) and im.save(base + ('-debut.png' if k == 0 else '-fin.png'))
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', '25', '-i', base + '-f/%03d.png', '-i', base + '.wav', '-c:v', 'libx264', '-profile:v', 'high', '-level', '4.0', '-pix_fmt', 'yuv420p', '-crf', '20', '-c:a', 'aac', '-b:a', '96k', '-ar', '44100', '-movflags', '+faststart', '-shortest', base + '.mp4'], check=True)

def fond(chemin):
    im = Image.new('RGB', (1280, 720), '#' + CREME); c = Image.new('RGB', im.size, '#' + CREME); d = ImageDraw.Draw(c)
    d.ellipse((-260, 430, 300, 960), fill='#FFEFC2'); d.ellipse((1000, -260, 1500, 220), fill='#FBE3DA'); d.ellipse((1060, 560, 1480, 900), fill='#E6F1EA'); d.ellipse((-200, -220, 180, 120), fill='#F3ECDD')
    c.filter(ImageFilter.GaussianBlur(36)).save(chemin, optimize=True)

NS = 'xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main" xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"'

def typo(t):
    if AR and ARA.search(t): return langue.bidi(t)
    """Espaces insécables : ponctuation, milliers, unités."""
    t = re.sub(r' ([?!:;»%])', '\u00a0\\1', t).replace('« ', '«\u00a0').replace('= …', '=\u00a0…'); t = re.sub(r'(?<=\d) (?=\d{3}(?!\d))', '\u00a0', t)
    return re.sub(r'(\d) (?=(DH|km|cm|mm|m|kg|g|h|min|L|cL|mL|cm²|m²)\b)', '\\1\u00a0', re.sub(r'(\d) h (?=\d\d)', '\\1\u00a0h\u00a0', t))
class Deck:
    def __init__(self, titre, etapes, sujet='', etats=False):
        self.etats, self.etapes, self.diapos, self.guide = etats, etapes, [], []
        p = self.p = Presentation(); p.slide_width, p.slide_height = Emu(L * PX), Emu(H * PX)
        cp = p.core_properties; cp.title, cp.author, cp.subject, cp.keywords, cp.comments = tr(titre), 'École ELHOUAOUES, soutien scolaire', tr(sujet), '', ''
        os.makedirs(IMG, exist_ok=True); fnd = IMG + '/fond.png'; fond(fnd); self.son = IMG + '/cloche.wav'; cloche(self.son)
        # une seule mise en page : « Titre seul »
        m = p.slide_master; garder = p.slide_layouts[5]
        for lay in list(p.slide_layouts):
            if lay is not garder: p.slide_layouts.remove(lay)
        self.lay = garder
        for src in (m, garder):
            for ph in list(src.placeholders):
                if ph.placeholder_format.type is not None and 'TITLE' in str(ph.placeholder_format.type):
                    ph.left, ph.top, ph.width, ph.height = [Emu(int(v * PX)) for v in (48, 48, 1184, 56)]
                elif src is garder: ph._element.getparent().remove(ph._element)
                else: 
                    ph.left, ph.top, ph.width, ph.height = [Emu(int(v * PX)) for v in {'BODY': (48, 168, 1184, 480), 'DATE': (48, 670, 200, 30), 'FOOTER': (440, 670, 400, 30)}.get(str(ph.placeholder_format.type).split('.')[-1].split(' ')[0], (1000, 670, 232, 30))]
        img, rid = m.part.get_or_add_image_part(fnd); cs = m._element.cSld
        for b in cs.findall(qn('p:bg')): cs.remove(b)
        cs.insert(0, etree.fromstring(f'<p:bg {NS}><p:bgPr><a:blipFill dpi="0" rotWithShape="1"><a:blip r:embed="{rid}"/><a:srcRect/><a:stretch><a:fillRect/></a:stretch></a:blipFill><a:effectLst/></p:bgPr></p:bg>'))
        th = [r.target_part for r in m.part.rels.values() if r.reltype.endswith('/theme')][0]; x = etree.fromstring(th.blob); A = '{http://schemas.openxmlformats.org/drawingml/2006/main}'
        for k, v in dict(dk1=ENCRE, lt1=BLANC, dk2=BRUN, lt2=CREME, accent1=BRUN, accent2=ORF, accent3=ORANGE, accent4=TEAL, accent5=VERT, accent6=BLEU).items():
            e = x.find(f'.//{A}clrScheme/{A}{k}'); [e.remove(c) for c in list(e)]; etree.SubElement(e, A + 'srgbClr').set('val', v)
        x.set('name', 'Soutien'); x.find(f'.//{A}majorFont/{A}latin').set('typeface', TITRE); x.find(f'.//{A}minorFont/{A}latin').set('typeface', TEXTE); th._blob = etree.tostring(x, xml_declaration=True, encoding='UTF-8', standalone=True)
        ts = m._element.find('.//' + qn('p:titleStyle') + '/' + qn('a:lvl1pPr')); ts.set('algn', 'r' if AR else 'l'); AR and ts.set('rtl', '1'); rp = ts.find(qn('a:defRPr')); rp.set('sz', '3000'); rp.set('b', '1')
        sf = rp.find(qn('a:solidFill')); [sf.remove(c) for c in list(sf)]; etree.SubElement(sf, qn('a:schemeClr')).set('val', 'tx2')
        self._total = None
    def total(self, n): self._total = n

    def diapo(self, fn, **k):
        """fn(d) dessine une diapositive. En mode « états », une image fixe est produite pour chaque clic."""
        if not self.etats:
            d = Diapo(self, **k); fn(d); d.finir(); self.diapos.append(d); return d
        num = len(self.diapos) + 1
        d = Diapo(self, numero=num, **k); fn(d); n = len(d.clics); d.garder(0); self.diapos.append(d)
        for i in range(1, n):
            e = Diapo(self, numero=num, **k); fn(e); e.garder(i)
        return d
    def sauver(self, chemin): self.p.save(chemin)

ALG = {'g': PP_ALIGN.LEFT, 'c': PP_ALIGN.CENTER, 'd': PP_ALIGN.RIGHT}; ANC = {'h': MSO_ANCHOR.TOP, 'm': MSO_ANCHOR.MIDDLE, 'b': MSO_ANCHOR.BOTTOM}

class Bloc:
    def __init__(s, d, cle=None): s.d = d; s.cle = cle
    def __enter__(s): s.avant = s.d.bloc_; s.d.nbloc += 1; s.d.bloc_ = s.cle or s.avant or f'b{s.d.nbloc}'; return s
    def __exit__(s, *a): s.d.bloc_ = s.avant
class Diapo:
    def __init__(self, deck, titre=None, etape=None, consigne=None, numero=None, cachee=False, minutes=None, activite=None, nu=False, fluide=False):
        self.deck, self.titre, self.etape, self.minutes, self.activite, self.cachee = deck, titre, etape, minutes, activite, cachee
        self.num = numero or len(deck.diapos) + 1; self.s = deck.p.slides.add_slide(deck.lay); self.alertes = []
        self.clics = [dict(eff=[], fais='La diapositive s\'affiche.', dis='', rep='', auto=True)]; self.interactifs = []; self.grp = {}; self.sons = None; self.videos = []; self.fluide = fluide
        self.blocs, self.bloc_, self.nbloc, self.fich = {}, None, 0, {}; t = self.s.shapes.title; t.text_frame.text = typo(tr(titre or '')); b = t.text_frame._txBody.bodyPr
        for a in ('lIns', 'rIns', 'tIns', 'bIns'): b.set(a, '0')
        b.set('anchor', 'ctr'); [b.remove(c) for c in list(b)]; etree.SubElement(b, qn('a:noAutofit'))
        if titre and largeur(titre, 30, True, True) > 1184: self.alertes.append('titre trop long')
        if nu: return
        if cachee: self.s._element.set('show', '0')
        if etape is not None: self.barre(etape)
        if consigne: self.consigne(consigne)
        txt = f'{self.num} · {(langue.en_lettres if AR else en_lettres)(self.num)}'; w = largeur(txt, 12, True) + 40
        self.forme(F.ROUNDED_RECTANGLE, (L - w) / 2, 678, w, 26, BRUN, None, txt, 12, True, BLANC, ray=.5, nom='Numéro')

    # ---- formes
    def bloc(self):
        """with d.bloc(): … garde l'ordre de gauche à droite dans la version arabe (calculs, tableaux de numération)."""
        return Bloc(self)
    def _nom(self, sh, nom, alt=None):
        if AR:
            if self.bloc_: self.blocs[sh.shape_id] = self.bloc_
            if alt is not None: a = tr(alt, False); alt = a if ARA.search(a) or not langue.LAT.search(a) else 'رسم توضيحي'
        if nom: sh.name = nom
        if alt is not None: sh._element.xpath('.//p:cNvPr')[0].set('descr', alt)
        return sh
    def forme(self, type_, x, y, w, h, fill=BLANC, ligne=BRUN, texte=None, pt=20, gras=False, coul=ENCRE, al='c', an='m', ep=1.5, ray=None, nom=None, marge=(8, 4), tirets=False, adj=None, titre=False, interl=None, ombre=False, transp=None):
        sh = self.s.shapes.add_shape(type_, *[Emu(int(round(v * PX))) for v in (x, y, w, h)])
        st = sh._element.find(qn('p:style'))
        if st is not None: sh._element.remove(st)
        if fill: sh.fill.solid(); sh.fill.fore_color.rgb = RGBColor.from_string(fill)
        else: sh.fill.background()
        if transp and fill: etree.SubElement(sh._element.spPr.find(qn('a:solidFill'))[0], qn('a:alpha')).set('val', str(int((100 - transp) * 1000)))
        if ligne: sh.line.color.rgb = RGBColor.from_string(ligne); sh.line.width = Pt(ep)
        else: sh.line.fill.background()
        if tirets: etree.SubElement(sh.line._get_or_add_ln(), qn('a:prstDash')).set('val', 'dash')
        if ray is not None and type_ == F.ROUNDED_RECTANGLE: sh.adjustments[0] = ray if ray <= .5 and ray != 0 else min(.5, ray / min(w, h))
        if adj: 
            for i, a in enumerate(adj): sh.adjustments[i] = a
        if ombre: sh._element.spPr.append(etree.fromstring(f'<a:effectLst {NS}><a:outerShdw blurRad="76200" dist="25400" dir="5400000" algn="t" rotWithShape="0"><a:srgbClr val="713D1C"><a:alpha val="18000"/></a:srgbClr></a:outerShdw></a:effectLst>'))
        self._ecrire(sh, texte, pt, gras, coul, al, an, marge, titre, interl, w, h); return self._nom(sh, nom)
    def texte(self, x, y, w, h, texte, pt=20, gras=False, coul=ENCRE, al='g', an='h', nom=None, titre=False, interl=None, marge=(0, 0), plie=True):
        sh = self.s.shapes.add_textbox(*[Emu(int(round(v * PX))) for v in (x, y, w, h)])
        self._ecrire(sh, texte, pt, gras, coul, al, an, marge, titre, interl, w, h, plie); return self._nom(sh, nom)
    def _ecrire(self, sh, texte, pt, gras, coul, al, an, marge, titre, interl, w, h, plie=True):
        tf = sh.text_frame; tf.word_wrap = plie; tf.vertical_anchor = ANC[an]; tf.margin_left = tf.margin_right = Emu(int(marge[0] * PX)); tf.margin_top = tf.margin_bottom = Emu(int(marge[1] * PX))
        if texte is None: return
        paras = texte if isinstance(texte, list) else [texte]; haut = 0
        if AR: return self._ecrire_ar(tf, paras, pt, gras, coul, al, titre, interl, w - 2 * marge[0], h - 2 * marge[1], plie, texte)
        for i, para in enumerate(paras):
            p = tf.paragraphs[0] if i == 0 else tf.add_paragraph(); p.alignment = ALG[al]
            if interl: p.line_spacing = interl
            runs = para if isinstance(para, (list, tuple)) and not isinstance(para, str) else [para]; brut = []
            for r in runs:
                t, o = (r, {}) if isinstance(r, str) else (r[0], r[1]); z = p.add_run(); t = typo(t); z.text = t; f = z.font; f.size = Pt(o.get('pt', pt)); f.bold = o.get('gras', gras); f.italic = o.get('ital') or None
                f.color.rgb = RGBColor.from_string(o.get('coul', coul)); z._r.get_or_add_rPr().set('lang', 'fr-FR')
                if titre or o.get('titre'): f.name = TITRE
                if o.get('sou'): f.underline = True
                brut.append((t, o.get('pt', pt), o.get('gras', gras)))
            # contrôle du débordement (mêmes largeurs qu'Arial)
            mots = [(m, q, g) for t, q, g in brut for m in t.replace(' ', ' \0').split('\0') if m]; lig, cur = 1, 0; dispo = w - 2 * marge[0]
            for m, q, g in mots:
                lw = largeur(m, q, g, titre)
                if cur + largeur(m.rstrip(), q, g, titre) > dispo + .5 and cur > 0: lig += 1; cur = 0
                if largeur(m.rstrip(), q, g, titre) > dispo + 1: self.alertes.append(f'mot trop large « {m} »')
                cur += lw
            if not plie and lig > 1: lig = 1
            haut += lig * max([q for _, q, _ in brut] or [pt]) / .75 * 1.17 * (interl or 1)
        if haut > h - 2 * marge[1] + 2: self.alertes.append(f'texte trop haut ({haut:.0f} > {h - 2 * marge[1]:.0f}) « {str(texte)[:50]} »')
    def _ecrire_ar(self, tf, paras, pt, gras, coul, al, titre, interl, w, h, plie, texte):
        P = [langue.runs(p if isinstance(p, (list, tuple)) else [p]) for p in paras]; ech = 1; al = al if self.bloc_ else {'g': 'd', 'd': 'g'}.get(al, al)
        def mesure(e):
            haut, large = 0, 0
            for rs in P:
                lig, cur = 1, 0
                for t, o in rs:
                    q, g = o.get('pt', pt) * e, o.get('gras', gras)
                    for m in re.findall(r'\S+\s*', typo(t)):
                        lw, ln = largeur(m, q, g, titre), largeur(m.rstrip(), q, g, titre); large = max(large, ln)
                        if plie and cur + ln > w + .5 and cur > 0: lig += 1; cur = 0
                        cur += lw
                    if not plie: large = max(large, cur)
                haut += lig * max([o.get('pt', pt) * e for _, o in rs] or [pt]) / .75 * (1.32 if any(ARA.search(t) for t, _ in rs) else 1.17) * (interl or 1)
            return haut, large
        while ech > .55:
            a, b = mesure(ech)
            if a <= h + 2 and b <= w + 1: break
            ech -= .04
        else: self.alertes.append(f'texte arabe trop grand « {str(texte)[:60]} »')
        if ech < .7: self.alertes.append(f'texte arabe réduit à {ech:.2f} « {str(texte)[:60]} »')
        for i, rs in enumerate(P):
            p = tf.paragraphs[0] if i == 0 else tf.add_paragraph(); p.alignment = ALG[al]; ar = any(ARA.search(t) for t, _ in rs)
            if ar: p._p.get_or_add_pPr().set('rtl', '1')
            if interl: p.line_spacing = interl
            for t, o in rs:
                if not t: continue
                z = p.add_run(); z.text = typo(t); f = z.font; f.size = Pt(round(o.get('pt', pt) * ech * 2) / 2); f.bold = o.get('gras', gras); f.italic = (o.get('ital') or None) if not ar else None; f.color.rgb = RGBColor.from_string(o.get('coul', coul))
                if titre or o.get('titre'): f.name = TITRE
                if o.get('sou'): f.underline = True
                r = z._r.get_or_add_rPr(); r.set('lang', 'ar-MA' if ARA.search(t) else 'fr-FR'); etree.SubElement(r, qn('a:cs')).set('typeface', TEXTE)
    def miroir(self):
        """Version arabe : la diapositive se lit de droite à gauche. Les blocs (calculs) se déplacent d'une pièce, sans s'inverser."""
        if not AR: return
        T = {s.shape_id: s for s in self.s.shapes}; B = {}
        for i, b in self.blocs.items():
            if i in T: s = T[i]; q = B.setdefault(b, [1e12, -1e12]); q[0] = min(q[0], s.left); q[1] = max(q[1], s.left + s.width)
        for i, s in T.items():
            e = s._element; b = self.blocs.get(i)
            if b: s.left = Emu(int(s.left + L * PX - B[b][0] - B[b][1])); continue
            if e.tag == qn('p:sp') and e.find(qn('p:spPr')).find(qn('a:xfrm')) is None: continue
            s.left = Emu(L * PX - s.left - s.width); sp = e.find(qn('p:spPr')); x = sp.find(qn('a:xfrm')); g = sp.find(qn('a:prstGeom'))
            if sp.find(qn('a:custGeom')) is not None or (g is not None and g.get('prst') in ('rightArrow', 'line')) or re.match(r'(amine|lila|samir|salma|maitre|eleve)', self.fich.get(i, '')): x.set('flipH', '1')
            if g is not None and 'Callout' in g.get('prst', ''):
                for q in g.iter(qn('a:gd')):
                    if q.get('name') == 'adj1': q.set('fmla', f'val {-int(q.get("fmla").split()[1])}')
            bp = e.find('.//' + qn('a:bodyPr'))
            if bp is not None and bp.get('lIns') != bp.get('rIns'): l, r = bp.get('lIns', '91440'), bp.get('rIns', '91440'); bp.set('lIns', r); bp.set('rIns', l)
        for eff in [c['eff'] for c in self.clics] + [e for _, e in self.interactifs]:
            for e in eff:
                if e['sh'].shape_id in self.blocs: continue
                c = e['corps']
                if 'wipe(left)' in c: e['corps'] = c.replace('wipe(left)', 'wipe(right)'); e['sub'] = 2
                elif 'wipe(right)' in c: e['corps'] = c.replace('wipe(right)', 'wipe(left)'); e['sub'] = 8
                elif 'path="' in c:
                    z = re.search(r'path="([^"]*)"', c)[1].split(' '); k = 0
                    for j, v in enumerate(z):
                        if v in 'MLE': k = 0; continue
                        if k == 0: z[j] = f'{-float(v):.5f}'
                        k += 1
                    e['corps'] = re.sub(r'path="[^"]*"', 'path="' + ' '.join(z) + '"', c)
    def image(self, nom, x, y, w=None, h=None, alt='', de=None):
        ch = nom if os.path.isabs(nom) else f'{IMG}/{nom}.png'; iw, ih = Image.open(ch).size
        if w and h:
            r = min(w / iw, h / ih); x += (w - iw * r) / 2; y += (h - ih * r) / 2; w, h = iw * r, ih * r
        elif w: h = ih * w / iw
        else: w = iw * h / ih
        sh = self.s.shapes.add_picture(ch, *[Emu(int(round(v * PX))) for v in (x, y, w, h)])
        if AR: self.fich[sh.shape_id] = os.path.basename(ch)
        return self._nom(sh, de or 'Illustration', alt or 'Illustration')
    def ligne(self, x1, y1, x2, y2, coul=BRUN, ep=2, tirets=False, fleche=False, nom='Trait'):
        return self.trace([(x1, y1), (x2, y2)], coul, ep, nom, fleche, tirets)
    def trace(self, pts, coul=BLEU, ep=6, nom='Tracé', fleche=False, tirets=False):
        """Ligne libre, bouts ronds, modifiable dans PowerPoint (« Modifier les points »)."""
        xs, ys = [p[0] for p in pts], [p[1] for p in pts]; x0, y0 = min(xs), min(ys); w, h = max(max(xs) - x0, .5), max(max(ys) - y0, .5); E = lambda v: int(round(v * PX))
        sh = self.s.shapes.add_shape(F.RECTANGLE, E(x0), E(y0), E(w), E(h)); st = sh._element.find(qn('p:style')); sh._element.remove(st); sp = sh._element.spPr
        g = sp.find(qn('a:prstGeom')); W, HH = E(w), E(h)
        chem = ''.join(f'<a:{"moveTo" if i == 0 else "lnTo"}><a:pt x="{min(W, E(px - x0))}" y="{min(HH, E(py - y0))}"/></a:{"moveTo" if i == 0 else "lnTo"}>' for i, (px, py) in enumerate(pts))
        sp.replace(g, etree.fromstring(f'<a:custGeom {NS}><a:avLst/><a:gdLst/><a:ahLst/><a:cxnLst/><a:rect l="0" t="0" r="r" b="b"/><a:pathLst><a:path w="{W}" h="{HH}" fill="none">{chem}</a:path></a:pathLst></a:custGeom>'))
        sp.append(etree.fromstring(f'<a:noFill {NS}/>')); sp.append(etree.fromstring(f'<a:ln {NS} w="{int(ep * 9525)}" cap="rnd"><a:solidFill><a:srgbClr val="{coul}"/></a:solidFill>' + ('<a:prstDash val="sysDot"/>' if tirets else '') + '<a:round/>' + ('<a:tailEnd type="triangle" w="med" len="med"/>' if fleche else '') + '</a:ln>'))
        return self._nom(sh, nom)
    def lien(self, sh, cible):
        sh.click_action.target_slide = cible.s

    # ---- charte
    def barre(self, actif):
        e = self.deck.etapes; ws = [largeur(t, 11, True) + 26 for t in e]; tot = sum(ws) + 6 * (len(e) - 1); x = L - 48 - tot
        for i, (t, w) in enumerate(zip(e, ws)):
            self.forme(F.ROUNDED_RECTANGLE, x, 14, w, 24, BRUN if i == actif else ROSE if i < actif else BLANC, BRUN if i <= actif else 'CDBBAE', t, 11, True, BLANC if i == actif else BRUN if i < actif else GRIS, ray=.5, ep=.75, nom=f'Étape {i + 1}', marge=(2, 0)); x += w + 6
        self.texte(48, 14, 420, 24, getattr(self.deck, 'entete', ''), 11, True, GRIS, an='m', nom='Séance')
    def consigne(self, t, y=108, picto='consigne'):
        w = min(1184, largeur(t, 20, True) + 78); n = 1 if largeur(t, 20, True) + 78 <= 1184 else 2; h = 42 if n == 1 else 68
        self.forme(F.ROUNDED_RECTANGLE, 48, y, w, h, OR, BRUN, t, 20, True, BRUN, 'g', ray=21, nom='Consigne', marge=(0, 2)).text_frame.margin_left = Emu(54 * PX)
        self.forme(F.OVAL, 52, y + h / 2 - 17, 34, 34, BRUN, None, nom='Disque'); self.image('p-megaphone', 59, y + h / 2 - 10, 20, 20, 'Consigne'); return y + h
    def pastille(self, x, y, t, r=17, fill=BRUN, coul=BLANC, pt=15, nom=None): return self.forme(F.OVAL, x, y, 2 * r, 2 * r, fill, None, str(t), pt, True, coul, nom=nom or f'Pastille {t}', marge=(0, 0))
    def carte(self, x, y, w, h, fill=BLANC, ligne='E3D3C3', **k): return self.forme(F.ROUNDED_RECTANGLE, x, y, w, h, fill, ligne, ray=k.pop('ray', 16), ombre=True, nom=k.pop('nom', 'Carte'), **k)
    def bulle(self, x, y, w, h, texte, vers, pt=22, coul=BRUN, fill=BLANC, nom='Bulle', pensee=False, **k):
        """Bulle dont la pointe va vers le point donné (x, y)."""
        ax, ay = (vers[0] - (x + w / 2)) / w, (vers[1] - (y + h / 2)) / h
        return self.forme(F.CLOUD_CALLOUT if pensee else F.ROUNDED_RECTANGULAR_CALLOUT, x, y, w, h, fill, coul, texte, pt, adj=[ax, ay] if pensee else [ax, ay, .16667], ep=2, nom=nom, marge=(16, 8), **k)
    def etiquette(self, x, y, t, fill=BRUN, coul=BLANC, pt=14, nom=None, h=28):
        w = largeur(t, pt, True) + 28; return self.forme(F.ROUNDED_RECTANGLE, x, y, w, h, fill, None, t, pt, True, coul, ray=.5, nom=nom or 'Étiquette', marge=(2, 0))

    # ---- animations
    def clic(self, fais='', dis='', rep='', auto=False): self.clics.append(dict(eff=[], fais=fais, dis=dis, rep=rep, auto=auto)); return self
    def _eff(self, sh, classe, t, corps, preset, sub=0, ou=None, attr='', son=False, etend=0):
        (ou if ou is not None else self.clics[-1]['eff']).append(dict(sh=sh, classe=classe, t=int(t), corps=corps, preset=preset, sub=sub, attr=attr, son=son)); return int(t) + etend
    def entre(self, sh, effet='fondu', t=0, dur=400, son=False, ou=None):
        if isinstance(sh, (list, tuple)): return max(self.entre(s, effet, t, dur, son and i == 0, ou) for i, s in enumerate(sh))
        vis = '<p:set><p:cBhvr><p:cTn id="@" dur="1" fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst></p:cTn><p:tgtEl><p:spTgt spid="$"/></p:tgtEl><p:attrNameLst><p:attrName>style.visibility</p:attrName></p:attrNameLst></p:cBhvr><p:to><p:strVal val="visible"/></p:to></p:set>'
        if effet == 'net': return self._eff(sh, 'entr', t, vis, 1, ou=ou, son=son)
        f, pr, sub = {'fondu': ('fade', 10, 0), 'gauche': ('wipe(left)', 22, 8), 'bas': ('wipe(up)', 22, 1), 'haut': ('wipe(down)', 22, 4), 'droite': ('wipe(right)', 22, 2)}.get(effet, (None, 0, 0))
        if f: return self._eff(sh, 'entr', t, vis + f'<p:animEffect transition="in" filter="{f}"><p:cBhvr><p:cTn id="@" dur="{dur}"/><p:tgtEl><p:spTgt spid="$"/></p:tgtEl></p:cBhvr></p:animEffect>', pr, sub, ou, son=son, etend=dur)
        z = ''.join(f'<p:anim calcmode="lin" valueType="num"><p:cBhvr><p:cTn id="@" dur="{dur}" fill="hold"/><p:tgtEl><p:spTgt spid="$"/></p:tgtEl><p:attrNameLst><p:attrName>{a}</p:attrName></p:attrNameLst></p:cBhvr><p:tavLst><p:tav tm="0"><p:val><p:fltVal val="0"/></p:val></p:tav><p:tav tm="100000"><p:val><p:strVal val="#{a}"/></p:val></p:tav></p:tavLst></p:anim>' for a in ('ppt_w', 'ppt_h'))
        return self._eff(sh, 'entr', t, vis + z + f'<p:animEffect transition="in" filter="fade"><p:cBhvr><p:cTn id="@" dur="{dur}"/><p:tgtEl><p:spTgt spid="$"/></p:tgtEl></p:cBhvr></p:animEffect>', 53, 0, ou, son=son, etend=dur)
    def sort(self, sh, effet='fondu', t=0, dur=400, ou=None, son=False):
        if isinstance(sh, (list, tuple)): return max(self.sort(s, effet, t, dur, ou, son and i == 0) for i, s in enumerate(sh))
        cache = lambda q: f'<p:set><p:cBhvr><p:cTn id="@" dur="1" fill="hold"><p:stCondLst><p:cond delay="{q}"/></p:stCondLst></p:cTn><p:tgtEl><p:spTgt spid="$"/></p:tgtEl><p:attrNameLst><p:attrName>style.visibility</p:attrName></p:attrNameLst></p:cBhvr><p:to><p:strVal val="hidden"/></p:to></p:set>'
        if effet == 'net': return self._eff(sh, 'exit', t, cache(0), 1, ou=ou, son=son)
        f, pr, sub = {'fondu': ('fade', 10, 0), 'roue': ('wheel(1)', 21, 1), 'gauche': ('wipe(left)', 22, 8), 'droite': ('wipe(right)', 22, 2)}[effet]
        return self._eff(sh, 'exit', t, f'<p:animEffect transition="out" filter="{f}"><p:cBhvr><p:cTn id="@" dur="{dur}"/><p:tgtEl><p:spTgt spid="$"/></p:tgtEl></p:cBhvr></p:animEffect>' + cache(dur - 1), pr, sub, ou, son=son, etend=dur)
    def insiste(self, sh, t=0, dur=700, fois=1, pc=112, ou=None):
        return self._eff(sh, 'emph', t, f'<p:animScale><p:cBhvr><p:cTn id="@" dur="{dur // 2}" fill="hold"/><p:tgtEl><p:spTgt spid="$"/></p:tgtEl></p:cBhvr><p:by x="{pc}000" y="{pc}000"/></p:animScale>', 6, 0, ou, f' autoRev="1"' + (f' repeatCount="{fois * 1000}"' if fois > 1 else ''), etend=dur * fois)
    def chemin(self, sh, pts, t, dur, base, ou=None):
        """Déplacement le long de pts (px) ; base = position d'origine du point suivi (la pointe du stylo)."""
        p = [((x - base[0]) / L, (y - base[1]) / H) for x, y in pts]; s = f'M {p[0][0]:.5f} {p[0][1]:.5f} ' + ' '.join(f'L {a:.5f} {b:.5f}' for a, b in p[1:]) + ' E'
        return self._eff(sh, 'path', t, f'<p:animMotion origin="layout" path="{s}" pathEditMode="relative" rAng="0" ptsTypes="{"A" * len(p)}"><p:cBhvr><p:cTn id="@" dur="{int(dur)}" fill="hold"/><p:tgtEl><p:spTgt spid="$"/></p:tgtEl><p:attrNameLst><p:attrName>ppt_x</p:attrName><p:attrName>ppt_y</p:attrName></p:attrNameLst></p:cBhvr></p:animMotion>', 0, 0, ou, etend=int(dur))
    def au_clic_sur(self, sh): 
        """Clic sur un objet précis : les effets ajoutés à la liste rendue se lancent, dans n'importe quel ordre."""
        e = []; self.interactifs.append((sh, e)); return e
    def chrono(self, cx, cy, r, t, sec, pas=1, son=True, mode='s', dispar=True, ou=None, etiq=None):
        """Horloge native : le disque se vide, le nombre change, la cloche sonne. Rend l'instant de fin (ms)."""
        base = self.forme(F.OVAL, cx - r, cy - r, 2 * r, 2 * r, ROSE, None, nom='Chrono : fond'); part = self.forme(F.OVAL, cx - r, cy - r, 2 * r, 2 * r, ORANGE, None, nom=f'Chrono : temps ({sec} s)'); q = r * .74
        cen = self.forme(F.OVAL, cx - q, cy - q, 2 * q, 2 * q, BLANC, None, nom='Chrono : cadran'); obj = [base, part, cen]
        if etiq: obj.append(self.texte(cx - 90, cy + r + 4, 180, 24, etiq, 14, True, GRIS, 'c', nom='Chrono : légende'))
        self.entre(obj, 'fondu', t, 200, ou=ou); d0 = t + 200; self.sort(part, 'roue', d0, sec * 1000, ou=ou); prec = None
        for v in list(range(sec, 0, -pas)):
            txt = str(v) if mode == 's' else f'{v // 60}:{v % 60:02d}' if mode == 'ms' else f'{v // 60} min'
            n = self.texte(cx - q, cy - q, 2 * q, 2 * q, txt, r * (.62 if len(txt) < 3 else .42 if len(txt) < 5 else .32), True, BRUN, 'c', 'm', nom=f'Chrono : {txt}', plie=False); a = d0 + (sec - v) * 1000
            self.entre(n, 'net', a, ou=ou); self.sort(n, 'net', a + pas * 1000, ou=ou)
        fin = d0 + sec * 1000; z = q * .62
        if son and not self.deck.etats: base_ = IMG + '/sonnerie'; sonnette(IMG + '/p-cloche.png', base_); stop = self.video(base_, cx - z, cy - z, 2 * z, 2 * z, 'Cloche : le temps est fini'); self.entre(stop, 'fondu', fin, 100, ou=ou); self.joue(stop, 1900, fin, ou=ou)
        else: stop = self.image('p-cloche', cx - q * .55, cy - q * .55, q * 1.1, q * 1.1, 'Cloche : le temps est fini', 'Cloche'); self.entre(stop, 'zoom', fin, 300, ou=ou)
        obj += [stop]
        self.dernier_chrono = obj; return fin + 300

    # ---- vidéos (Manim), intégrées au fichier
    def video(self, base, x, y, w, h, alt):
        """base.mp4, base-debut.png, base-fin.png. L'image de départ prolonge la vidéo précédente ; rien ne bouge avant le clic."""
        if self.deck.etats: a = self.image(base + '-debut.png', x, y, w, h, alt); a._fin = self.image(base + '-fin.png', x, y, w, h, alt); self._finv = a._fin; return a
        sh = self.s.shapes.add_movie(base + '.mp4', *[Emu(int(round(v * PX))) for v in (x, y, w, h)], poster_frame_image=base + '-debut.png', mime_type='video/mp4'); self._nom(sh, 'Animation', alt); self.videos.append(sh); [h.getparent().remove(h) for h in list(sh._element.iter(qn('a:hlinkClick')))]
        for o in self.s._element.findall(qn('p:timing')): self.s._element.remove(o)
        return sh
    def joue(self, sh, dur, t=0, ou=None):
        if self.deck.etats: 
            if ou is None: self.entre(self._finv, 'net', t)
            return t + dur
        return self._eff(sh, 'mediacall', t, f'<p:cmd type="call" cmd="playFrom(0.0)"><p:cBhvr><p:cTn id="@" dur="{int(dur)}" fill="hold"/><p:tgtEl><p:spTgt spid="$"/></p:tgtEl></p:cBhvr></p:cmd>', 1, 0, ou, etend=int(dur))
    # ---- écriture du minutage
    def _son(self):
        if not self.sons:
            pk = self.s.part.package
            part = getattr(self.deck, '_partson', None)
            if part is None: part = self.deck._partson = Part(PackURI('/ppt/media/cloche.wav'), 'audio/wav', pk, open(self.deck.son, 'rb').read())
            self.sons = self.s.part.relate_to(part, 'http://schemas.openxmlformats.org/officeDocument/2006/relationships/audio')
        return self.sons
    def _bloc(self, eff, premier, comm=''):
        """Un clic = un groupe ; chaque effet a son délai propre, donc la synchronisation ne dérive pas."""
        out = []
        for i, e in enumerate(eff):
            idf = e['sh'].shape_id; estsp = e['sh']._element.tag == qn('p:sp'); g = ''
            if estsp: n = self.grp.get(idf, 0); g = f' grpId="{n}"'; self.grp[idf] = n + 1
            n1 = self._id(); corps = e['corps'].replace('$', str(idf))
            while '@' in corps: corps = corps.replace('@', str(self._id()), 1)
            sub = ''
            if e['son']: sub = f'<p:subTnLst><p:audio><p:cMediaNode><p:cTn display="0" masterRel="sameClick"><p:stCondLst><p:cond evt="begin" delay="0"><p:tn val="{n1}"/></p:cond></p:stCondLst><p:endCondLst><p:cond evt="onStopAudio" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:endCondLst></p:cTn><p:tgtEl><p:sndTgt r:embed="{self._son()}" name="cloche.wav"/></p:tgtEl></p:cMediaNode></p:audio></p:subTnLst>'
            nt = premier if i == 0 else 'withEffect'
            out.append(f'<p:par><p:cTn id="{n1}" presetID="{e["preset"]}" presetClass="{e["classe"]}" presetSubtype="{e["sub"]}"{e["attr"]} fill="hold"{g} nodeType="{nt}"><p:stCondLst><p:cond delay="{e["t"]}"/></p:stCondLst><p:childTnLst>{corps}</p:childTnLst>{sub}</p:cTn></p:par>')
        return out
    def _id(self): self._n += 1; return self._n
    def _groupe(self, eff, auto=False, inter=False):
        a, b = self._id(), self._id(); eff = sorted(eff, key=lambda e: e['t']); corps = ''.join(self._bloc(eff, 'withEffect' if auto else 'clickEffect'))
        cond = '<p:cond delay="indefinite"/>' + ('<p:cond evt="onBegin" delay="0"><p:tn val="2"/></p:cond>' if auto else '') if not inter else '<p:cond delay="0"/>'
        return f'<p:par><p:cTn id="{a}" fill="hold"><p:stCondLst>{cond}</p:stCondLst><p:childTnLst><p:par><p:cTn id="{b}" fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst><p:childTnLst>{corps}</p:childTnLst></p:cTn></p:par></p:childTnLst></p:cTn></p:par>'
    def finir(self):
        self.miroir()
        el = self.s._element; self._n = 2; gr = []
        for i, c in enumerate(self.clics):
            if c['eff']: gr.append(self._groupe(c['eff'], auto=(i == 0)))
            elif i: self.alertes.append(f'clic {i} sans effet')
        seqs = f'<p:seq concurrent="1" nextAc="seek"><p:cTn id="2" dur="indefinite" nodeType="mainSeq"><p:childTnLst>{"".join(gr)}</p:childTnLst></p:cTn><p:prevCondLst><p:cond evt="onPrev" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:prevCondLst><p:nextCondLst><p:cond evt="onNext" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:nextCondLst></p:seq>' if gr else ''
        for sh, eff in self.interactifs:
            n = self._id(); c = f'<p:cond evt="onClick" delay="0"><p:tgtEl><p:spTgt spid="{sh.shape_id}"/></p:tgtEl></p:cond>'
            seqs += f'<p:seq concurrent="1" nextAc="seek"><p:cTn id="{n}" restart="whenNotActive" fill="hold" evtFilter="cancelBubble" nodeType="interactiveSeq"><p:stCondLst>{c}</p:stCondLst><p:endSync evt="end" delay="0"><p:rtn val="all"/></p:endSync><p:childTnLst>{self._groupe(eff, inter=True)}</p:childTnLst></p:cTn><p:nextCondLst>{c}</p:nextCondLst></p:seq>'
        for v in self.videos: seqs += f'<p:video><p:cMediaNode vol="80000"><p:cTn id="{self._id()}" fill="hold" display="0"><p:stCondLst><p:cond delay="indefinite"/></p:stCondLst></p:cTn><p:tgtEl><p:spTgt spid="{v.shape_id}"/></p:tgtEl></p:cMediaNode></p:video>'
        if seqs:
            types = {s.shape_id: s for s in self.s.shapes}; bld = ''
            for idf, n in self.grp.items():
                fond_ = '' if types[idf]._element.xpath('./p:nvSpPr/p:cNvSpPr/@txBox') else ' animBg="1"'
                bld += ''.join(f'<p:bldP spid="{idf}" grpId="{g}"{fond_}/>' for g in range(n))
            x = etree.fromstring(f'<p:timing {NS}><p:tnLst><p:par><p:cTn id="1" dur="indefinite" restart="never" nodeType="tmRoot"><p:childTnLst>{seqs}</p:childTnLst></p:cTn></p:par></p:tnLst>' + (f'<p:bldLst>{bld}</p:bldLst>' if bld else '') + '</p:timing>')
            for old in el.findall(qn('p:timing')): el.remove(old)
            el.append(x)
        tr = etree.fromstring(f'<p:transition {NS} spd="med"><p:fade/></p:transition>'); tm = el.find(qn('p:timing'))
        None if self.fluide else tm.addprevious(tr) if tm is not None else el.append(tr)
        n = [f'Diapositive {self.num} : {self.titre}'] + ([f'Étape : {self.deck.etapes[self.etape]}' + (f' ({self.minutes} min)' if self.minutes else '')] if self.etape is not None else []) + ['']
        for i, c in enumerate(self.clics):
            if i == 0 and not (c['dis'] or c['rep']) : 
                if len(self.clics) > 1: continue
            n += [('À l\'affichage' if i == 0 else f'Clic {i}') + f' : {c["fais"]}'] + ([f'   Je dis : « {c["dis"]} »'] if c['dis'] else []) + ([f'   Réponse attendue : {c["rep"]}'] if c['rep'] else [])
        if AR:
            t_ = lambda x: typo(langue.tr(x)); n = [f'الشريحة {self.num}: {t_(self.titre or "")}'] + ([f'المرحلة: {t_(self.deck.etapes[self.etape])}' + (f' ({self.minutes} min)' if self.minutes else '')] if self.etape is not None else []) + ['']
            for i, c in enumerate(self.clics):
                if i == 0 and not (c['dis'] or c['rep']) and len(self.clics) > 1: continue
                n += [('عند العرض' if i == 0 else f'النقرة {i}') + f': {t_(c["fais"])}'] + ([f'   أقول: « {t_(c["dis"])} »'] if c['dis'] else []) + ([f'   الجواب المنتظر: {t_(c["rep"])}'] if c['rep'] else [])
        self.s.notes_slide.notes_text_frame.text = '\n'.join(n)
        if AR:
            for p in self.s.notes_slide.notes_text_frame.paragraphs: q = p._p.get_or_add_pPr(); q.set('algn', 'r'); q.set('rtl', '1')
        self.deck.guide.append(dict(num=self.num, titre=self.titre, etape=self.etape, minutes=self.minutes, activite=self.activite, clics=[{k: c[k] for k in ('fais', 'dis', 'rep')} for c in self.clics], cachee=self.cachee))
        if self.alertes: print(f'  ! diapo {self.num} « {self.titre} » :', *self.alertes, sep='\n      ')
    def garder(self, k):
        self.miroir()
        """Mode « états » : ne garde que ce qui est visible à la fin du clic k."""
        vis = {}
        for c in self.clics + [dict(eff=e) for _, e in self.interactifs]:
            for e in sorted(c['eff'], key=lambda e: e['t']):
                if e['classe'] in ('entr', 'exit') and e['sh'].shape_id not in vis: vis[e['sh'].shape_id] = (e['classe'] == 'exit')
        for c in self.clics[:k + 1]:
            for e in sorted(c['eff'], key=lambda e: e['t']):
                if e['classe'] in ('entr', 'exit'): vis[e['sh'].shape_id] = e['classe'] == 'entr'
                if e['classe'] == 'path':
                    z = re.search(r'path="([^"]*)"', e['corps']).group(1).split(' '); e['_f'] = (float(z[-3]), float(z[-2]))
        dep = {}
        for c in self.clics[:k + 1]:
            for e in sorted(c['eff'], key=lambda e: e['t']):
                if '_f' in e: dep[e['sh'].shape_id] = (e['sh'], e['_f'])
        for sh, (a, b) in dep.values(): sh.left, sh.top = Emu(sh.left + int(a * L * PX)), Emu(sh.top + int(b * H * PX))
        for s in list(self.s.shapes):
            if vis.get(s.shape_id) is False: s._element.getparent().remove(s._element)
