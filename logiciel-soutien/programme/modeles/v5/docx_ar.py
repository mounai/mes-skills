"""Traduit un document Word ou une grille Excel déjà fabriqués, sans toucher à la mise en page.
Usage : SOUTIEN_LANGUE=ar python3 docx_ar.py entree.docx|xlsx sortie"""
import sys, re, copy, langue as L
W = '{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
def word(e, s):
    from docx import Document
    from docx.oxml import OxmlElement as N
    d = Document(e); parts = [d.element.body]
    for x in d.sections:
        for h in (x.header, x.footer, x.first_page_header, x.first_page_footer): parts += [h._element]
    AV = ('pStyle', 'keepNext', 'keepLines', 'pageBreakBefore', 'framePr', 'widowControl', 'numPr', 'suppressLineNumbers', 'pBdr', 'shd', 'tabs', 'suppressAutoHyphens', 'kinsoku', 'wordWrap', 'overflowPunct', 'topLinePunct', 'autoSpaceDE', 'autoSpaceDN')
    vus = set()
    for b in parts:
        if id(b) in vus: continue
        vus.add(id(b))
        for p in b.iter(W + 'p'):
            R = [t for t in p.iter(W + 't') if (t.text or '').strip()]
            if not R: continue
            v = L.runs([(t.text, {}) for t in R])
            for t, (x, _) in zip(R, v): t.text = L.bidi(x) if L.ARA.search(x) or len(R) > 1 else L.LRM + x.strip().replace(' ', L.LRM + ' ' + L.LRM) + L.LRM; t.set('{http://www.w3.org/XML/1998/namespace}space', 'preserve')
            pp = p.get_or_add_pPr()
            if pp.find(W + 'bidi') is None:
                k = N('w:bidi'); i = 0
                for j, c in enumerate(pp):
                    if c.tag.removeprefix(W) in AV: i = j + 1
                pp.insert(i, k)
            for t in R:
                if L.ARA.search(t.text):
                    r = t.getparent(); rp = r.get_or_add_rPr()
                    if rp.find(W + 'rtl') is None:
                        k = N('w:rtl'); i = len(rp)
                        for j, c in enumerate(rp):
                            if c.tag.removeprefix(W) in ('cs', 'em', 'lang', 'eastAsianLayout', 'specVanish', 'oMath'): i = min(i, j)
                        rp.insert(i, k)
        for t in b.iter(W + 'tblPr'):
            if t.find(W + 'bidiVisual') is None:
                k = N('w:bidiVisual'); i = 0
                for j, c in enumerate(t):
                    if c.tag.removeprefix(W) in ('tblStyle', 'tblpPr', 'tblOverlap'): i = j + 1
                t.insert(i, k)
    d.core_properties.title = L.tr(d.core_properties.title or '', False); d.save(s)
def excel(e, s):
    import openpyxl
    w = openpyxl.load_workbook(e); niv = lambda t: re.sub('"(Acquis|En cours|Non acquis)"', lambda m: '"' + L.tr(m[1]) + '"', t)
    for f in w.worksheets:
        f.sheet_view.rightToLeft = True
        for l in f.iter_rows():
            for c in l:
                if not isinstance(c.value, str) or f is not w.worksheets[0] and c.column == 2 and c.row > 5: continue          # noms des élèves : inchangés
                c.value = niv(c.value) if c.value.startswith('=') else L.tr(c.value) if re.search('[A-Za-zÀ-ÿ]', c.value) else c.value
        for z in f.conditional_formatting:
            for r in z.rules: r.formula = [niv(x) for x in r.formula]
        for v in f.data_validations.dataValidation:
            for a in ('error', 'errorTitle', 'prompt', 'promptTitle'):
                if getattr(v, a): setattr(v, a, L.tr(getattr(v, a)))
    w.save(s)
if __name__ == '__main__': (word if sys.argv[1].endswith('.docx') else excel)(*sys.argv[1:3])
