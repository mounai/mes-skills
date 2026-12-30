"""Corrige les défauts qui déclenchent « Réparer » dans les présentations d'arabe déjà produites. python3 reparer-pptx.py <dossier source> <dossier sortie>"""
import glob, os, re, sys, zipfile
from lxml import etree
from pptx.enum.shapes import MSO_SHAPE
from pptx.shapes.autoshape import AutoShapeType
A = '{http://schemas.openxmlformats.org/drawingml/2006/main}'; P = '{http://schemas.openxmlformats.org/presentationml/2006/main}'; OK = {'line': [], 'rect': []}
for m in MSO_SHAPE:
    try: OK[m.xml_value] = list(AutoShapeType.default_adjustment_values(m))
    except Exception: pass
def xml(n, b, noms):
    x = etree.fromstring(b)
    if n == '[Content_Types].xml': [x.remove(e) for e in list(x) if e.get('PartName') and e.get('PartName')[1:] not in noms]
    for p in x.iter(A + 'p'): [p.remove(q) for q in p.findall(A + 'pPr')[1:]]
    for g in x.iter(A + 'prstGeom'):
        ok = OK.get(g.get('prst'), []); l = g.find(A + 'avLst')
        if l is None: continue
        for d in list(l):
            if d.get('name') not in [a for a, _ in ok]: l.remove(d)
        if len(l) and len(l) < len(ok): [l.append(etree.Element(A + 'gd', name=a, fmla=f'val {int(v * 100000) if isinstance(v, float) else v}')) for a, v in ok if a not in [d.get('name') for d in l]]
    if re.match(r'ppt/slides/slide\d+\.xml', n):
        vus = set(); mx = max([int(e.get('id')) for e in x.iter(P + 'cNvPr')] + [1])
        for e in x.iter(P + 'cNvPr'):
            if e.get('id') in vus: mx += 1; e.set('id', str(mx))
            vus.add(e.get('id'))
    return etree.tostring(x, xml_declaration=True, encoding='UTF-8', standalone=True)
S, D = sys.argv[1:]; os.makedirs(D, exist_ok=True)
for f in sorted(glob.glob(S + '/*.pptx')):
    z = zipfile.ZipFile(f); noms = [n for n in z.namelist() if not n.endswith('/')]
    with zipfile.ZipFile(os.path.join(D, os.path.basename(f)), 'w', zipfile.ZIP_DEFLATED) as o:
        for n in dict.fromkeys(noms): o.writestr(n, xml(n, z.read(n), set(noms)) if n.endswith('.xml') else z.read(n))
