"""Fiches imprimables A4 en noir et blanc : formes et zones de texte natives de Word, placées au millimètre.
Chaque élément reste modifiable dans Word ; seules les bandes d'écriture et les dessins sont des images."""
import math, re, os
from docx import Document
from docx.shared import Mm, Pt
from docx.oxml import parse_xml
from docx.oxml.ns import qn
from PIL import Image, ImageDraw, ImageFont
from xml.sax.saxutils import escape
import moteur, ecriture, langue; from langue import AR, ARA
IMG = moteur.IMG; TMP = f'/tmp/gen/nb{os.getpid()}'; os.makedirs(TMP, exist_ok=True); __import__('atexit').register(__import__('shutil').rmtree, TMP, True); E = lambda mm: int(round(mm * 36000))
NS = 'xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" xmlns:wp="http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing" xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" xmlns:pic="http://schemas.openxmlformats.org/drawingml/2006/picture" xmlns:wps="http://schemas.microsoft.com/office/word/2010/wordprocessingShape" xmlns:mc="http://schemas.openxmlformats.org/markup-compatibility/2006"'
NOIR, G1, G2, G3, BL = '1A1A1A', '555555', 'BDBDBD', 'EDEDED', 'FFFFFF'
if not os.path.exists(IMG + '/main-nb.png'): _m = Image.open(IMG + '/main.png').convert('RGBA'); _g = _m.convert('LA').convert('RGBA'); _g.putalpha(_m.split()[3]); _g.save(IMG + '/main-nb.png')
typo = lambda t: re.sub(r' ([?!:;»])', '\u00a0\\1', t).replace('« ', '«\u00a0')
def larg(t, pt, gras=False): return moteur.largeur(t, pt, gras) * .75 * .352778     # mm

