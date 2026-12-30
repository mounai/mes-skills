"""Corrections animées des séances sans opération posée : nombres, fractions, décimaux, mesures, durées, périmètre et aire, figures, proportionnalité, problèmes.
Données dans corr_autres.py : {nom: (scène, paramètres, textes)}. Trois ou quatre clips : je nomme, j'agrandis et j'effectue, je lis la réponse."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from base_ma import *
from corr_autres import toutes
NB, DB = UN, FAUX                                        # fractions : numérateur bleu, dénominateur rouge
def lab(t, c, w=None, h=.8, s=30, plein=False):
    x = T(t, s, WHITE if plein else c); w = w or x.width + .6; x.scale(min(1, (w - .3) / x.width)); return VGroup(RoundedRectangle(width=w, height=h, corner_radius=min(.22, h / 3), color=c, stroke_width=0 if plein else 3, fill_color=c if plein else WHITE, fill_opacity=1), x)
def borne(m, w): m.scale(min(1, w / m.width)); return m
class Corr(Base):
    V = 1; SEUL = False; P = {}
    def play(self, *a, **k): k['run_time'] = k.get('run_time', 1) * self.V; super().play(*a, **k)
    def etape(self):
        if not self.SEUL or self.n == 0: self.clic()
    def loupe(self, m, c=ORF, f=1.35): r = SurroundingRectangle(m, color=c, buff=.12, corner_radius=.15, stroke_width=6); self.play(Create(r), run_time=.5); self.play(Indicate(m, color=c, scale_factor=f), run_time=.8); return r
    def conclut(self, *mor, y=-3.3, s=48): t = borne(Tx(*mor, s=s, buff=.24), 12.6).move_to([0, y, 0]); f = SurroundingRectangle(t, color=JUSTE, buff=.2, corner_radius=.2, stroke_width=5, fill_color='#E3F3E6', fill_opacity=1); self.play(FadeIn(f), FadeIn(t, scale=1.2), run_time=.8); self.wait(.6); self.fin()
# ---------- nombres : tableau de numération
RANGS = {5: ('c', CE), 4: ('d', DI), 3: ('u', UN), 2: ('centaines', CE), 1: ('dizaines', DI), 0: ('unités', UN), -1: ('dixièmes', DX), -2: ('centièmes', CX)}
class Nombre(Corr):
    """vals : nombres (texte) ; mode : ecrit, compare, decompose, range ; mots : [(morceau dit, rangs)] ; fin : morceaux de la conclusion."""
    def tableau(self, hauts, y0=2.0, h=1.05):
        rg = self.rg = list(range(max(hauts), min(hauts) - 1, -1)); w = min(1.95, 12.4 / len(rg)); x0 = -w * (len(rg) - 1) / 2; self.X = {r: x0 + i * w for i, r in enumerate(rg)}; g = VGroup(); self.w = w; self.y0, self.h = y0, h; lin = self.lin
        for r in rg: n, c = RANGS[r]; g.add(lab(n if max(rg) < 3 else {'centaines': 'c', 'dizaines': 'd', 'unités': 'u'}.get(n, n), c, w - .08, .56, 26, True).move_to([self.X[r], y0 + .95, 0]), Rectangle(width=w - .04, height=h * lin + .1, color='#D8C7B8', stroke_width=2, fill_color=WHITE, fill_opacity=1).move_to([self.X[r], y0 + .55 - h * lin / 2, 0]))
        if max(rg) > 2: cl = lambda a, b, t, c: lab(t, c, self.X[b] - self.X[a] + w - .08, .56, 28, True).move_to([(self.X[a] + self.X[b]) / 2, y0 + 1.6, 0]); g.add(cl(max(rg), 3, 'classe des mille' if max(rg) > 3 else 'mille', MI), cl(2, 0, 'classe des unités', BRUN))
        if min(rg) < 0: v = (self.X[0] + self.X[-1]) / 2; self.vx = v
        return g
    def chiffres(self, t, i):
        e, _, f = t.replace(' ', '').partition(','); y = self.y0 - i * self.h; g = {}
        for k, c in enumerate(reversed(e)): g[k] = T(c, 60, RANGS[k][1]).move_to([self.X[k], y, 0])
        for k, c in enumerate(f): g[-1 - k] = T(c, 60, RANGS[-1 - k][1]).move_to([self.X[-1 - k], y, 0])
        if f: g['v'] = T(',', 60, ENCRE).move_to([self.vx, y - .28, 0])
        return g
    def construct(self):
        p = self.P; V = p['vals']; m = p['mode']; self.lin = len(V); ints = [len(v.replace(' ', '').partition(',')[0]) for v in V]; decs = [len(v.partition(',')[2]) for v in V]; tab = self.tableau([max(ints) - 1, -max(decs)], 1.6 if self.lin < 3 else 1.9); L = [self.chiffres(v, i) for i, v in enumerate(V)]
        self.etape()
        if m == 'ecrit':
            M = VGroup(*[lab(t, RANGS[max(r)][1] if len(r) < 3 else MI if min(r) > 2 else BRUN, None, .85, 34) for t, r in p['mots']]).arrange(RIGHT, buff=.3); borne(M, 12.6).move_to([0, -.6, 0]); self.play(FadeIn(tab), run_time=.8); self.play(LaggedStart(*[FadeIn(x, shift=UP * .3) for x in M], lag_ratio=.4), run_time=1.2); self.fin(); self.etape(); g = L[0]
            for x, (t, rs) in zip(M, p['mots']):
                f = self.loupe(x)
                for r in sorted(rs, reverse=True):
                    if r not in g: continue
                    z = g[r].text == '0'
                    if z: q = SurroundingRectangle(g[r], color=ORF, buff=.14, corner_radius=.12, stroke_width=5); self.play(FadeIn(g[r], scale=2.4), Create(q), run_time=.8); self.play(FadeOut(q), run_time=.3)
                    else: c = g[r].copy().move_to(x); self.play(c.animate.move_to(g[r]), run_time=.8); self.remove(c); self.add(g[r])
                if min(rs) == 0 and 'v' in g: self.play(FadeIn(g['v'], scale=2), run_time=.4)
                self.play(FadeOut(f), run_time=.2)
            self.fin(); self.etape(); self.play(*[Indicate(c, color=JUSTE, scale_factor=1.25) for c in g.values()], run_time=.8); self.conclut(*p['fin'], y=-2.3, s=60); return
        if m == 'decompose':
            g = L[0]; self.play(FadeIn(tab), run_time=.8); self.play(LaggedStart(*[FadeIn(g[k], shift=DOWN) for k in sorted(g, reverse=True)], lag_ratio=.3), run_time=1.6); self.fin(); self.etape(); D_ = []; ks = [k for k in sorted(g, reverse=True) if g[k].text != '0']; W = 12.6 / len(ks)
            for i, k in enumerate(ks):
                f = self.loupe(g[k], RANGS[k][1]); v = lab(f'{int(g[k].text) * 10 ** k:,}'.replace(',', ' '), RANGS[k][1], min(W - .5, 2.8), .95, 40).move_to([-6.3 + W * (i + .5), -.9, 0]); self.play(TransformFromCopy(g[k], v), run_time=.9); self.play(FadeOut(f), run_time=.2); D_.append(v)
                if i: self.play(FadeIn(T('+', 46).move_to([-6.3 + W * i, -.9, 0])), run_time=.2)
            z = [g[k] for k in g if g[k].text == '0']; z and self.play(*[Indicate(o, color=ORF) for o in z], run_time=.7); self.fin(); self.etape(); self.conclut(*p['fin'], y=-2.5, s=50); return
        self.play(FadeIn(tab), run_time=.7)
        for g in L: self.play(LaggedStart(*[FadeIn(g[k], shift=DOWN * .6) for k in sorted([q for q in g if q != 'v'], reverse=True)], *([FadeIn(g['v'])] if 'v' in g else []), lag_ratio=.2), run_time=1.1)
        for i, v in enumerate(V):                      # zéros ajoutés après la virgule
            if decs[i] < max(decs) and max(decs):
                z = [T('0', 60, '#B5ABA1').move_to([self.X[-1 - k], self.y0 - i * self.h, 0]) for k in range(decs[i], max(decs))]; self.play(*[FadeIn(o, scale=2) for o in z], *([FadeIn(T(',', 60, ENCRE).move_to([self.vx, self.y0 - i * self.h - .28, 0]))] if not decs[i] else []), run_time=.6)
                for k, o in enumerate(z): L[i][-1 - decs[i] - k] = o
        self.fin(); self.etape(); yb = self.y0 - self.h * (self.lin - 1) - 1.35; der = None
        for r in self.rg:
            ch = [g[r] for g in L if r in g]; f = RoundedRectangle(width=self.w + .06, height=self.h * self.lin + .3, corner_radius=.2, color=RANGS[r][1], stroke_width=7).move_to([self.X[r], self.y0 + .5 - self.h * self.lin / 2, 0]); self.play(Create(f) if der is None else ReplacementTransform(der, f), run_time=.6); der = f; vs = [g[r].text if r in g else '' for g in L]
            eg = len(set(vs)) == 1; tx = p.get('txt', {}).get(r); eg = eg and not tx; t = lab(tx or ('égaux : je continue' if eg else 'différents : je compare ici'), GRIS if eg else JUSTE, None, .75, 30).move_to([0, yb, 0]); self.play(*[Indicate(c, color=RANGS[r][1], scale_factor=1.4) for c in ch], FadeIn(t), run_time=.9); self.wait(.2)
            if not eg and (m == 'compare' or r == p.get('arret', r)): break
            self.play(FadeOut(t), run_time=.2)
        self.fin(); self.etape(); self.conclut(*p['fin'], y=yb - 1.3 if yb - 1.3 > -3.2 else -3.2, s=54)
# ---------- fractions
def fracm(n, d, s=72, cn=NB, cd=DB): a, b = T(n, s, cn), T(d, s, cd); l = Line(LEFT * .5, RIGHT * .5, color=ENCRE, stroke_width=6).scale(s / 72); return VGroup(a, l, b).arrange(DOWN, buff=.14)
class Fraction(Corr):
    """mode lire : n sur d ; somme : a ± b sur d ; compare : (a, b) sur d ; egale : n/d = N/D."""
    def bande(self, d, y, x=-6.2, W=8.6, h=1.0): u = W / d; return VGroup(*[Rectangle(width=u, height=h, color=BRUN, stroke_width=3, fill_color=WHITE, fill_opacity=1).move_to([x + (i + .5) * u, y, 0]) for i in range(d)])
    def construct(self): getattr(self, self.P['mode'])(self.P)
    def lire(self, p):
        n, d = p['n'], p['d']; self.etape(); y = 1.9; tout = Rectangle(width=8.6, height=1.3, color=BRUN, stroke_width=4, fill_color=WHITE, fill_opacity=1).move_to([-1.9, y, 0]); b = self.bande(d, y, h=1.3); self.play(FadeIn(tout), run_time=.5); self.play(FadeIn(b), run_time=.8); no = VGroup(*[T(i + 1, 30, DB).move_to(c) for i, c in enumerate(b)]); self.play(LaggedStart(*[FadeIn(k, scale=1.6) for k in no], lag_ratio=.35), run_time=min(2.4, .4 * d)); F = fracm(n, d, 96).move_to([5, 1.4, 0]); t1 = lab(f'{d} parts égales en tout', DB, 5.4).move_to([-3.4, -.1, 0]); self.play(FadeIn(t1), Create(F[1]), TransformFromCopy(no, F[2]), run_time=1); self.fin()
        self.etape(); self.play(FadeOut(no), run_time=.3); q = p.get('prises', range(n)); self.play(LaggedStart(*[b[i].animate.set_fill(PALE[UN]) for i in q], lag_ratio=.4), run_time=.5 + .3 * n); t2 = lab(p.get('mot', f'{n} part' + ('s prises' if n > 1 else ' prise')), NB, 5.4).move_to([-3.4, -1.1, 0]); self.play(FadeIn(t2), TransformFromCopy(VGroup(*[b[i] for i in q]), F[0]), run_time=1); self.fin(); self.etape(); self.conclut(*p['fin'], y=-2.7, s=56)
    def somme(self, p):
        a, b, d, op = p['a'], p['b'], p['d'], p.get('op', '+'); r = a + b if op == '+' else a - b; self.etape(); B = self.bande(d, 1.9, -6.2, 12.4, 1.3); E = VGroup(fracm(a, d), T(op, 64), fracm(b, d), T('=', 64), fracm('?', d, 72, JUSTE)).arrange(RIGHT, buff=.45).move_to([0, -.5, 0]); self.play(FadeIn(B), run_time=.7); self.play(LaggedStart(*[B[i].animate.set_fill(PALE[UN]) for i in range(a)], lag_ratio=.3), FadeIn(E[0]), run_time=1.2)
        if op == '+': self.play(LaggedStart(*[B[a + i].animate.set_fill(PALE[DI]) for i in range(b)], lag_ratio=.3), FadeIn(E[1:3]), run_time=1.2)
        else: X = VGroup(*[Cross(B[a - 1 - i], stroke_color=FAUX, stroke_width=5).scale(.7) for i in range(b)]); self.play(LaggedStart(*[Create(x) for x in X], lag_ratio=.3), FadeIn(E[1:3]), run_time=1.3)
        self.fin(); self.etape(); f = [SurroundingRectangle(E[k][2], color=DB, buff=.1, corner_radius=.1, stroke_width=5) for k in (0, 2)]; t = lab(f'même partage : le {d} ne change pas', DB, None, .75, 30).move_to([0, -2.3, 0]); self.play(*[Create(x) for x in f], FadeIn(t), run_time=.8); self.play(FadeIn(E[3]), Create(E[4][1]), TransformFromCopy(E[2][2], E[4][2]), run_time=.8); self.wait(.3); self.play(*[FadeOut(x) for x in f], FadeOut(t), run_time=.3); c = [self.loupe(E[k][0], NB) for k in (0, 2)]; t = Tx((str(a), NB), (op, ENCRE), (str(b), NB), ('=', ENCRE), (str(r), JUSTE), s=56).move_to([0, -2.4, 0]); self.play(FadeIn(t), run_time=.6); R = T(r, 72, JUSTE).move_to(E[4][0]); self.play(TransformFromCopy(t[4], R), *[FadeOut(x) for x in c], run_time=.9)
        if op == '-' or op == '−': self.play(*[B[a - 1 - i].animate.set_fill(WHITE) for i in range(b)], run_time=.4)
        self.fin(); self.etape(); self.play(FadeOut(t), run_time=.2); self.conclut(*p['fin'], y=-2.8, s=56)
    def compare(self, p):
        (a, d), (b, d2) = p['f']; self.etape(); B1, B2 = self.bande(d, 2.4, -4.6, 11.2, 1.1), self.bande(d2, .8, -4.6, 11.2, 1.1); F1, F2 = fracm(a, d, 50).move_to([-5.8, 2.4, 0]), fracm(b, d2, 50).move_to([-5.8, .8, 0])
        if p.get('un'): F1 = T('1', 64, NB).move_to([-5.8, 2.4, 0])
        self.play(FadeIn(F1), FadeIn(B1), run_time=.7); self.play(FadeIn(F2), FadeIn(B2), run_time=.7); self.fin(); self.etape()
        for B, n, c in ((B1, a, UN), (B2, b, DI)): self.play(LaggedStart(*[B[i].animate.set_fill(PALE[c]) for i in range(n)], lag_ratio=.25), run_time=.9)
        m = min(a / d, b / d2) * 11.2 - 4.6; M = max(a / d, b / d2) * 11.2 - 4.6; g = DashedLine([m, 3.1, 0], [m, .1, 0], color=ORF, stroke_width=6); self.play(Create(g), run_time=.5); br = BraceBetweenPoints([m, .15, 0], [M, .15, 0], color=JUSTE); self.play(GrowFromCenter(br), FadeIn(T('de plus', 28, JUSTE).move_to([(m + M) / 2, -.75, 0])), run_time=.7); self.fin(); self.etape(); self.conclut(*p['fin'], y=-2.4, s=60)
    def egale(self, p):
        n, d, N, D = p['n'], p['d'], p['N'], p['D']; k = D // d; self.etape(); B = self.bande(d, 2.0, -6.2, 8.6, 1.4); F1 = fracm(n, d, 84).move_to([3.7, 1.6, 0]); self.play(FadeIn(B), FadeIn(F1), run_time=.8); self.play(*[B[i].animate.set_fill(PALE[UN]) for i in range(n)], run_time=.7); self.fin(); self.etape(); u = 8.6 / D
        C = VGroup(*[DashedLine([-6.2 + i * u, 2.75, 0], [-6.2 + i * u, 1.25, 0], color=FAUX, stroke_width=5) for i in range(D) if i % k]); self.play(LaggedStart(*[Create(c) for c in C], lag_ratio=.3), run_time=1.2); t = lab(f'chaque part est coupée en {k}', DB, 6, .8).move_to([-3, .4, 0]); self.play(FadeIn(t), run_time=.4); no = VGroup(*[T(i + 1, 32, NB).move_to([-6.2 + (i + .5) * u, 2.0, 0]) for i in range(N)]); self.play(LaggedStart(*[FadeIn(x, scale=1.5) for x in no], lag_ratio=.4), run_time=1); F2 = fracm(N, D, 84, JUSTE).move_to([6, 1.6, 0]); self.play(FadeIn(T('=', 70).move_to([4.85, 1.6, 0])), TransformFromCopy(F1, F2), run_time=1)
        ar = Tx((f'{n} × {k} = {N}', NB), ('et', ENCRE), (f'{d} × {k} = {D}', DB), s=42, buff=.4).move_to([0, -1.1, 0]); self.play(FadeIn(ar), run_time=.6); self.fin(); self.etape(); self.conclut(*p['fin'], y=-2.7, s=56)
# ---------- conversions
class Conversion(Corr):
    """u : unités du tableau ; v : nombre de départ ; de, a : unités ; sens × ou ÷."""
    def construct(self):
        p = self.P; U_, de, a = p['u'], p['u'].index(p['de']), p['u'].index(p['a']); n = len(U_); w = min(1.95, 12.8 / n); X = lambda i: -w * (n - 1) / 2 + i * w; self.etape(); C = [MI, CE, DI, UN, DX, CX, BRUN]
        H = VGroup(*[lab(t, TEAL_ if i in (de, a) else GRIS, w - .08, .7, 34, True).move_to([X(i), 2.9, 0]) for i, t in enumerate(U_)]); R = VGroup(*[Rectangle(width=w - .04, height=1.5, color='#D8C7B8', stroke_width=2, fill_color=WHITE, fill_opacity=1).move_to([X(i), 1.7, 0]) for i in range(n)]); self.play(FadeIn(H), FadeIn(R), run_time=.8); e, _, f = p['v'].replace(' ', '').partition(','); dg = {de - k: c for k, c in enumerate(reversed(e))}; dg.update({de + 1 + k: c for k, c in enumerate(f)}); s0 = T(p['v'] + ' ' + p['de'], 54, BRUN).move_to([0, .3, 0]); self.play(FadeIn(s0), self_focus(H[de]), run_time=.8); M = {i: T(c, 64, ENCRE).move_to([X(i), 1.7, 0]) for i, c in dg.items()}; self.play(LaggedStart(*[TransformFromCopy(s0, M[i]) for i in sorted(M)], lag_ratio=.3), run_time=1.3)
        vg = T(',', 80, ORF).move_to([X(de) + w / 2, 1.35, 0]); t = lab(f'les unités du nombre vont sous « {p["de"]} »', BRUN, None, .75, 28).move_to([0, -.8, 0]); self.play(FadeIn(vg, scale=2), FadeIn(t), run_time=.7); self.fin()
        self.etape(); self.play(FadeOut(t), run_time=.2); pas = 1 if a > de else -1; k = 1
        for i in range(de, a, pas):
            arc = ArcBetweenPoints([X(i), 3.35, 0], [X(i + pas), 3.35, 0], angle=-PI / 2 * pas, color=ORF, stroke_width=6).add_tip(tip_length=.2); k *= 10; q = T('× 10' if pas > 0 else '÷ 10', 24, BRUN).move_to([(X(i) + X(i + pas)) / 2, 3.72, 0]).set_stroke('#FFFEFB', 6, background=True); q.set_z_index(5); j = i + pas
            z = [FadeIn(M.setdefault(j, T('0', 64, FAUX).move_to([X(j), 1.7, 0])), scale=2)] if j not in M else []; self.play(Create(arc), FadeIn(q), vg.animate.move_to([X(j) + w / 2, 1.35, 0]), *z, run_time=1.1)
        kk = f'{k:,}'.replace(',', ' '); t = lab(f'1 {p["de"]} = {kk} {p["a"]} : je multiplie par {kk}' if pas > 0 else f'{kk} {p["de"]} = 1 {p["a"]} : je divise par {kk}', TEAL_, None, .85, 32).move_to([0, -.8, 0]); self.play(FadeIn(t), run_time=.6); self.fin(); self.etape(); self.play(Indicate(H[a], color=ORF), FadeOut(s0), run_time=.7); self.conclut(*p['fin'], y=-2.5, s=60)
TEAL_ = '#0E6B6B'
def self_focus(m): return Indicate(m, color=ORF, scale_factor=1.25)
# ---------- durées
class Duree(Corr):
    """pts : heures écrites ; ec : écarts dits ; tot : calculs du total ; inconnu : le dernier point est cherché."""
    def construct(self):
        p = self.P; pt = p['pts']; n = len(pt); X = [-5.6 + 11.2 * x for x in p['x']]; y = .7; self.etape(); L = Line([-6.6, y, 0], [6.6, y, 0], color=BRUN, stroke_width=7).add_tip(tip_length=.3); self.play(Create(L), run_time=.6); D_ = [VGroup(Dot([x, y, 0], radius=.14, color=JUSTE if i in (0, n - 1) else ORF), lab(t if not (p.get('inconnu') and i == n - 1) else '?', BRUN if i in (0, n - 1) else ORF_, None, .75, 32).move_to([x, y - .85, 0])) for i, (t, x) in enumerate(zip(pt, X))]; self.play(FadeIn(D_[0], scale=1.4), run_time=.6); self.play(FadeIn(D_[-1], scale=1.4), run_time=.6); self.fin(); self.etape(); E_ = []
        for i in range(n - 1):
            c = [DI, UN, CE, DX][i % 4]; arc = ArcBetweenPoints([X[i], y + .15, 0], [X[i + 1], y + .15, 0], angle=-PI / 1.8, color=c, stroke_width=7).add_tip(tip_length=.25); t = lab(p['ec'][i], c, None, .75, 34); t.move_to([(X[i] + X[i + 1]) / 2, min(3.52, y + .75 + (X[i + 1] - X[i]) * .27), 0]); self.play(Create(arc), run_time=1); self.play(FadeIn(t, scale=1.4), *([FadeIn(D_[i + 1], scale=1.4)] if i < n - 2 else []), run_time=.6); E_.append(t)
        if p.get('inconnu'): z = lab(pt[-1], JUSTE, None, .75, 32).move_to(D_[-1][1]); self.play(ReplacementTransform(D_[-1][1], z), run_time=.7)
        self.fin(); self.etape(); yy = -1.55
        for t in p['tot']: m = borne(T(t, 40, ENCRE), 12.4).move_to([0, yy, 0]); self.play(FadeIn(m, shift=UP * .2), run_time=.6); self.wait(.3); yy -= .72
        self.conclut(*p['fin'], y=-3.35, s=44)
ORF_ = '#8A6A00'
class Change(Corr):
    """150 min en paquets de 60."""
    def construct(self):
        p = self.P; n, k = p['n'], p['k']; q, r = divmod(n, k); self.etape(); W = 12.4 * min(1, n / 160); B = Rectangle(width=W, height=1.2, color=BRUN, stroke_width=4, fill_color=PALE[UN], fill_opacity=1).move_to([0, 2, 0]); self.play(FadeIn(B), FadeIn(T(f'{n} {p["de"]}', 44, BRUN).move_to([0, 3.1, 0])), run_time=.8); self.fin(); self.etape(); x = -W / 2; P_ = []
        for i in range(q + (1 if r else 0)): v = k if i < q else r; w = W * v / n; c = [DI, CE][i % 2] if i < q else DX; b = Rectangle(width=w, height=1.2, color=c, stroke_width=5, fill_color=PALE[c], fill_opacity=1).move_to([x + w / 2, 2, 0]); t = T(f'{v} {p["de"]}', 32, c); borne(t, w - .1).move_to(b); self.play(FadeIn(b), FadeIn(t), run_time=.6); l = lab(f'1 {p["a"]}' if i < q else f'{r} {p["de"]}', c, min(w - .1, 2.4), .8, 34).move_to([x + w / 2, .7, 0]); self.play(TransformFromCopy(b, l), run_time=.8); x += w; P_.append(l)
        self.fin(); self.etape(); [self.play(FadeIn(borne(T(t, 40), 12)
            .move_to([0, -.6 - .75 * i, 0])), run_time=.6) for i, t in enumerate(p['tot'])]; self.conclut(*p['fin'], y=-2.8, s=54)
# ---------- périmètre et aire
class Rectangles(Corr):
    """a × b, mode perim, aire ou cote ; un : unité."""
    def construct(self):
        p = self.P; a, b, un, m = p['a'], p['b'], p['un'], p['mode']; e = min(5.6 / a, 3.7 / b); w, h = a * e, b * e; cx, cy = -3.4, 1.35; g, d_, ba, ha = cx - w / 2, cx + w / 2, cy - h / 2, cy + h / 2; self.etape(); R = Rectangle(width=w, height=h, color=BRUN, stroke_width=5, fill_color=WHITE, fill_opacity=1).move_to([cx, cy, 0]); self.play(Create(R), run_time=1)
        la, lb = T(f'{a} {un}' if m != 'cote' else '?', 34, UN).move_to([cx, ba - .35 if m == 'aire' else ba + .38, 0]), T(f'{b} {un}' if m != 'cote' else '?', 34, DI).move_to([d_ + .15, cy, 0], aligned_edge=LEFT); self.play(FadeIn(la), FadeIn(lb), run_time=.6); q = lab({'perim': 'le tour : le périmètre', 'aire': 'l\'intérieur : l\'aire', 'cote': f'le tour fait {p.get("tour")} {un}'}[m], TEAL_, 5.6, .85, 32).move_to([3.9, 2.9, 0]); self.play(FadeIn(q), run_time=.5); self.fin(); self.etape()
        if m in ('perim', 'cote'):
            P_ = [([g, ba, 0], [d_, ba, 0], a, UN), ([d_, ba, 0], [d_, ha, 0], b, DI), ([d_, ha, 0], [g, ha, 0], a, UN), ([g, ha, 0], [g, ba, 0], b, DI)]; S = VGroup(); T_ = 12.2 / (2 * (a + b)); x = -6.1
            for u, v, k, c in P_:
                l = Line(u, v, color=c if m == 'perim' else UN, stroke_width=12); self.play(Create(l), run_time=.7); L2 = Line([x, -1.5, 0], [x + k * T_, -1.5, 0], color=c if m == 'perim' else UN, stroke_width=14); n_ = T(k if m == 'perim' else '?', 32, c if m == 'perim' else UN).move_to([x + k * T_ / 2, -1.05, 0]); self.play(TransformFromCopy(l, L2), FadeIn(n_), run_time=.7); self.add(Line([x, -1.7, 0], [x, -1.3, 0], color=ENCRE, stroke_width=4)); x += k * T_
        else:
            G = VGroup(); u = e if a <= 15 and b <= 12 else None
            for j in range(b): L_ = VGroup(*[Square(e - .03, color=UN, stroke_width=1.5, fill_color=PALE[UN], fill_opacity=1).move_to([g + (i + .5) * e, ba + (j + .5) * e, 0]) for i in range(a)]); G.add(L_)
            self.play(FadeIn(G[0], lag_ratio=.1), run_time=1); t = lab(f'1 rangée : {a} carreaux', UN, 5.6, .85, 32).move_to([3.9, 1.8, 0]); self.play(FadeIn(t), run_time=.5); self.play(LaggedStart(*[FadeIn(x, shift=UP * .2) for x in G[1:]], lag_ratio=.4), run_time=min(2.4, .4 * b)); self.play(FadeIn(lab(f'{b} rangées', DI, 5.6, .85, 32).move_to([3.9, .8, 0])), run_time=.5)
        self.fin(); self.etape(); yy = [1.7, .85, 0] if m != 'aire' else [-.35, -1.2]
        for y, t in zip(yy, p['cal']): self.play(FadeIn(borne(T(t, 42), 6).move_to([3.9, y, 0]), shift=UP * .2), run_time=.7); self.wait(.3)
        self.conclut(*p['fin'], y=-2.9, s=50)
# ---------- figures
class Figure(Corr):
    """f : figure ; marques : cotes, angles, pas_angles, para ; textes à droite."""
    F_ = {'carre': [(-1.7, -1.7), (1.7, -1.7), (1.7, 1.7), (-1.7, 1.7)], 'losange': [(-2.6, 0), (0, -1.6), (2.6, 0), (0, 1.6)], 'rect': [(-2.55, -1.7), (2.55, -1.7), (2.55, 1.7), (-2.55, 1.7)], 'trirect': [(-2.2, -1.6), (2.2, -1.6), (-2.2, 1.7)], 'isocele': [(-1.5, -1.7), (1.5, -1.7), (0, 1.9)]}
    def coin(self, i, c=JUSTE, k=.42): P = [np.array([*q, 0]) + self.o for q in self.F_[self.P['f']]]; n = len(P); p, u, v = P[i], P[(i + 1) % n] - P[i], P[i - 1] - P[i]; u, v = u / np.linalg.norm(u) * k, v / np.linalg.norm(v) * k; return VMobject(color=c, stroke_width=6).set_points_as_corners([p + u, p + u + v, p + v])
    def trait(self, i, n=2, c=UN): P = [np.array([*q, 0]) + self.o for q in self.F_[self.P['f']]]; a, b = P[i], P[(i + 1) % len(P)]; m, u = (a + b) / 2, (b - a) / np.linalg.norm(b - a); w = np.array([-u[1], u[0], 0]) * .2; return VGroup(*[Line(m + u * .14 * (k - (n - 1) / 2) - w, m + u * .14 * (k - (n - 1) / 2) + w, color=c, stroke_width=6) for k in range(n)])
    def construct(self):
        p = self.P; f = p['f']; self.o = np.array([-3.5, .8, 0]); self.etape(); tx = [lab(t, c, 6.2, .9, 32) for t, c in p['notes']]; [t.move_to([3.6, 2.6 - 1.15 * i, 0]) for i, t in enumerate(tx)]
        if f == 'cercle':
            c = Circle(2.1, color=BRUN, stroke_width=6).move_to(self.o); o = Dot(self.o, color=FAUX, radius=.1); self.play(FadeIn(o), Create(c), run_time=1.2); r = Line(self.o, self.o + RIGHT * 2.1, color=UN, stroke_width=9); self.play(Create(r), FadeIn(T('4 cm', 32, UN).move_to(self.o + [1.05, .4, 0])), FadeIn(tx[0]), run_time=.8); self.fin(); self.etape(); r2 = r.copy().set_color(DI); self.play(Rotate(r2, PI, about_point=self.o), run_time=1.4); self.play(FadeIn(T('4 cm', 32, DI).move_to(self.o + [-1.05, .4, 0])), FadeIn(tx[1]), run_time=.6); self.fin()
        elif f in ('para', 'perp'):
            d = Line([-6.4, -.6, 0], [-.7, -.6, 0], color=BRUN, stroke_width=7); e = Line([-6.4, 1.6, 0], [-.7, 1.6, 0], color=TEAL_, stroke_width=7) if f == 'para' else Line([-3.6, -2, 0], [-3.6, 3, 0], color=TEAL_, stroke_width=7); self.play(Create(d), run_time=.6); self.play(Create(e), run_time=.6); self.play(FadeIn(tx[0]), run_time=.4); self.fin(); self.etape()
            if f == 'para':
                for x in (-5.8, -3.55, -1.3): a = DoubleArrow([x, -.6, 0], [x, 1.6, 0], color=ORF, stroke_width=6, buff=.05, tip_length=.22); self.play(GrowFromCenter(a), FadeIn(T('3 cm', 28, ORF_).move_to([x + .55, .5, 0])), run_time=.7)
            else:
                eq = Polygon([-3.6, -.6, 0], [-1.6, -.6, 0], [-3.6, 2.1, 0], color=ORF, stroke_width=5, fill_color=OR, fill_opacity=.85).shift(RIGHT * 3); self.play(FadeIn(eq), run_time=.4); self.play(eq.animate.shift(LEFT * 3), run_time=1.1); k = VMobject(color=JUSTE, stroke_width=7).set_points_as_corners([[-3.6, -.2, 0], [-3.2, -.2, 0], [-3.2, -.6, 0]]); self.play(Create(k), run_time=.5); self.play(FadeOut(eq), run_time=.4)
            self.play(FadeIn(tx[1]), run_time=.5); self.fin()
        else:
            P = [np.array([*q, 0]) + self.o for q in self.F_[f]]; g = Polygon(*P, color=BRUN, stroke_width=7, fill_color='#FFF8E8', fill_opacity=1); self.play(Create(g), run_time=1.4)
            for a, b, t in p.get('mesures', []): self.play(FadeIn(T(t, 32, UN).move_to(np.array([a, b, 0]) + self.o)), run_time=.4)
            self.play(FadeIn(tx[0]), run_time=.5)
            for i, n in p.get('cotes', []): s = Line(P[i], P[(i + 1) % len(P)], color=UN if n == 2 else DI, stroke_width=11); self.play(Create(s), FadeIn(self.trait(i, n, ENCRE)), run_time=.55)
            self.fin(); self.etape()
            if p.get('diag'): D1, D2 = Line(P[0], P[2], color=TEAL_, stroke_width=6), Line(P[1], P[3], color=FAUX, stroke_width=6); self.play(Create(D1), run_time=.8); self.play(Create(D2), run_time=.8); k = Square(.36, color=JUSTE, stroke_width=6).rotate(PI / 4).move_to(self.o + UP * .255); self.play(Create(k), run_time=.5)
            for i in p.get('droits', []): eq = VMobject(color=ORF, stroke_width=0, fill_color=OR, fill_opacity=.9); c = self.coin(i); ci = Circle(.75, color=ORF, stroke_width=6).move_to(P[i]); self.play(Create(ci), run_time=.35); self.play(Create(c), run_time=.4); self.play(FadeOut(ci), run_time=.2)
            for i in p.get('faux', []): ci = Circle(.75, color=FAUX, stroke_width=6).move_to(P[i]); self.play(Create(ci), run_time=.5); self.play(Wiggle(ci), run_time=.7)
            len(tx) > 1 and self.play(FadeIn(tx[1]), run_time=.5); self.fin()
        self.etape(); [self.play(FadeIn(t), run_time=.4) for t in tx[2:]]; self.conclut(*p['fin'], y=-2.8, s=52)
# ---------- proportionnalité, pourcentage
class Proportion(Corr):
    """noms des lignes ; k quantités connues, v leur prix, x quantités cherchées."""
    def construct(self):
        p = self.P; k, v, x = p['k'], p['v'], p['x']; u = v // k; self.etape(); Y = [1.5, .1]; W = [3.6, 2.4, 2.4, 2.4]; X = [-4.6, -1.3, 1.5, 4.3]; val = [[p['l1'], k, 1, x], [p['l2'], v, u, x * u]]; C = [UN, DI]; K = [[None] * 4, [None] * 4]
        for i in range(2):
            for j in range(4): t = val[i][j] if (i, j) not in ((1, 2), (1, 3)) else '?'; K[i][j] = lab(str(t), C[i], W[j], 1.15, 40 if j else 28, not j).move_to([X[j], Y[i], 0])
        ordre = [(0, 0), (1, 0), (0, 1), (1, 1), (0, 3), (1, 3)]; [self.play(FadeIn(K[i][j]), run_time=.45) for i, j in ordre]; self.fin(); self.etape(); self.play(FadeIn(K[0][2]), FadeIn(K[1][2]), run_time=.5)
        def fl(a, b, y, t, c, up): r = ArcBetweenPoints([X[a] + .3, y, 0], [X[b] - .3, y, 0], angle=(-1 if up else 1) * PI / 2, color=c, stroke_width=6).add_tip(tip_length=.22); return VGroup(r, T(t, 34, c).move_to([(X[a] + X[b]) / 2, y + (.95 if up else -.95), 0]))
        a, b = fl(1, 2, 2.2, f'÷ {k}', FAUX, 1), fl(1, 2, -.6, f'÷ {k}', FAUX, 0); self.play(FadeIn(a), run_time=.7); self.play(FadeIn(b), run_time=.7); z = lab(str(u), C[1], 2.4, 1.15, 40).move_to(K[1][2]); self.play(Transform(K[1][2], z), Flash(z, color=ORF), run_time=.8); self.fin(); self.etape(); a, b = fl(2, 3, 2.2, f'× {x}', JUSTE, 1), fl(2, 3, -.6, f'× {x}', JUSTE, 0); self.play(FadeIn(a), run_time=.7); self.play(FadeIn(b), run_time=.7); z = lab(str(x * u), JUSTE, 2.4, 1.15, 44).move_to(K[1][3]); self.play(Transform(K[1][3], z), Flash(z, color=JUSTE), run_time=.8); self.conclut(*p['fin'], y=-2.9, s=50)
class Pourcent(Corr):
    """v partagé en n parts ; k parts prises."""
    def construct(self):
        p = self.P; v, n, k = p['v'], p['n'], p['k']; u = p['part']; self.etape(); W = 12.4; w = W / n; B = VGroup(*[Rectangle(width=w, height=1.4, color=BRUN, stroke_width=3, fill_color=WHITE, fill_opacity=1).move_to([-W / 2 + (i + .5) * w, 1.4, 0]) for i in range(n)]); T0 = Rectangle(width=W, height=1.4, color=BRUN, stroke_width=5, fill_color=PALE[UN], fill_opacity=1).move_to([0, 1.4, 0]); br = Brace(T0, UP, color=BRUN); t0 = T(f'100 % : {v}', 40, BRUN).next_to(br, UP, buff=.12); self.play(FadeIn(T0), GrowFromCenter(br), FadeIn(t0), run_time=1); self.fin()
        self.etape(); self.play(FadeIn(B), FadeOut(T0), run_time=.9); pc = 100 // n; c1 = B[0]; self.play(c1.animate.set_fill(PALE[DI]), run_time=.4); t1 = lab(f'{pc} % : {v} ÷ {n} = {u}', DI, None, .9, 38).move_to([-2.6 if n > 5 else -1.5, -.3, 0]); self.play(FadeIn(t1), FadeIn(borne(T(u, 32, DI), w - .1).move_to(c1)), run_time=.7); self.fin(); self.etape()
        if k > 1: [self.play(B[i].animate.set_fill(PALE[DI]), FadeIn(borne(T(u, 32, DI), w - .1).move_to(B[i])), run_time=.5) for i in range(1, k)]
        b2 = Brace(VGroup(*B[:k]), DOWN, color=JUSTE); self.play(FadeOut(t1), GrowFromCenter(b2), run_time=.5); self.play(FadeIn(lab(p['cal'], JUSTE, None, .9, 38).next_to(b2, DOWN, buff=.15).shift(RIGHT * max(0, 2.2 - k * w / 2))), run_time=.6); self.conclut(*p['fin'], y=-2.6, s=52)
# ---------- graphique et problèmes à étapes
class Barres(Corr):
    def construct(self):
        p = self.P; v, l = p['v'], p['l']; self.etape(); e = 4.6 / 20; y0 = -2; ax = VGroup(Line([-6, y0, 0], [.9, y0, 0], color=BRUN, stroke_width=5), Line([-6, y0, 0], [-6, y0 + 4.9, 0], color=BRUN, stroke_width=5)); gr = VGroup(*[VGroup(Line([-6, y0 + g * e, 0], [.9, y0 + g * e, 0], color='#E3D3C3', stroke_width=2), T(g, 24, GRIS).move_to([-6.4, y0 + g * e, 0])) for g in (0, 5, 10, 15, 20)]); self.play(FadeIn(gr), Create(ax), run_time=.8); B = []
        for i, (a, n) in enumerate(zip(l, v)): b = Rectangle(width=1.1, height=n * e, color=UN, stroke_width=3, fill_color=PALE[UN], fill_opacity=1).move_to([-5 + i * 1.6, y0 + n * e / 2, 0]); B.append(b); self.play(GrowFromEdge(b, DOWN), FadeIn(T(a, 24).move_to([-5 + i * 1.6, y0 - .35, 0])), run_time=.5)
        self.fin(); self.etape(); K = []
        for i in p['lire']: self.play(B[i].animate.set_fill(OR).set_stroke(ORF, 7), run_time=.4); g = DashedLine([-5 + i * 1.6, y0 + v[i] * e, 0], [-6, y0 + v[i] * e, 0], color=ORF, stroke_width=6); self.play(Create(g), run_time=.7); t = T(v[i], 40, ORF_).move_to([-5 + i * 1.6, y0 + v[i] * e + .35, 0]); self.play(FadeIn(t, scale=1.6), run_time=.5); K.append(t)
        self.fin(); self.etape(); y = 2.2
        for t in p['cal']: m = borne(T(t, 42), 5.6).move_to([4.1, y, 0]); self.play(FadeIn(m, shift=UP * .2), run_time=.7); self.wait(.3); y -= .9
        self.conclut(*p['fin'], y=-3.35, s=44)
class Etapes(Corr):
    """Problème à étapes : données triées, puis chaque calcul avec son schéma en barres. etapes : (titre, [(texte, taille, couleur, barré)], total, calcul)."""
    def construct(self):
        p = self.P; self.etape(); D_ = VGroup(*[lab(t, c, None, .85, 32) for t, c in p['donnees']]); D_.arrange(RIGHT, buff=.35); borne(D_, 12.8).move_to([0, 3.1, 0]); [self.play(FadeIn(x, shift=DOWN * .2), run_time=.6) for x in D_]; q = lab('Je cherche : ' + p['cherche'], TEAL_, None, .85, 32); borne(q, 12.8).move_to([0, 2.05, 0]); self.play(FadeIn(q), run_time=.6); self.fin(); C = {'u': UN, 'd': DI, 'c': CE, 'g': JUSTE}; av = None
        for i, (ti, ba, tot, cal) in enumerate(p['etapes']):
            self.etape(); av and self.play(FadeOut(av), run_time=.4); tt = lab(ti, BRUN, None, .7, 30, True).move_to([0, 1.05, 0]); som = sum(b[1] for b in ba); W = 11; x = -W / 2; g = VGroup(tt); self.play(FadeIn(tt), run_time=.4)
            for t, n, c, *x_ in ba:
                w = W * n / som; r = Rectangle(width=w, height=1, color=C[c], stroke_width=4, fill_color=PALE.get(C[c], '#CFE8D5'), fill_opacity=1).move_to([x + w / 2, .1, 0]); z = borne(T(t, 32, C[c]), w - .12).move_to(r); self.play(FadeIn(r), FadeIn(z), run_time=.45); g.add(r, z); x += w
                if x_ and x_[0]: k = Line(r.get_corner(DL), r.get_corner(UR), color=FAUX, stroke_width=6); self.play(Create(k), run_time=.4); g.add(k)
            if tot: b = BraceBetweenPoints([-W / 2, -.45, 0], [W / 2, -.45, 0], color=BRUN); t = T(tot, 32, BRUN).move_to([0, -1.15, 0]); self.play(GrowFromCenter(b), FadeIn(t), run_time=.6); g.add(b, t)
            m = borne(T(cal, 54, JUSTE), 12).move_to([0, -2.05, 0]); self.play(FadeIn(m, scale=1.4), run_time=.8); g.add(m); av = g; self.fin()
        self.etape(); self.conclut(*p['fin'], y=-3.2, s=48)
for nom, (sc, par, S, seul) in toutes().items():
    if sc in globals(): globals()[nom] = type(nom, (globals()[sc],), dict(P=par, SEUL=seul, V=.6 if seul else .72 if nom[3] != 'g' else .85, __module__=__name__))
