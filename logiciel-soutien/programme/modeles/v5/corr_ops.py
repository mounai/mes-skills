"""Opérations à corriger avec le zoom, pour toutes les séances : écrit manim/corr.json = {nom: [opération, a, b, mode]}.
Nom = C + séance + place : g1 à g3 exercices guidés, b1 à b4 fiche 2B, p1… problème, v1… vie, s1… billet, e erreur."""
import json, os, re
ICI = os.path.dirname(os.path.abspath(__file__)); RE = re.compile(r'(?<![\d,/])(\d{1,3}(?: \d{3})+|\d+(?:,\d+)?) ([+−×÷]) (\d{1,3}(?: \d{3})+|\d+(?:,\d+)?)(?![\d,/])(?! [+−×÷]| ?(?:min|h|%))')
def ops(t): return [(o, a.replace(' ', ''), b.replace(' ', '')) for a, o, b in RE.findall(str(t or '').replace('\u00a0', ' '))]
def grande(o, a, b):
    """Un calcul qui mérite d'être posé (les calculs de tête restent des calculs de tête)."""
    if ',' in a + b: return True
    return len((a + b).replace(',', '')) >= 4 if o in '+−' else len(a + b) >= 3 and not (o == '×' and set((a + b)) <= set('10'))
FIXE = {(12, 'v'): '18,50 + 6,80 ; 25,30 + 14,20', (6, 'p'): '50 ÷ 6', (6, 'v'): ''}          # calculs choisis à la main
def liste(n, z, ex):
    L = {}
    if n in (3, 15) or n > 20: return L             # calculs de tête, et modules (corrections écrites dans corr_mods.py)
    def met(place, t, mode): [L.setdefault(f'C{n:02d}{place}{i + 1 if place in "pvs" else ""}' if len(place) == 1 else f'C{n:02d}{place}', [*o, mode]) for i, o in enumerate([o for o in ops(t) if grande(*o)][:2 if place in 'pv' else 1])]
    for i, (q, r) in enumerate(z['guide']): met(f'g{i + 1}', q, 'rangs')
    for i, (q, r) in enumerate(z['B']): met(f'b{i + 1}', q, 'vite')
    met('p', FIXE.get((n, 'p'), z['pb']['B'][1]), 'vite'); met('v', FIXE.get((n, 'v'), z['reinv'][1]), 'vite')
    for i, (q, r) in enumerate(z['billet'] if n not in (13, 17, 18) else []): met(f's{i + 1}', q if ops(q) else ex('billet', i), 'seul')
    met('e', z['err']['q'], 'seul'); return L
