import sys,zipfile,re,collections,posixpath
from lxml import etree
P='{http://schemas.openxmlformats.org/presentationml/2006/main}'
def verif(path):
    z=zipfile.ZipFile(path); N=z.namelist(); err=[]
    if len(N)!=len(set(N)): err.append('noms en double')
    ct=etree.fromstring(z.read('[Content_Types].xml')); de={e.get('Extension').lower() for e in ct if e.tag.endswith('Default')}; ov=[e.get('PartName') for e in ct if e.tag.endswith('Override')]
    for o in ov:
        if o[1:] not in N: err.append('Override sans fichier '+o)
    if len(ov)!=len(set(ov)): err.append('Override double')
    for n in N:
        if n.endswith('/'): err.append('dossier '+n); continue
        if '/'+n not in ov and n.rsplit('.',1)[-1].lower() not in de and n!='[Content_Types].xml': err.append('sans type '+n)
        if n.endswith('.rels'):
            base=posixpath.dirname(posixpath.dirname(n)); ids=[]
            for r in etree.fromstring(z.read(n)):
                ids.append(r.get('Id'))
                if r.get('TargetMode')!='External':
                    t=r.get('Target'); t=t[1:] if t[0]=='/' else posixpath.normpath(posixpath.join(base,t))
                    if t not in N: err.append(f'{n}: cible absente {t}')
            if len(ids)!=len(set(ids)): err.append(n+' rId double')
    for n in N:
        if re.match(r'ppt/slides/slide\d+\.xml$',n):
            x=etree.fromstring(z.read(n)); ids=[e.get('id') for e in x.iter(P+'cNvPr')]
            d=[i for i,c in collections.Counter(ids).items() if c>1]
            if d: err.append(f'{n}: id de forme double {d[:4]}')
            for e in x.iter(P+'spTgt'):
                if e.get('spid') not in ids: err.append(f'{n}: animation sur forme absente {e.get("spid")}')
            c=[e.get('id') for e in x.iter(P+'cTn') if e.get('id')]
            if len(c)!=len(set(c)): err.append(n+': cTn double')
            gr=collections.Counter(); 
            effs={(e.get('spid')) for e in x.iter(P+'spTgt')}
            for b in x.iter(P+'bldP'):
                gr[(b.get('spid'),b.get('grpId'))]+=1
                if b.get('spid') not in effs: err.append(f'{n}: bldP sans effet {b.get("spid")}')
            if any(v>1 for v in gr.values()): err.append(n+': bldP double')
            sp={e.find('.//'+P+'cNvPr').get('id') for e in x.iter(P+'sp')}
            for t in x.iter(P+'cTn'):
                if t.get('presetClass') in('entr','exit','emph'):
                    s=t.find('.//'+P+'spTgt'); g=t.get('grpId'); s=s.get('spid') if s is not None else None
                    if g is not None and (s,g) not in gr: err.append(f'{n}: grpId {g} sans bldP forme {s}'); 
                    if g is None and s in sp: err.append(f'{n}: forme {s} animée sans grpId')
            rel=set(re.findall(r'Id="(rId\d+)"',z.read(n.replace('slides/','slides/_rels/')+'.rels').decode())); us=set(re.findall(r'r:(?:embed|id|link)="([^"]*)"',z.read(n).decode()))-{''}
            if us-rel: err.append(n+f': rId absent {us-rel}')
            A='{http://schemas.openxmlformats.org/drawingml/2006/main}'
            for p in x.iter(A+'p'):
                if len(p.findall(A+'pPr'))>1: err.append(n+': pPr double')
    # réglages de forme interdits : cause de « Réparer » confirmée le 29/12/2026
    from pptx.enum.shapes import MSO_SHAPE; from pptx.shapes.autoshape import AutoShapeType
    A='{http://schemas.openxmlformats.org/drawingml/2006/main}'; OK={'line':set(),'rect':set()}
    for m in MSO_SHAPE:
        try: OK[m.xml_value]={a for a,_ in AutoShapeType.default_adjustment_values(m)}
        except Exception: pass
    for n in N:
        if re.match(r'ppt/(slides|slideLayouts|slideMasters)/[^/]*\.xml$',n):
            for g in etree.fromstring(z.read(n)).iter(A+'prstGeom'):
                b={x.get('name') for x in g.iter(A+'gd')}-OK.get(g.get('prst'),set())
                if b: err.append(f'{n}: réglage interdit {g.get("prst")} {sorted(b)}')
    return err
if __name__=='__main__':
    for f in sys.argv[1:]:
        e=verif(f); print(f.split('/')[-1],len(e)); [print('  ',k,v) for k,v in collections.Counter(re.sub(r'\d+','#',i) for i in e).most_common(12)]
