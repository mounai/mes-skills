"""Lit un cahier de bilan Word et rend son contenu, dans l'ordre : ('t', lignes), ('p', texte), ('i', image)."""
import docx
from docx.table import Table; from docx.text.paragraph import Paragraph
def lire(f):
    d = docx.Document(f); out = []
    def par(p):
        for b in p._p.iter('{http://schemas.openxmlformats.org/drawingml/2006/main}blip'): out.append(('i', d.part.related_parts[b.get('{http://schemas.openxmlformats.org/officeDocument/2006/relationships}embed')].blob))
        if p.text.strip(): out.append(('p', p.text.strip()))
    for e in d.element.body:
        if e.tag.endswith('}p'): par(Paragraph(e, d))
        elif e.tag.endswith('}tbl'):
            t = Table(e, d); out.append(('t', [[c.text.strip() for c in r.cells] for r in t.rows]))
            for c in t._cells:
                for p in c.paragraphs:
                    if 'blip' in p._p.xml: par(p)
    return out
