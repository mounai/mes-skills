"""Fiche de l'enseignant : tableau Word sobre, noir et blanc, une carte par activité avec ses quatorze éléments."""
from docx import Document
from docx.shared import Mm, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH as AL
from docx.enum.table import WD_CELL_VERTICAL_ALIGNMENT as VA
from docx.oxml import parse_xml, OxmlElement
from docx.oxml.ns import qn, nsdecls
from feuille import typo, IMG
import os, re, langue; from langue import AR, ARA, tr
RUB = [('obj', 'Objectif'), ('comp', 'Compétence'), ('mat', 'Matériel'), ('mod', 'Modalités'), ('cons', 'Consigne'), ('ex', 'Exemple'), ('etapes', 'Étapes'), ('ens', 'L\'enseignant'), ('prod', 'Production attendue'), ('corr', 'Corrigé'), ('err', 'Erreurs et remédiation'), ('crit', 'Critère de réussite'), ('diff', 'Différenciation')]
def fond(c, h):
    p = c._tc.get_or_add_tcPr(); e = parse_xml(f'<w:shd {nsdecls("w")} w:val="clear" w:color="auto" w:fill="{h}"/>'); v = p.find(qn('w:vAlign'))
    p.append(e) if v is None else v.addprevious(e)
def rtl(p):
    q = p._p.get_or_add_pPr(); b = OxmlElement('w:bidi'); av = [e for e in q if e.tag in (qn('w:spacing'), qn('w:ind'), qn('w:jc'), qn('w:outlineLvl'))]; (av[0].addprevious(b) if av else q.append(b)) if q.find(qn('w:bidi')) is None else None
def ecrire_run(p, t, pt, gras, coul):
    from moteur import typo as ty
    r = p.add_run(ty(t)); r.font.size = Pt(pt); r.bold = gras; r.font.color.rgb = RGBColor.from_string(coul); e = r._r.get_or_add_rPr(); r.font.name = 'Arial'; e.rFonts.set(qn('w:cs'), 'Arial')
    if gras: b = OxmlElement('w:bCs'); e.find(qn('w:b')).addnext(b)
    z = OxmlElement('w:szCs'); z.set(qn('w:val'), str(round(pt * 2))); e.find(qn('w:sz')).addnext(z)
    if ARA.search(t): z.addnext(OxmlElement('w:rtl'))
def ecrire(c, t, pt=9.5, gras=False, coul='1A1A1A', al=None, debut=True):
    for i, x in enumerate(t if isinstance(t, list) else [t]):
        p = c.paragraphs[0] if i == 0 and debut else c.add_paragraph(); p.paragraph_format.space_after = Pt(1.5); p.paragraph_format.space_before = Pt(0); p.paragraph_format.line_spacing = 1.05
        if al: p.alignment = al
        if AR:
            v = x.split('**'); y = langue.runs([(z, {'k': k}) for k, z in enumerate(v) if z]); rtl(p) if any(ARA.search(a) for a, _ in y) else None
            if any(ARA.search(a) for a, _ in y) and al == AL.RIGHT: p.alignment = AL.LEFT
            if not any(ARA.search(a) for a, _ in y) and not al: p.alignment = AL.RIGHT
            for a, o in y: ecrire_run(p, a, pt, gras or o['k'] % 2 == 1, coul)
            continue
        for k, seg in enumerate(typo(x).split('**')):
            if seg: r = p.add_run(seg); r.font.size = Pt(pt); r.bold = gras or k % 2 == 1; r.font.color.rgb = RGBColor.from_string(coul)
def tableau(d, ws, coul='8C8C8C', n=0):
    t = d.add_table(rows=n, cols=len(ws)); t.autofit = False; pr = t._tbl.tblPr
    if AR: pr.append(OxmlElement('w:bidiVisual'))
    pr.append(parse_xml(f'<w:tblBorders {nsdecls("w")}>' + ''.join(f'<w:{k} w:val="single" w:sz="4" w:space="0" w:color="{coul}"/>' for k in ('top', 'left', 'bottom', 'right', 'insideH', 'insideV')) + '</w:tblBorders>')); pr.append(parse_xml(f'<w:tblCellMar {nsdecls("w")}><w:top w:w="40" w:type="dxa"/><w:left w:w="90" w:type="dxa"/><w:bottom w:w="40" w:type="dxa"/><w:right w:w="90" w:type="dxa"/></w:tblCellMar>'))
    o = ['tblStyle', 'bidiVisual', 'tblW', 'jc', 'tblBorders', 'shd', 'tblLayout', 'tblCellMar', 'tblLook']; k = sorted(pr, key=lambda e: o.index(e.tag.split('}')[1]) if e.tag.split('}')[1] in o else 1); [pr.remove(e) for e in list(pr)]; [pr.append(e) for e in k]
    for g, w in zip(t._tbl.tblGrid.findall(qn('w:gridCol')), ws): g.set(qn('w:w'), str(round(w * 56.7)))
    return t