class Livret:
    def __init__(s, titre, pied):
        s.d = Document(); s.ltr = None; s.bl = {}; s.garde_ = []; s.n = 0; s.pied = pied; s.alertes = []; sec = s.d.sections[0]; sec.page_width, sec.page_height = Mm(210), Mm(297)
        sec.left_margin = sec.right_margin = Mm(12); sec.top_margin = Mm(10); sec.bottom_margin = Mm(8); sec.footer_distance = Mm(4); sec.header_distance = Mm(4); s.d.core_properties.title = titre; s.d.core_properties.author = 'École ELHOUAOUES, soutien scolaire'
        st = s.d.styles['Normal']; st.font.name = 'Arial'; st.font.size = Pt(11); st.element.rPr.rFonts.set(qn('w:eastAsia'), 'Arial'); st.element.rPr.rFonts.set(qn('w:cs'), 'Arial'); st.paragraph_format.space_after = Pt(0); s.np = 0
    def page(s):
        s.p = s.d.paragraphs[0] if s.np == 0 and s.d.paragraphs else s.d.add_paragraph(); s.np += 1
        if s.np > 1: s.p.paragraph_format.page_break_before = True
        s.nom = f'page {s.np}'
        return s
    def sauver(s, f):
        for L_ in s.bl.values():
            a, b = min(x for x, _, _ in L_), max(x + w for x, w, _ in L_)
            for x, w, e in L_: e.text = str(E(x + 210 - a - b))
        s.d.save(f); [print('  !', a) for a in s.alertes]; s.alertes = []
    def _ancre(s, x, y, w, h, corps, nom, uri, alt=''):
        x0 = x; x = 210 - x - w if AR and not s.ltr else x
        s.n += 1; g = f'<a:graphic><a:graphicData uri="{uri}">{corps}</a:graphicData></a:graphic>'
        an = f'<wp:anchor distT="0" distB="0" distL="0" distR="0" simplePos="0" relativeHeight="{251658240 + s.n * 1024}" behindDoc="0" locked="0" layoutInCell="1" allowOverlap="1"><wp:simplePos x="0" y="0"/><wp:positionH relativeFrom="page"><wp:posOffset>{E(x)}</wp:posOffset></wp:positionH><wp:positionV relativeFrom="page"><wp:posOffset>{E(y)}</wp:posOffset></wp:positionV><wp:extent cx="{E(w)}" cy="{E(h)}"/><wp:effectExtent l="0" t="0" r="0" b="0"/><wp:wrapNone/><wp:docPr id="{s.n}" name="{escape(nom)}" descr="{escape(alt, {chr(34): "&quot;"})}"/><wp:cNvGraphicFramePr/>{g}</wp:anchor>'
        dr = f'<w:drawing>{an}</w:drawing>'
        if 'wordprocessingShape' in uri: dr = f'<mc:AlternateContent><mc:Choice Requires="wps">{dr}</mc:Choice></mc:AlternateContent>'
        el = parse_xml(f'<w:r {NS}><w:rPr><w:noProof/></w:rPr>{dr}</w:r>'); s.p._p.append(el)
        if AR and s.ltr: s.bl.setdefault((s.np, s.ltr), []).append((x0, w, el.find('.//' + qn('wp:posOffset'))))
    def forme(s, g, x, y, w, h, fill=BL, trait=NOIR, texte=None, pt=11, gras=False, coul=NOIR, al='g', an='m', ep=1, tirets=False, adj=None, marge=(2.5, 1), nom='Forme', interl=1.0, retour=False):
        """g : roundRect, ellipse, rect, wedgeRoundRectCallout, line, smileyFace. texte : chaîne, ou liste de paragraphes ; un paragraphe = chaîne ou [(texte, {gras, ital, coul, pt})]."""
        if AR and not s.ltr and adj and 'adj1' in adj: adj = {**adj, 'adj1': -adj['adj1']}
        av = ''.join(f'<a:gd name="{k}" fmla="val {int(v)}"/>' for k, v in (adj or {}).items()); ln = f'<a:ln w="{int(ep * 12700)}"><a:solidFill><a:srgbClr val="{trait}"/></a:solidFill>{"<a:prstDash val=%sdash%s/>" % (chr(34), chr(34)) if tirets == True else "<a:prstDash val=%ssysDot%s/>" % (chr(34), chr(34)) if tirets else ""}</a:ln>' if trait else '<a:ln><a:noFill/></a:ln>'
        fi = f'<a:solidFill><a:srgbClr val="{fill}"/></a:solidFill>' if fill else '<a:noFill/>'; tb = ''
        if texte is not None and AR:
            P = [langue.runs([p] if isinstance(p, str) else p) for p in (texte if isinstance(texte, list) else [texte])]; e = 1; W = w - 2 * marge[0]; HH = h - 2 * marge[1]
            def mesure(e):
                haut = large = 0
                for rs in P:
                    lig, cur = 1, 0
                    for t, o in rs:
                        for m in re.findall(r'\S+\s*', typo(t)):
                            q, b = o.get('pt', pt) * e, o.get('gras', gras); lw, ln = larg(m, q, b), larg(m.rstrip(), q, b); large = max(large, ln)
                            if cur + ln > W and cur: lig += 1; cur = 0
                            cur += lw
                    haut += lig * max([o.get('pt', pt) * e for _, o in rs] or [pt]) * (1.32 if any(ARA.search(t) for t, _ in rs) else 1.17) * interl * .3528
                return haut, large
            while e > .55:
                a_, b_ = mesure(e)
                if a_ <= HH + .8 and b_ <= W + .5: break
                e -= .04
            if e < .7: s.alertes.append(f'{s.nom} : texte arabe réduit à {e:.2f} {str(texte)[:60]}')
            ps = []
            for rs in P:
                ar = any(ARA.search(t) for t, _ in rs); rr = ''
                for t, o in rs:
                    if not t: continue
                    q = round(o.get('pt', pt) * e * 2); b = o.get('gras', gras); rt = bool(ARA.search(t)); rr += f'<w:r><w:rPr><w:rFonts w:ascii="Arial" w:hAnsi="Arial" w:cs="Arial"/>{"<w:b/><w:bCs/>" if b else ""}<w:color w:val="{o.get("coul", coul)}"/><w:sz w:val="{q}"/><w:szCs w:val="{q}"/>{"<w:rtl/>" if rt else ""}<w:lang w:val="fr-FR" w:bidi="ar-MA"/></w:rPr><w:t xml:space="preserve">{escape(typo(t))}</w:t></w:r>'
                j = al if s.ltr else dict(g='d', d='g').get(al, al); j = dict(g='d', d='g').get(j, j) if ar else j      # dans un paragraphe de droite à gauche, Word inverse « left » et « right »
                ps.append(f'<w:p><w:pPr>{"<w:bidi/>" if ar else ""}<w:spacing w:before="0" w:after="0" w:line="{round(240 * interl)}" w:lineRule="auto"/><w:jc w:val="{dict(g="left", c="center", d="right")[j]}"/></w:pPr>{rr}</w:p>')
            tb = f'<wps:txbx><w:txbxContent>{"".join(ps)}</w:txbxContent></wps:txbx>'
        elif texte is not None:
            ps = []; haut = 0
            for para in (texte if isinstance(texte, list) else [texte]):
                runs = [(para, {})] if isinstance(para, str) else para; rr = ''; brut = 0
                for t, o in runs:
                    q = o.get('pt', pt); b = o.get('gras', gras); brut += larg(typo(t), q, b)
                    rr += f'<w:r><w:rPr><w:rFonts w:ascii="Arial" w:hAnsi="Arial" w:cs="Arial"/>{"<w:b/>" if b else ""}{"<w:i/>" if o.get("ital") else ""}<w:color w:val="{o.get("coul", coul)}"/><w:sz w:val="{round(q * 2)}"/><w:lang w:val="fr-FR"/></w:rPr><w:t xml:space="preserve">{escape(typo(t))}</w:t></w:r>'
                ps.append(f'<w:p><w:pPr><w:spacing w:before="0" w:after="0" w:line="{round(240 * interl)}" w:lineRule="auto"/><w:jc w:val="{dict(g="left", c="center", d="right")[al]}"/></w:pPr>{rr}</w:p>'); mots = brut / max(1, w - 2 * marge[0]); haut += max(1, math.ceil(mots * 1.03)) * pt * 1.17 * interl * .3528
            if haut > h - 2 * marge[1] + .6: s.alertes.append(f'{s.nom} : texte trop haut ({haut:.0f} > {h - 2 * marge[1]:.0f}) {str(texte)[:60]}')
            tb = f'<wps:txbx><w:txbxContent>{"".join(ps)}</w:txbxContent></wps:txbx>'
        if x < 5 or y < 5 or x + w > 205 or y + h > 292: s.alertes.append(f'{s.nom} : hors page {nom} {x, y, w, h}')
        c = f'<wps:wsp><wps:cNvSpPr/><wps:spPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="{E(w)}" cy="{E(h)}"/></a:xfrm><a:prstGeom prst="{g}"><a:avLst>{av}</a:avLst></a:prstGeom>{fi}{ln}</wps:spPr>{tb}<wps:bodyPr rot="0" vert="horz" wrap="square" lIns="{E(marge[0])}" tIns="{E(marge[1])}" rIns="{E(marge[0])}" bIns="{E(marge[1])}" anchor="{dict(h="t", m="ctr", b="b")[an]}" anchorCtr="0"><a:noAutofit/></wps:bodyPr></wps:wsp>'
        s._ancre(x, y, w, h, c, nom, 'http://schemas.microsoft.com/office/word/2010/wordprocessingShape')
    def image(s, f, x, y, w=None, h=None, alt=''):
        f = f if '/' in f else f'{IMG}/{f}-nb.png' if os.path.exists(f'{IMG}/{f}-nb.png') else f'{IMG}/{f}.png'; iw, ih = Image.open(f).size
        if w and h: k = min(w / iw, h / ih); x += (w - iw * k) / 2; y += (h - ih * k) / 2; w, h = iw * k, ih * k
        elif w: h = w * ih / iw
        else: w = h * iw / ih
        rid, _ = s.d.part.get_or_add_image(f); c = f'<pic:pic><pic:nvPicPr><pic:cNvPr id="{s.n + 1}" name="{os.path.basename(f)}"/><pic:cNvPicPr/></pic:nvPicPr><pic:blipFill><a:blip r:embed="{rid}"/><a:stretch><a:fillRect/></a:stretch></pic:blipFill><pic:spPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="{E(w)}" cy="{E(h)}"/></a:xfrm><a:prstGeom prst="rect"><a:avLst/></a:prstGeom></pic:spPr></pic:pic>'
        s._ancre(x, y, w, h, c, alt or 'Image', 'http://schemas.openxmlformats.org/drawingml/2006/picture', alt)
    def fleche(s, x1, y1, x2, y2, ep=1.75):
        c = f'<wps:wsp><wps:cNvCnPr/><wps:spPr><a:xfrm{" flipV=%s1%s" % (chr(34), chr(34)) if (y2 < y1) != bool(AR and not s.ltr) else ""}><a:off x="0" y="0"/><a:ext cx="{E(x2 - x1)}" cy="{E(abs(y2 - y1))}"/></a:xfrm><a:prstGeom prst="line"><a:avLst/></a:prstGeom><a:ln w="{int(ep * 12700)}"><a:solidFill><a:srgbClr val="{NOIR}"/></a:solidFill></a:ln></wps:spPr><wps:bodyPr/></wps:wsp>'
        s._ancre(x1, min(y1, y2), x2 - x1, abs(y2 - y1), c, 'Trait de liaison', 'http://schemas.microsoft.com/office/word/2010/wordprocessingShape')
    # ---- composants
    def boite(s, x, y, w, h, texte=None, r=3, **k): s.forme('roundRect', x, y, w, h, texte=texte, adj={'adj': min(50000, r / min(w, h) * 100000)}, nom=k.pop('nom', 'Cadre'), **k)
    def pastille(s, x, y, t, d=7, noir=True, pt=11): s.forme('ellipse', x, y, d, d, NOIR if noir else BL, NOIR, str(t), pt, True, BL if noir else NOIR, 'c', marge=(0, 0), nom=f'Pastille {t}')
    def bulle(s, x, y, w, h, texte, vers, **k):
        s.forme('wedgeRoundRectCallout', x, y, w, h, texte=texte, adj={'adj1': (vers[0] - x - w / 2) / w * 100000, 'adj2': (vers[1] - y - h / 2) / h * 100000, 'adj3': 16667}, nom=k.pop('nom', 'Bulle'), marge=k.pop('marge', (4, 1)), **k)
    def trait(s, x1, y1, x2, y2, ep=.75, tirets=False, coul=NOIR): s.forme('line', x1, y1, max(x2 - x1, .01), max(y2 - y1, .01), None, coul, ep=ep, tirets=tirets, nom='Ligne')
    def entete(s, code, n, titre, picto, duree, quand, eleve=True):
        s.nom = f'fiche {n}'; s.boite(12, 9, 186, 17, r=5, ep=1.5); s.forme('ellipse', 15, 11, 13, 13, NOIR, None, str(n), 17 if len(str(n)) == 1 else 13, True, BL, 'c', marge=(0, 0), nom='Numéro de la fiche'); s.forme('rect', 31, 10, 104, 15, None, None, [[(titre, {'gras': True, 'pt': 17})], [(quand, {'pt': 9.5, 'coul': G1})]], 13, marge=(0, 0), nom='Titre'); s.image(picto, 138, 11.5, 11, 11, titre)
        s.boite(153, 12, 42, 11, [[(code, {'gras': True}), (' · ' + duree, {})]], fill=G3, trait=None, pt=11, al='c', r=5, nom='Code et durée')
        if eleve: s.forme('rect', 12, 27.5, 186, 8, None, None, 'Prénom et nom : ………………………………………………………………      Date : …… / …… / …………', 11, marge=(1, 0), nom='Nom et date')
    def pied_(s, texte):
        s.trait(12, 278, 198, 278, .5, coul=G2); s.forme('rect', 12, 279.5, 62, 9, None, None, 'Je colorie le visage qui me ressemble :', 9.5, marge=(0, 0), nom='Autoévaluation')
        for i, (t, v) in enumerate([('réussi', 4653), ('presque', 0), ('à revoir', -4653)]): s.forme('smileyFace', 76 + i * 27, 280, 8, 8, BL, NOIR, adj={'adj': v}, nom=f'Visage {t}'); s.forme('rect', 85 + i * 27, 280, 18, 8, None, None, t, 9.5, marge=(0, 0), nom=t)
        s.forme('rect', 156, 280, 42, 8, None, None, texte, 9, coul=G1, al='d', marge=(0, 0), nom='Pied')
    def exo(s, y, n, consigne, picto=None, x=12, w=186, h=9):
        s.pastille(x, y + (h - 8) / 2, n, 8, pt=12); s.forme('rect', x + 10, y, w - 22, h, None, None, consigne, 12.5, True, marge=(0, 0), nom=f'Consigne {n}')
        if picto: s.image(picto, x + w - 10, y + (h - 8) / 2, 8, 8, 'Pictogramme')
    def ecrit(s, x, y, w, t, pt=12): s.forme('rect', x, y, w, 8, None, None, [[(t, {'ital': True, 'gras': True})]], pt, marge=(1, 0), nom='Réponse')

