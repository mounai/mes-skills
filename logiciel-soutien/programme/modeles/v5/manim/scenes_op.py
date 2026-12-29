"""Opérations posées, un geste par clic : la colonne étudiée est agrandie dans une loupe (zoom avant), le reste est atténué, puis la vue globale revient (zoom arrière)."""
from base_ma import *
RG = [('unités', UN), ('dizaines', DI), ('centaines', CE), ('mille', MI)]; SG = ['unité', 'dizaine', 'centaine', 'millier']
X0, PAS, YT, YR, YA, YB, YL, YS = -2.05, 1.5, 3.4, 2.4, 1.3, -.05, -.85, -1.8
def piece(r, nb=1):
    """Matériel d'un rang : cube, barre, plaque, millier."""
    if r == 0: return unite().scale(2)
    if r == 1: return barre().scale(.85)
    if r == 2: return plaque().scale(.62 if nb <= 6 else .4)
    q = VGroup(RoundedRectangle(width=1.5, height=1.1, corner_radius=.12, color=MI, stroke_width=3, fill_color=PALE[MI], fill_opacity=1), T('1 000', 26, MI)); return q
class Posee(Base):
    S = 84; V = 1; DEB = None; PAS, X0, DS = PAS, X0, 1.15        # V : durée des gestes ; DEB : gestes qui commencent un nouveau clip (None = tous)
    def play(self, *a, **k): k['run_time'] = k.get('run_time', 1) * self.V; super().play(*a, **k)
    def etape(self, nom, r=0):
        if self.DEB is None or nom in self.DEB or f'{nom}{r}' in self.DEB or self.n == 0: self.clic()
    def larg(self, n):
        if n > 3: self.PAS, self.X0, self.DS = 1.28, -1.95, .98
    def x(self, r): return self.X0 - r * self.PAS
    def tete(self, rangs):
        self.tags = VGroup(*[VGroup(RoundedRectangle(width=self.PAS - .06, height=.5, corner_radius=.16, stroke_width=0, fill_color=RG[r][1], fill_opacity=1), T(RG[r][0], 19 * self.PAS / 1.5, WHITE)).move_to([self.x(r), YT, 0]) for r in rangs]); return self.tags
    def nombre(self, n, y): s = str(n); return {len(s) - 1 - i: T(c, self.S, RG[len(s) - 1 - i][1]).move_to([self.x(len(s) - 1 - i), y, 0]) for i, c in enumerate(s)}
    def autres(self, r): return [m for k, m in self.tous if k != r]
    def attenue(self, r, o): return [m.animate.set_opacity(o) for m in self.autres(r)]
    def loupe_ouvre(self, r, chiffres):
        """Zoom avant : le cadre de la colonne grandit jusqu'à la loupe."""
        c = RG[r][1]; self.cadre = RoundedRectangle(width=1.4, height=6.3, corner_radius=.25, color=c, stroke_width=6).move_to([self.x(r), .72, 0]); self.play(Create(self.cadre), *self.attenue(r, .16), run_time=.9)
        self.lp = RoundedRectangle(width=7.5, height=7.2, corner_radius=.35, color=c, stroke_width=6, fill_color=WHITE, fill_opacity=1).move_to([3.2, 0, 0]); self.lp.set_z_index(5)
        self.tl = VGroup(RoundedRectangle(width=2.9, height=.72, corner_radius=.22, stroke_width=0, fill_color=c, fill_opacity=1), T(RG[r][0], 32, WHITE)).move_to([3.2, 3.05, 0]).set_z_index(6)
        ys = [1.55, -.1, -1.75]; self.gros = [m.copy().set_z_index(7) for m in chiffres]; depart = self.cadre.copy().set_z_index(5).set_fill(WHITE, 1)
        self.add(depart); self.play(Transform(depart, self.lp), FadeIn(self.tl), *[g.animate.scale(1.5 if i < 2 else 1.5 * self.S / 46).move_to([3.2, ys[i] - (0 if len(chiffres) > 2 else .5), 0]) for i, g in enumerate(self.gros)], run_time=1.4); self.lp = depart
        if len(self.gros) > 2: t = T('la retenue', 26, c, False).move_to([5, -1.75, 0]).set_z_index(7); self.play(FadeIn(t), run_time=.4); self.gros.append(t)
    def loupe_ferme(self, r, reste):
        """Zoom arrière : la loupe redevient la colonne, puis tout réapparaît."""
        c = self.cadre.copy(); self.play(FadeOut(VGroup(*reste)), FadeOut(self.tl), Transform(self.lp, c), run_time=1); self.play(FadeOut(self.lp), FadeOut(self.cadre), *self.attenue(r, 1), run_time=.7)
    def calcule(self, r, v, s):
        """7 + 5 = 12 avec le matériel ; v = valeurs dans l'ordre dit (la retenue en dernier)."""
        c = RG[r][1]; morceaux = []
        for i, k in enumerate(v): morceaux += ([('+', ENCRE)] if i else []) + [(str(k), c)]
        ex = Tx(*morceaux, ('=', ENCRE), (str(s), JUSTE), s=62, buff=.26).move_to([3.2, 2.05, 0]).set_z_index(7); g = [m for m in self.gros if m.height > .9]; ch = [ex[i] for i in range(0, 2 * len(v), 2)]; et = self.gros[3:]
        self.play(*[ReplacementTransform(a, b) for a, b in zip(self.gros[:len(v)], ch)], *[FadeOut(m) for m in et], run_time=1); self.play(*[FadeIn(ex[i]) for i in range(1, 2 * len(v) - 1, 2)], *[FadeIn(c_) for c_ in ch[len(self.gros[:len(v)]):]], FadeIn(ex[-2]), run_time=.4)
        self.mat = []; k = 0; cols = 5 if r == 0 else 10 if r == 1 else 3
        for i, nb in enumerate(v):
            lot = [piece(r, s) for _ in range(nb)]
            for o in lot: self.place(o, r, k, s); k += 1; o.set_z_index(7)
            self.mat += lot
            if lot: self.play(LaggedStart(*[FadeIn(o, scale=.4) for o in lot], lag_ratio=.15), run_time=.5 + .1 * nb)
        self.play(FadeIn(ex[-1], scale=1.8), run_time=.6); self.ex = ex
    def place(self, o, r, k, s=1):
        if r == 0: g, k2 = k // 10, k % 10; o.move_to([.75 + (k2 % 5) * .6 + g * 3.9, .45 - (k2 // 5) * .6, 0])
        elif r == 1: g, k2 = k // 10, k % 10; o.move_to([.2 + k2 * .37 + g * 4.4, .15, 0])
        elif r == 2 and s > 6: o.move_to([1.05 + (k % 5) * 1.07, .75 - (k // 5) * 1.05, 0])
        elif r == 2: o.move_to([1.6 + (k % 3) * 1.6, .55 - (k // 3) * 1.58, 0])
        else: o.move_to([1.3 + (k % 3) * 1.8, .6 - (k // 3) * 1.25, 0])
    def inscrit(self, r, s, dernier=False):
        """Échange dix contre un, écrit le chiffre, déplace la retenue, puis zoom arrière."""
        c = RG[r][1]; u, d = s % 10, s // 10; gauche = [self.ex, *self.mat]
        if d and not dernier:
            c2 = RG[r + 1][1]; dix = VGroup(*self.mat[:10]); rst = VGroup(*self.mat[10:]); cad = SurroundingRectangle(dix, color=ORF, stroke_width=6, buff=.1, corner_radius=.1).set_z_index(8); self.play(Create(cad), run_time=.6)
            gros = (barre().scale(.85) if r == 0 else plaque().scale(.8) if r == 1 else piece(3)).move_to(dix).set_z_index(8); self.play(FadeOut(cad), FadeOut(dix, scale=.6), FadeIn(gros), Flash(gros, color=ORF, flash_radius=1.2, line_length=.3), run_time=.8)
            e1 = T(f'1 {SG[r + 1]}', 30, c2).move_to([dix.get_x(), -1.35, 0]).set_z_index(7); e2 = T(f'{u} {SG[r]}' + ('s' if u > 1 else ''), 30, c).move_to([max(rst.get_x(), 5.3) if rst else 5.3, -1.35, 0]).set_z_index(7); self.play(FadeIn(e1), FadeIn(e2), run_time=.5)
            a, b = T('1', 70, c2).move_to([dix.get_x(), -2.5, 0]).set_z_index(9), T(str(u), 84, c).move_to([e2.get_x(), -2.5, 0]).set_z_index(9); self.play(ReplacementTransform(e1.copy(), a), ReplacementTransform(e2.copy(), b), run_time=.7); gauche = [self.ex, rst, gros, e1, e2]
        else:
            b = T(str(u), 84, c).move_to([3.2, -2.75, 0]).set_z_index(9); a = None; self.play(ReplacementTransform(self.ex[-1].copy(), b), run_time=.7)
            if d: h = T(str(d), 84, RG[r + 1][1]).move_to([2.5, -2.75, 0]).set_z_index(9); self.play(FadeIn(h), run_time=.4); self.play(h.animate(path_arc=-.6).move_to([self.x(r + 1), YS, 0]), run_time=1); self.res[r + 1] = h; self.tous.append((r + 1, h))
        self.wait(.2); self.play(b.animate(path_arc=-.6).move_to([self.x(r), YS, 0]), run_time=1.2)
        if a is not None: self.play(a.animate(path_arc=.8).scale(46 / 70).move_to([self.x(r + 1), YR, 0]), run_time=1.3); self.ret[r + 1] = a; self.tous.append((r + 1, a))
        self.res[r] = b; self.tous.append((r, b)); self.loupe_ferme(r, gauche)
        if a is not None: self.play(Indicate(a, color=ORF, scale_factor=1.5), run_time=.7)
def fr(n): return f'{n:,}'.replace(',', ' ')
def etiq(t, y, c, x=2.9): return VGroup(RoundedRectangle(width=4.3, height=.85, corner_radius=.25, color=c, stroke_width=3, fill_color=WHITE, fill_opacity=1), T(t, 32, c)).move_to([x, y, 0])
class Addition(Posee):
    """1 placer ; 2 signe et noms ; puis, pour chaque rang : focalisation, calcul, inscription ; synthèse ; vérification."""
    A, B = 347, 285
    NOMS = ('terme 1', 'terme 2')
    def construct(self):
        A, B = self.A, self.B; n = max(len(str(A)), len(str(B))); self.larg(len(str(A + B))); a, b = self.nombre(A, YA), self.nombre(B, YB); self.ret, self.res = {}, {}; tg = self.tete(range(n))
        self.etape('pose'); src = [Tx((str(A), ENCRE), s=70).move_to([2.6, YA, 0]), Tx((str(B), ENCRE), s=70).move_to([2.6, YB, 0])]
        self.play(FadeIn(src[0], shift=LEFT * .4), FadeIn(src[1], shift=LEFT * .4), run_time=.6); self.play(LaggedStart(*[FadeIn(t, shift=DOWN * .3) for t in tg], lag_ratio=.2), run_time=.9)
        for d, s in ((a, src[0]), (b, src[1])): self.play(LaggedStart(*[ReplacementTransform(s[0][len(d) - 1 - r], d[r]) for r in sorted(d)], lag_ratio=.35), run_time=1.7)
        g = VGroup(*[DashedVMobject(RoundedRectangle(width=self.PAS - .25, height=2.6, corner_radius=.2, color=RG[r][1], stroke_width=4)).move_to([self.x(r), (YA + YB) / 2, 0]) for r in range(n)]); self.play(FadeIn(g), run_time=.6); self.wait(.4); self.play(FadeOut(g), run_time=.4); self.fin()
        self.etape('noms'); sg = T('+', self.S, ENCRE).move_to([self.x(n - 1) - self.DS, YB, 0]); tr = Line([self.x(n - 1) - self.DS - .35, YL, 0], [self.X0 + .75, YL, 0], color=ENCRE, stroke_width=7); self.play(FadeIn(sg, scale=1.8), run_time=.6); self.play(Create(tr), run_time=.6)
        n1, n2, n3 = etiq(self.NOMS[0], YA, BRUN), etiq(self.NOMS[1], YB, BRUN), etiq('somme : ?', YS, JUSTE); fl = VGroup(*[Arrow([.65, y, 0], [self.X0 + .7, y, 0], color=co, stroke_width=5, buff=.05, max_tip_length_to_length_ratio=.15) for y, co in ((YA, BRUN), (YB, BRUN), (YS, JUSTE))])
        for e, f in zip((n1, n2, n3), fl): self.play(FadeIn(e), GrowArrow(f), run_time=.7)
        self.fin()
        self.tous = [(r, m) for d in (a, b) for r, m in d.items()] + [(-1, sg), (-1, tr)] + [(r, tg[r]) for r in range(n)]; c = 0
        for r in range(n):
            v = [int(str(X)[::-1][r]) for X in (A, B) if len(str(X)) > r]; self.etape('zoom', r)
            if not r: self.play(FadeOut(VGroup(n1, n2, n3, fl)), run_time=.4)
            self.loupe_ouvre(r, [d[r] for d in (a, b) if r in d] + ([self.ret[r]] if c else [])); self.fin()
            self.etape('calcul', r); v += [1] if c else []; v += [0] if len(v) == 1 else []; s = sum(v); self.calcule(r, v, s); self.fin(); self.etape('ecrit', r); self.inscrit(r, s, r == n - 1); c = s // 10; self.fin()
        self.etape('somme'); cad = SurroundingRectangle(VGroup(*self.res.values()), color=JUSTE, stroke_width=6, buff=.18, corner_radius=.2); self.play(Create(cad), run_time=.7); n3 = etiq('somme', YS, JUSTE); fl[2].put_start_and_end_on([.65, YS, 0], [self.X0 + 1, YS, 0])
        for e, f in zip((n1, n2, n3), fl): self.play(FadeIn(e), GrowArrow(f), run_time=.6)
        if self.DEB is not None: self.play(FadeIn(Tx((fr(A), BRUN), ('+', ENCRE), (fr(B), BRUN), ('=', ENCRE), (fr(A + B), JUSTE), s=40, buff=.2).move_to([3.3, -3.1, 0]), scale=1.3), run_time=.7); self.wait(.8); self.fin(); return
        self.fin(); self.etape('verif'); S = A + B; self.play(FadeOut(VGroup(n1, n2, n3, fl)), run_time=.4)
        ps = [T('Je vérifie', 36, BRUN).move_to([3.2, 3.1, 0]), T(f'{S}', 64, JUSTE).move_to([3.2, 1.9, 0]), T(f'− {B}', 64, ENCRE).move_to([3.0, .7, 0]), T(f'{A}', 64, ENCRE).move_to([3.2, -.8, 0])]; l = Line([1.8, 0, 0], [4.6, 0, 0], color=ENCRE, stroke_width=6)
        self.play(FadeIn(ps[0])); self.play(TransformFromCopy(VGroup(*[self.res[r] for r in sorted(self.res, reverse=True)]), ps[1]), run_time=1); self.play(TransformFromCopy(VGroup(*[b[r] for r in sorted(b, reverse=True)]), ps[2]), run_time=1); self.play(Create(l), run_time=.4); self.play(FadeIn(ps[3], scale=1.4), run_time=.6)
        k = VGroup(*[a[r] for r in a]); self.play(Create(SurroundingRectangle(k, color=JUSTE, buff=.15, corner_radius=.2, stroke_width=5)), Create(SurroundingRectangle(ps[3], color=JUSTE, buff=.18, corner_radius=.2, stroke_width=5)), run_time=.8); self.play(FadeIn(T('C\'est juste : je retrouve le terme 1.', 27, JUSTE).move_to([3.1, -2.2, 0])), run_time=.5); self.fin()
class P01(Addition): A, B = 347, 285
# corrections d'exercices : corr.json = {nom: [opération, a, b, mode]} ; mode « rangs » : un clip par rang ; « vite » : le même, plus rapide ; « seul » : un clip
import json, os
DEBUTS = {'rangs': {'pose', 'zoom', 'somme'}, 'vite': {'pose', 'zoom', 'somme'}, 'seul': {'pose'}}
for nom, (op, a_, b_, mode) in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'corr.json'))).items():
    if op == '+' and ',' not in a_ + b_: globals()[nom] = type(nom, (Addition,), dict(A=int(a_), B=int(b_), DEB=DEBUTS[mode], NOMS=('terme 1', 'terme 2'), V={'rangs': .8, 'vite': .62, 'seul': .55}[mode], __module__=__name__))