def ligne(t, ws, insec=True):
    r = t.add_row(); [setattr(c, 'width', Mm(w)) for c, w in zip(r.cells, ws)]
    if insec: r._tr.get_or_add_trPr().append(OxmlElement('w:cantSplit'))
    return r.cells
def bande(d, t, droite='', pt=12, avant=6):
    p = d.add_paragraph(); p.paragraph_format.space_before = Pt(avant); p.paragraph_format.space_after = Pt(3); p.paragraph_format.keep_with_next = True; r = p.add_run(typo(t)) if not AR else None
    if AR: ecrire_run(p, tr(t), pt, True, '1A1A1A'); rtl(p)
    else: r.bold = True; r.font.size = Pt(pt)
    p._p.get_or_add_pPr().append(parse_xml(f'<w:outlineLvl {nsdecls("w")} w:val="0"/>')) ; return p
def guide(sortie, S):
    d = Document(); s = d.sections[0]; s.page_width, s.page_height = Mm(210), Mm(297); s.left_margin = s.right_margin = Mm(13); s.top_margin = Mm(12); s.bottom_margin = Mm(13); s.footer_distance = Mm(6)
    st = d.styles['Normal']; st.font.name = 'Arial'; st.font.size = Pt(9.5); st.element.rPr.rFonts.set(qn('w:eastAsia'), 'Arial'); d.core_properties.title = S['fichier']; d.core_properties.author = 'École ELHOUAOUES, soutien scolaire'
    f = s.footer.paragraphs[0]; f.alignment = AL.CENTER; AR and rtl(f); r = f.add_run(S['code'] + (' · بطاقة الأستاذ · الصفحة ' if AR else ' · Fiche de l\'enseignant · page ')); r.font.size = Pt(8)
    for k, tx in (('begin', None), (None, 'PAGE'), ('end', None)):
        r = f.add_run(); r.font.size = Pt(8); e = OxmlElement('w:fldChar' if k else 'w:instrText'); e.set(qn('w:fldCharType'), k) if k else setattr(e, 'text', tx); r._r.append(e)
    ws = [24, 112, 48]; t = tableau(d, ws, '1A1A1A'); c = ligne(t, ws); [setattr(x, 'vertical_alignment', VA.CENTER) for x in c]; fond(c[0], '1A1A1A'); ecrire(c[0], S['code'], 18, True, 'FFFFFF', AL.CENTER); ecrire(c[1], ['**' + S['titre'] + '**'], 16); ecrire(c[1], [S['sous']], 9.5, debut=False); ecrire(c[2], ['90 minutes', S['niveau']], 10, True, al=AL.CENTER)
    bande(d, 'La séance en un coup d\'œil'); ws = [30, 24, 14, 116]; t = tableau(d, ws); c = ligne(t, ws); [(fond(x, 'E6E6E6'), ecrire(x, h, 9.5, True)) for x, h in zip(c, ['Étape', 'Horaire', 'Durée', 'Activités'])]; h0 = 0
    for e, m, a in S['plan']: c = ligne(t, ws); ecrire(c[0], '**' + e + '**'); ecrire(c[1], f'{h0} à {h0 + m} min'); ecrire(c[2], f'{m} min'); ecrire(c[3], a); h0 += m
    assert h0 == 90
    ws = [92, 92]; d.add_paragraph().paragraph_format.space_after = Pt(0); t = tableau(d, ws)
    for a, b in S['avant']:
        c = ligne(t, ws)
        for x, (h, l) in zip(c, (a, b)): ecrire(x, '**' + h + '**', 10.5); ecrire(x, l, 9.5, debut=False)
    n = 0
    for e, acts in S['activites']:
        bande(d, e, avant=10, pt=13)
        for a in acts:
            n += 1; ws = [40, 144]; t = tableau(d, ws); c = ligne(t, ws); m = c[0].merge(c[1]); fond(m, '1A1A1A'); ecrire(m, f'{n}. {a["titre"]}   ·   {a["min"]} min   ·   {a["dia"]}', 10.5, True, 'FFFFFF'); 
            for k, lab in RUB:
                v = a[k]; c = ligne(t, ws); fond(c[0], 'F0F0F0'); ecrire(c[0], lab, 9, True); ecrire(c[1], [f'{i + 1}. {x}' for i, x in enumerate(v)] if k == 'etapes' else v, 9.5)
                if k in ('obj', 'comp'): [setattr(p.paragraph_format, 'keep_with_next', True) for x in c for p in x.paragraphs]
            for p in m.paragraphs: p.paragraph_format.keep_with_next = True
            d.add_paragraph().paragraph_format.space_after = Pt(0)
    d.save(sortie); return n