def bande(nom, w, lignes, contenu=(), marge=26, haut=6, bas=4, e=1):
    """Bande du cahier à l'échelle : 1 carreau = 8 mm, 1 interligne = 2 mm. contenu : (ligne, décalage mm, texte, 'plein'|'point'|'eleve')."""
    K = 12; u = 2 * K * e; pas = 8 * e; h = haut + (lignes - 1) * pas + bas; f = f'{TMP}/{nom}.png'; ecriture.cahier_png(f, int(w * K), int(h * K), u, int(haut * K), int(marge * K) if marge else None, nb=True, k=1); im = Image.open(f).convert('RGB'); d = ImageDraw.Draw(im)
    for li, dx, t, mode in contenu:
        for ch, x, l, tr in ecriture.composer(t, ((marge or 0) + dx) * K, (haut + li * pas) * K, u):
            deb = True
            for k, p in tr:
                r = (3.6 if mode != 'point' else 2.4) * (1 + .5 * (e - 1)); co = (20, 20, 20) if mode != 'point' else (110, 110, 110)
                if k == 'p': d.ellipse([p[0] - r * 1.5, p[1] - r * 1.5, p[0] + r * 1.5, p[1] + r * 1.5], fill=co)
                else:
                    q = ecriture.reechantillonner(p, 3 if mode != 'point' else 10 * e)
                    for a in q: d.ellipse([a[0] - r, a[1] - r, a[0] + r, a[1] + r], fill=co)
                if deb and mode == 'point': a = p if k == 'p' else p[0]; d.ellipse([a[0] - 6 * e, a[1] - 6 * e, a[0] + 6 * e, a[1] + 6 * e], fill=(255, 255, 255), outline=(0, 0, 0), width=2 * e); deb = False
    im.convert('L').save(f, dpi=(300, 300)); return f, w, h
