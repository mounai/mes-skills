"""Opérations posées, un geste par clic : la colonne étudiée est agrandie dans une loupe (zoom avant), le reste est atténué, puis la vue globale revient (zoom arrière)."""
from base_ma import *
RG = [('unités', UN), ('dizaines', DI), ('centaines', CE), ('mille', MI)]; SG = ['unité', 'dizaine', 'centaine', 'millier']; RD = [('centièmes', CX), ('dixièmes', DX)]
X0, PAS, YT, YR, YA, YB, YL, YS = -2.05, 1.5, 3.4, 2.4, 1.3, -.05, -.85, -1.8
def piece(k, nb=1, c=None, val='1 000'):
    """Matériel : 0 cube, 1 barre, 2 plaque, 3 étiquette. c : couleur du rang."""
    c = c or RG[k][1]
    if k == 0: return unite(c).scale(2)
    if k == 1: return barre(c).scale(.85)
    if k == 2: return plaque(c).scale(.62 if nb <= 6 else .4 if nb <= 10 else .36)
    return VGroup(RoundedRectangle(width=1.5, height=1.1, corner_radius=.12, color=c, stroke_width=3, fill_color=PALE[c], fill_opacity=1), T(val, 26, c))
class Posee(Base):
    S = 84; V = 1; DEB = None; PAS, X0, DS = PAS, X0, 1.15        # V : durée des gestes ; DEB : gestes qui commencent un nouveau clip (None = tous)
    def play(self, *a, **k): k['run_time'] = k.get('run_time', 1) * self.V; super().play(*a, **k)
    def etape(self, nom, r=0):
        if self.DEB is None or nom in self.DEB or f'{nom}{r}' in self.DEB or self.n == 0: self.clic()
    D = 0                                           # nombre de colonnes après la virgule ; la colonne 0 est toujours la dernière à droite
    def larg(self, n):
        if n > 3: self.PAS, self.X0, self.DS = (1.28, -1.95, .98) if not self.D else (1.2, -1.9, .85)
    def x(self, r): return self.X0 - r * self.PAS - (.34 if self.D and r >= self.D else 0)
    def rg(self, r): return RD[2 - self.D + r] if r < self.D else RG[r - self.D]
    def sg(self, r): return RD[2 - self.D + r][0][:-1] if r < self.D else SG[r - self.D]
    def kind(self, r): return min(3, r + (2 - self.D if self.D else 0))
    def piece(self, r, nb=1): return piece(self.kind(r), nb, self.rg(r)[1], '10' if self.D else '1 000')
    def nombre(self, s, y):
        """Un nombre posé : {colonne: chiffre} ; les zéros ajoutés après la virgule sont gris."""
        e, _, f = str(s).partition(','); g = {}
        for i, c in enumerate(reversed(e)): g[self.D + i] = T(c, self.S, self.rg(self.D + i)[1])
        for i in range(self.D): c = f[i] if i < len(f) else None; k = self.D - 1 - i; g[k] = T(c or '0', self.S, self.rg(k)[1] if c else '#B5ABA1')
        for k, m in g.items(): m.move_to([self.x(k), y, 0])
        return g
    def val(self, s): e, _, f = str(s).partition(','); t = e + f.ljust(self.D, '0'); return {i: int(c) for i, c in enumerate(reversed(t))}
    def virgule(self, y): return T(',', self.S, ENCRE).move_to([(self.x(self.D) + self.x(self.D - 1)) / 2, y - .38, 0])
    def tete(self, rangs):
        self.tags = VGroup(*[VGroup(RoundedRectangle(width=self.PAS - .06, height=.5, corner_radius=.16, stroke_width=0, fill_color=self.rg(r)[1], fill_opacity=1), T(self.rg(r)[0], 19 * self.PAS / 1.5, WHITE)).move_to([self.x(r), YT, 0]) for r in rangs]); return self.tags
    def autres(self, r): return [m for k, m in self.tous if k != r]
    def attenue(self, r, o): return [m.animate.set_opacity(o) for m in self.autres(r)]
    def loupe_ouvre(self, r, chiffres):
        """Zoom avant : le cadre de la colonne grandit jusqu'à la loupe."""
        c = self.rg(r)[1]; self.cadre = RoundedRectangle(width=1.4, height=6.3, corner_radius=.25, color=c, stroke_width=6).move_to([self.x(r), .72, 0]); self.play(Create(self.cadre), *self.attenue(r, .16), run_time=.9)
        self.lp = RoundedRectangle(width=7.5, height=7.2, corner_radius=.35, color=c, stroke_width=6, fill_color=WHITE, fill_opacity=1).move_to([3.2, 0, 0]); self.lp.set_z_index(5)
        self.tl = VGroup(RoundedRectangle(width=2.9, height=.72, corner_radius=.22, stroke_width=0, fill_color=c, fill_opacity=1), T(self.rg(r)[0], 32, WHITE)).move_to([3.2, 3.05, 0]).set_z_index(6)
        ys = [1.55, -.1, -1.75]; self.gros = [m.copy().set_z_index(7) for m in chiffres]; [setattr(g, 'fs', getattr(m, 'fs', self.S)) for g, m in zip(self.gros, chiffres)]; depart = self.cadre.copy().set_z_index(5).set_fill(WHITE, 1)
        self.add(depart); self.play(Transform(depart, self.lp), FadeIn(self.tl), *[g.animate.scale(1.5 * self.S / getattr(g, 'fs', self.S)).move_to([3.2, ys[i] - (0 if len(chiffres) > 2 else .5), 0]) for i, g in enumerate(self.gros)], run_time=1.4); self.lp = depart
        if len(self.gros) > 2: t = T('la retenue', 26, c, False).move_to([5, -1.75, 0]).set_z_index(7); self.play(FadeIn(t), run_time=.4); self.gros.append(t)
    def loupe_ferme(self, r, reste):
        """Zoom arrière : la loupe redevient la colonne, puis tout réapparaît."""
        c = self.cadre.copy(); self.play(FadeOut(VGroup(*reste)), FadeOut(self.tl), Transform(self.lp, c), run_time=1); self.play(FadeOut(self.lp), FadeOut(self.cadre), *self.attenue(r, 1), run_time=.7)
    def calcule(self, r, v, s):
        """7 + 5 = 12 avec le matériel ; v = valeurs dans l'ordre dit (la retenue en dernier)."""
        c = self.rg(r)[1]; morceaux = []
        for i, k in enumerate(v): morceaux += ([('+', ENCRE)] if i else []) + [(str(k), c)]
        ex = Tx(*morceaux, ('=', ENCRE), (str(s), JUSTE), s=62, buff=.26).move_to([3.2, 2.05, 0]).set_z_index(7); g = [m for m in self.gros if m.height > .9]; ch = [ex[i] for i in range(0, 2 * len(v), 2)]; et = self.gros[3:]
        self.play(*[ReplacementTransform(a, b) for a, b in zip(self.gros[:len(v)], ch)], *[FadeOut(m) for m in et], run_time=1); self.play(*[FadeIn(ex[i]) for i in range(1, 2 * len(v) - 1, 2)], *[FadeIn(c_) for c_ in ch[len(self.gros[:len(v)]):]], FadeIn(ex[-2]), run_time=.4)
        self.mat = []; k = 0; _ = 0
        for i, nb in enumerate(v):
            lot = [self.piece(r, s) for _ in range(nb)]
            for o in lot: self.place(o, r, k, s); k += 1; o.set_z_index(7)
            self.mat += lot
            if lot: self.play(LaggedStart(*[FadeIn(o, scale=.4) for o in lot], lag_ratio=.15), run_time=.5 + .1 * nb)
        self.play(FadeIn(ex[-1], scale=1.8), run_time=.6); self.ex = ex
    def place(self, o, r, k, s=1):
        q = self.kind(r)
        if q == 0: g, k2 = k // 10, k % 10; o.move_to([.75 + (k2 % 5) * .6 + g * 3.4, .45 - (k2 // 5) * .6, 0])
        elif q == 1: o.move_to([-.05 + k * .36 + (.35 if k > 9 else 0), .15, 0])
        elif q == 2 and s > 10: o.move_to([.3 + (k % 7) * .95, .75 - (k // 7) * .95, 0])
        elif q == 2 and s > 6: o.move_to([1.05 + (k % 5) * 1.07, .75 - (k // 5) * 1.05, 0])
        elif q == 2: o.move_to([1.6 + (k % 3) * 1.6, .55 - (k // 3) * 1.58, 0])
        else: o.move_to([1.3 + (k % 3) * 1.8, .6 - (k // 3) * 1.25, 0])
    def inscrit(self, r, s, dernier=False):
        """Échange dix contre un, écrit le chiffre, déplace la retenue, puis zoom arrière."""
        c = self.rg(r)[1]; u, d = s % 10, s // 10; gauche = [self.ex, *self.mat]
        if d and not dernier:
            c2 = self.rg(r + 1)[1]; dix = VGroup(*self.mat[:10]); rst = VGroup(*self.mat[10:]); cad = SurroundingRectangle(dix, color=ORF, stroke_width=6, buff=.1, corner_radius=.1).set_z_index(8); self.play(Create(cad), run_time=.6)
            gros = self.piece(r + 1).move_to(dix).set_z_index(8); self.play(FadeOut(cad), FadeOut(dix, scale=.6), FadeIn(gros), Flash(gros, color=ORF, flash_radius=1.2, line_length=.3), run_time=.8)
            e1 = T(f'1 {self.sg(r + 1)}', 30, c2).move_to([dix.get_x(), -1.35, 0]).set_z_index(7); e2 = T(f'{u} {self.sg(r)}' + ('s' if u > 1 else ''), 30, c).move_to([max(rst.get_x(), 5.3) if rst else 5.3, -1.35, 0]).set_z_index(7); self.play(FadeIn(e1), FadeIn(e2), run_time=.5)
            a, b = T('1', 70, c2).move_to([dix.get_x(), -2.5, 0]).set_z_index(9), T(str(u), 84, c).move_to([e2.get_x(), -2.5, 0]).set_z_index(9); self.play(ReplacementTransform(e1.copy(), a), ReplacementTransform(e2.copy(), b), run_time=.7); gauche = [self.ex, rst, gros, e1, e2]
        else:
            b = T(str(u), 84, c).move_to([3.2, -2.75, 0]).set_z_index(9); a = None; self.play(ReplacementTransform(self.ex[-1].copy(), b), run_time=.7)
            if d: h = T(str(d), 84, self.rg(r + 1)[1]).move_to([2.5, -2.75, 0]).set_z_index(9); self.play(FadeIn(h), run_time=.4); self.play(h.animate(path_arc=-.6).move_to([self.x(r + 1), YS, 0]), run_time=1); self.res[r + 1] = h; self.tous.append((r + 1, h))
        self.wait(.2); self.play(b.animate(path_arc=-.6).move_to([self.x(r), YS, 0]), run_time=1.2)
        if a is not None: self.play(a.animate(path_arc=.8).scale(46 / 70).move_to([self.x(r + 1), YR, 0]), run_time=1.3); a.fs = 46; self.ret[r + 1] = a; self.tous.append((r + 1, a))
        self.res[r] = b; self.tous.append((r, b)); self.loupe_ferme(r, gauche)
        if a is not None: self.play(Indicate(a, color=ORF, scale_factor=1.5), run_time=.7)
def fr(n): e, _, f = str(n).partition(','); return f'{int(e):,}'.replace(',', ' ') + (',' + f if f else '')
def dec(v, d): t = str(v).rjust(d + 1, '0'); f = t[len(t) - d:] if d else ''; return (t[:len(t) - d] if d else t) + (',' + f if f else '')
def etiq(t, y, c, x=2.9): return VGroup(RoundedRectangle(width=4.3, height=.85, corner_radius=.25, color=c, stroke_width=3, fill_color=WHITE, fill_opacity=1), T(t, 32, c)).move_to([x, y, 0])
class Deux(Posee):
    """Deux nombres l'un sous l'autre : placer, nommer, puis lire le résultat."""
    A, B = 347, 285; SIGNE = '+'; NOMS = ('terme 1', 'terme 2', 'somme'); VERIF = None
    def placer(self, nmax):
        A, B = str(self.A), str(self.B); self.D = max(len(t.partition(',')[2]) for t in (A, B)); D = self.D; self.larg(nmax); a, b = self.nombre(A, YA), self.nombre(B, YB); self.ret, self.res = {}, {}; n = self.n_ = max(len(a), len(b)); self.DS = self.DS if not D else 1.08 if n < 4 else .85; tg = self.tete(range(n))
        self.etape('pose'); src = [Tx((fr(A), ENCRE), s=70).move_to([2.6, YA, 0]), Tx((fr(B), ENCRE), s=70).move_to([2.6, YB, 0])]; vg = [self.virgule(y) for y in (YA, YB, YS)] if D else []
        self.play(FadeIn(src[0], shift=LEFT * .4), FadeIn(src[1], shift=LEFT * .4), run_time=.6); self.play(LaggedStart(*[FadeIn(t, shift=DOWN * .3) for t in tg], lag_ratio=.2), run_time=.9)
        for d, m, y, t in ((a, src[0], YA, A), (b, src[1], YB, B)):
            ch = [x for x in m[0] if x.height > .25 or not D]; vr = [k for k in sorted(d, reverse=True) if d[k].color.to_hex().upper() != '#B5ABA1']
            if D: self.play(FadeOut(m, shift=LEFT), FadeIn(vg[0 if y == YA else 1]), LaggedStart(*[FadeIn(d[k], shift=LEFT) for k in vr], lag_ratio=.3), run_time=1.5); z = [d[k] for k in d if k not in vr]; z and self.play(*[FadeIn(q, scale=1.8) for q in z], run_time=.6)
            else: self.play(LaggedStart(*[ReplacementTransform(ch[len(d) - 1 - k], d[k]) for k in sorted(d)], lag_ratio=.35), run_time=1.7)
        if D: cv = DashedVMobject(RoundedRectangle(width=.34, height=2.4, corner_radius=.1, color=ORF, stroke_width=4)).move_to([vg[0].get_x(), .5, 0]); self.play(FadeIn(cv), run_time=.5); self.wait(.4); self.play(FadeOut(cv), run_time=.4)
        g = VGroup(*[DashedVMobject(RoundedRectangle(width=self.PAS - .25, height=2.6, corner_radius=.2, color=self.rg(r)[1], stroke_width=4)).move_to([self.x(r), (YA + YB) / 2, 0]) for r in range(n)]); self.play(FadeIn(g), run_time=.6); self.wait(.4); self.play(FadeOut(g), run_time=.4); self.fin()
        self.etape('noms'); sg = T(self.SIGNE, self.S, ENCRE).move_to([self.x(n - 1) - self.DS, YB, 0]); tr = Line([self.x(n - 1) - self.DS - .3, YL, 0], [self.X0 + .75, YL, 0], color=ENCRE, stroke_width=7); self.play(FadeIn(sg, scale=1.8), run_time=.6); self.play(Create(tr), *[FadeIn(v) for v in vg[2:]], run_time=.6)
        N = self.NOMS; e = [etiq(N[0], YA, BRUN), etiq(N[1], YB, BRUN), etiq(N[2] + ' : ?', YS, JUSTE)]; fl = VGroup(*[Arrow([.65, y, 0], [self.X0 + .7, y, 0], color=co, stroke_width=5, buff=.05, max_tip_length_to_length_ratio=.15) for y, co in ((YA, BRUN), (YB, BRUN), (YS, JUSTE))])
        for m, f in zip(e, fl): self.play(FadeIn(m), GrowArrow(f), run_time=.7)
        self.fin(); self.et, self.fl, self.a, self.b = e, fl, a, b
        self.tous = [(r, m) for d in (a, b) for r, m in d.items()] + [(-1, sg), (-1, tr)] + [(-1, v) for v in vg] + [(r, tg[r]) for r in range(n)]
    def sans_noms(self): self.play(FadeOut(VGroup(*self.et, self.fl)), run_time=.4)
    def lire(self, R):
        """La colonne disparaît : on nomme et on lit le résultat ; puis on vérifie par l'opération inverse."""
        e, fl = self.et, self.fl; self.etape('somme'); cad = SurroundingRectangle(VGroup(*self.res.values()), color=JUSTE, stroke_width=6, buff=.18, corner_radius=.2); self.play(Create(cad), run_time=.7); e[2] = etiq(self.NOMS[2], YS, JUSTE); fl[2].put_start_and_end_on([.65, YS, 0], [self.X0 + 1, YS, 0])
        for m, f in zip(e, fl): self.play(FadeIn(m), GrowArrow(f), run_time=.6)
        if not self.VERIF: t = Tx((fr(self.A), BRUN), (self.SIGNE, ENCRE), (fr(self.B), BRUN), ('=', ENCRE), (fr(R), JUSTE), s=40, buff=.2); t.scale(min(1, 7 / t.width)); self.play(FadeIn(t.move_to([3.2, -3.1, 0]), scale=1.3), run_time=.7); self.wait(.8); self.fin(); return
        self.fin()
        self.etape('verif'); self.sans_noms(); s2, y2, z2, ph = self.VERIF                 # signe inverse, nombre, résultat, phrase
        ps = [T('Je vérifie', 36, BRUN).move_to([3.2, 3.1, 0]), T(fr(R), 64, JUSTE).move_to([3.2, 1.9, 0]), T(f'{s2} {fr(y2)}', 64, ENCRE).move_to([3.0, .7, 0]), T(fr(z2), 64, ENCRE).move_to([3.2, -.8, 0])]; l = Line([1.8, 0, 0], [4.6, 0, 0], color=ENCRE, stroke_width=6)
        self.play(FadeIn(ps[0])); self.play(TransformFromCopy(VGroup(*[self.res[r] for r in sorted(self.res, reverse=True)]), ps[1]), run_time=1); self.play(TransformFromCopy(VGroup(*[self.b[r] for r in sorted(self.b, reverse=True)]), ps[2]), run_time=1); self.play(Create(l), run_time=.4); self.play(FadeIn(ps[3], scale=1.4), run_time=.6)
        self.play(Create(SurroundingRectangle(VGroup(*self.a.values()), color=JUSTE, buff=.15, corner_radius=.2, stroke_width=5)), Create(SurroundingRectangle(ps[3], color=JUSTE, buff=.18, corner_radius=.2, stroke_width=5)), run_time=.8); self.play(FadeIn(T(ph, 27, JUSTE).move_to([3.1, -2.2, 0])), run_time=.5); self.fin()
class Addition(Deux):
    """Pour chaque rang : focalisation, calcul, inscription ; synthèse ; vérification."""
    def construct(self):
        d = max(len(str(t).partition(',')[2]) for t in (self.A, self.B)); self.D = d; va, vb = self.val(self.A), self.val(self.B); S = sum(k * 10 ** i for v in (va, vb) for i, k in v.items()); self.placer(max(len(str(S)), len(va), len(vb))); a, b, n = self.a, self.b, self.n_; c = 0
        for r in range(n):
            v = [w[r] for w in (va, vb) if r in w]; self.etape('zoom', r)
            if not r: self.sans_noms()
            self.loupe_ouvre(r, [x[r] for x in (a, b) if r in x] + ([self.ret[r]] if c else [])); self.fin()
            self.etape('calcul', r); v += [1] if c else []; v += [0] if len(v) == 1 else []; s = sum(v); self.calcule(r, v, s); self.fin(); self.etape('ecrit', r); self.inscrit(r, s, r == n - 1); c = s // 10; self.fin()
        self.lire(dec(S, d))
class Soustraction(Deux):
    """Rang par rang : peut-on enlever ? sinon échange avec la colonne de gauche ; matériel barré ; différence."""
    A, B, SIGNE, NOMS = 342, 158, '−', ('diminuende', 'diminuteur', 'différence')
    def haut(self, r): return self.ret.get(r) or self.a[r]
    def nouveau(self, r, v, depuis=None):
        """Le chiffre du haut change : il est barré, la nouvelle valeur s'écrit au-dessus."""
        m = T(str(v), 46, self.rg(r)[1]).move_to([self.x(r), YR, 0]); m.fs = 46
        if r in self.ret: self.tous = [t for t in self.tous if t[1] is not self.ret[r]]; self.play(FadeOut(self.ret[r], scale=.5), FadeIn(m, scale=1.8), run_time=.7)
        else: q = self.a[r]; l = Line([q.get_x() - .32, q.get_y() - .42, 0], [q.get_x() + .32, q.get_y() + .42, 0], color=ENCRE, stroke_width=6); self.tous.append((r, l)); self.play(Create(l), run_time=.4); self.play(FadeIn(m, shift=UP * .4), run_time=.6)
        self.ret[r] = m; self.tous.append((r, m))
    def echange(self, r, V):
        k = r + 1
        while V[k] == 0: k += 1
        for j in range(k, r, -1):
            c, c2 = self.rg(j)[1], self.rg(j - 1)[1]; un = self.piece(j).move_to([1.2, .3, 0]); q = self.kind(j - 1); self.play(FadeIn(un, shift=RIGHT * .5), run_time=.5); V[j] -= 1; self.nouveau(j, V[j])
            dix = VGroup(*[self.piece(j - 1, 10) for _ in range(10)]); dix.arrange(RIGHT, buff=.12) if q == 1 else dix.arrange_in_grid(2, 5, buff=.12); dix.move_to([4.7, .3, 0]); dix.scale(min(1, 4.2 / dix.width)); fl = Arrow([2.05, .3, 0], [2.75, .3, 0], color=ORF, stroke_width=7, buff=0)
            t = Tx((f'1 {self.sg(j)}', c), ('=', ENCRE), (f'10 {self.sg(j - 1)}s', c2), s=34, buff=.2).move_to([3.4, -1.7, 0]); self.play(GrowArrow(fl), LaggedStart(*[TransformFromCopy(un, p) for p in dix], lag_ratio=.08), run_time=1.2); self.play(FadeIn(t), run_time=.4); V[j - 1] += 10; self.nouveau(j - 1, V[j - 1]); self.wait(.4); self.play(FadeOut(VGroup(un, dix, fl, t)), run_time=.4)
    def enleve(self, r, a, b):
        """a − b avec le matériel : on barre ce que l'on enlève."""
        c = self.rg(r)[1]; mor = [(str(a), c), ('−', ENCRE), (str(b), c), ('=', ENCRE), (str(a - b), JUSTE)]; ex = Tx(*mor, s=62, buff=.26).move_to([3.2, 2.05, 0]).set_z_index(7); g = self.gros
        self.play(ReplacementTransform(g[0], ex[0]), *([ReplacementTransform(g[1], ex[2])] if len(g) > 1 else [FadeIn(ex[2])]), FadeIn(ex[1]), FadeIn(ex[3]), run_time=1); P = [self.piece(r, a) for _ in range(a)]
        for k, o in enumerate(P): self.place(o, r, k, a); o.set_z_index(7)
        if P: self.play(LaggedStart(*[FadeIn(o, scale=.4) for o in P], lag_ratio=.08), run_time=.9)
        X = [VGroup(Line(o.get_corner(DL), o.get_corner(UR), color=ENCRE, stroke_width=4)).set_z_index(8) for o in P[a - b:]]
        if X: self.play(LaggedStart(*[AnimationGroup(Create(x), o.animate.set_opacity(.25)) for x, o in zip(X, P[a - b:])], lag_ratio=.12), run_time=.5 + .1 * b)
        if a - b: self.play(*[Indicate(o, color=JUSTE, scale_factor=1.12) for o in P[:a - b]], run_time=.7)
        self.play(FadeIn(ex[4], scale=1.8), run_time=.6); q = T(str(a - b), 84, c).move_to([3.2, -2.75, 0]).set_z_index(9); self.play(ReplacementTransform(ex[4].copy(), q), run_time=.6); self.play(q.animate(path_arc=-.6).move_to([self.x(r), YS, 0]), run_time=1.1); self.res[r] = q; self.tous.append((r, q)); self.loupe_ferme(r, [ex, *P, *X])
    def construct(self):
        d = max(len(str(t).partition(',')[2]) for t in (self.A, self.B)); self.D = d; V, W = self.val(self.A), self.val(self.B); tot = lambda v: sum(k * 10 ** i for i, k in v.items()); R = tot(V) - tot(W); der = max(len(str(R)) - 1, d); self.placer(max(len(V), len(W))); n = self.n_
        for r in range(n):
            b = W.get(r, 0); seul = V[r] >= b and r <= der and self.DEB is None; seul or self.etape('zoom', r)
            if not r and not seul: self.sans_noms()
            if r > der: t = T('Il ne reste rien :', 34, ENCRE, False).move_to([3.2, .9, 0]); t2 = T('je n\'écris pas ce zéro.', 34, ENCRE, False).move_to([3.2, .2, 0]); self.play(Indicate(self.haut(r), color=ORF, scale_factor=1.6), FadeIn(t), FadeIn(t2), run_time=.9); self.wait(.7); self.play(FadeOut(t), FadeOut(t2), run_time=.4); self.fin(); continue
            if V[r] < b:
                c = self.rg(r)[1]; t = Tx((str(V[r]), c), ('−', ENCRE), (str(b), c), s=72).move_to([3.2, 2.4, 0]); t2 = T('Impossible : je fais un échange.', 32, FAUX).move_to([3.2, -2.7, 0]); cd = RoundedRectangle(width=1.35, height=3.2, corner_radius=.25, color=c, stroke_width=6).move_to([self.x(r), .65, 0]); self.play(Create(cd), FadeIn(t), run_time=.7); self.play(FadeIn(t2), run_time=.5); self.wait(.5); self.fin(); self.etape('echange', r); self.echange(r, V); self.play(FadeOut(VGroup(t, t2, cd)), run_time=.4); self.fin()
            self.etape('calcul', r); not r and seul and self.sans_noms(); self.loupe_ouvre(r, [self.haut(r)] + ([self.b[r]] if r in self.b else [])); self.enleve(r, V[r], b); self.fin()
        self.lire(dec(R, d))
class Mult(Deux):
    """Par un chiffre : à chaque rang, un rectangle de carreaux, puis la retenue s'ajoute."""
    A, B, SIGNE, NOMS = 125, 6, '×', ('facteur 1', 'facteur 2', 'produit')
    def construct(self):
        A, b = str(self.A), int(self.B); R = int(A) * b; self.placer(len(str(R))); self.tous = [t for t in self.tous if t[1] is not self.b[0]]; c = 0; n = len(A)
        for r in range(n):
            co = self.rg(r)[1]; v = int(A[::-1][r]); s = v * b + c; self.etape('zoom', r)
            if not r: self.sans_noms()
            m = self.b[0].copy(); self.loupe_ouvre(r, [m, self.a[r]] + ([self.ret[r]] if c else [])); ex = Tx((str(b), ENCRE), ('×', ENCRE), (str(v), co), ('=', ENCRE), (str(v * b), JUSTE if not c else co), s=62, buff=.26).move_to([3.2, 2.05, 0]).set_z_index(7); g = self.gros
            self.play(ReplacementTransform(g[0], ex[0]), ReplacementTransform(g[1], ex[2]), FadeIn(ex[1]), FadeIn(ex[3]), *[k.animate.scale(.7).move_to([5.6, .3, 0]) for k in g[2:3]], *[FadeOut(k) for k in g[3:]], run_time=1); G = VGroup()
            pas = .3 if b > 6 else .36
            for i in range(b): L = VGroup(*[Square(pas - .05, color=co, stroke_width=1.6, fill_color=PALE[co], fill_opacity=1).move_to([1.6 + j * .36, 1.1 - i * pas, 0]) for j in range(v)]).set_z_index(7); G.add(L)
            if v: self.play(LaggedStart(*[FadeIn(L, shift=DOWN * .15) for L in G], lag_ratio=.25), run_time=1.3)
            self.play(FadeIn(ex[4], scale=1.6), run_time=.5); t = [ex, G]; res = ex[4]
            if c: e2 = Tx((str(v * b), co), ('+', ENCRE), (str(c), co), ('=', ENCRE), (str(s), JUSTE), s=54, buff=.22).move_to([3.2, -1.95, 0]).set_z_index(7); self.play(TransformFromCopy(ex[4], e2[0]), FadeIn(e2[1]), ReplacementTransform(g[2], e2[2]), FadeIn(e2[3]), run_time=.9); self.play(FadeIn(e2[4], scale=1.6), run_time=.5); t.append(e2); res = e2[4]
            self.fin(); self.etape('ecrit', r); u, q = s % 10, s // 10; y = -2.95
            if q: c2 = self.rg(r + 1)[1]; ph = Tx((f'{s} {self.rg(r)[0]}', co), ('=', ENCRE), (f'{q} {self.rg(r + 1)[0] if q > 1 and r < 2 else self.sg(r + 1)}', c2), ('et', ENCRE), (f'{u} {self.sg(r)}' + ('s' if u > 1 else ''), co), s=27, buff=.16).set_z_index(7); ph.scale(min(1, 7 / ph.width)); ph.move_to([3.2, y, 0]); self.play(FadeIn(ph), run_time=.5); self.wait(.4); t.append(ph)
            z = T(str(u), 84, co).move_to(res).set_z_index(9); self.play(ReplacementTransform(res.copy(), z), run_time=.4); self.play(z.animate(path_arc=-.6).move_to([self.x(r), YS, 0]), run_time=1.1); self.res[r] = z; self.tous.append((r, z))
            if q and r < n - 1: k = T(str(q), 46, c2).move_to(res).set_z_index(9); k.fs = 46; self.play(k.animate(path_arc=.8).move_to([self.x(r + 1), YR, 0]), run_time=1.1); self.ret[r + 1] = k; self.tous.append((r + 1, k))
            elif q: k = T(str(q), 84, c2).move_to(res).set_z_index(9); self.play(k.animate(path_arc=-.6).move_to([self.x(r + 1), YS, 0]), run_time=1.1); self.res[r + 1] = k; self.tous.append((r + 1, k))
            self.loupe_ferme(r, t); c = q; self.fin()
        self.lire(str(R))
class Mult2(Posee):
    """Par deux chiffres : une ligne pour les unités, une ligne pour les dizaines, puis l'addition."""
    A, B, S = 32, 24, 62; Y = [2.45, 1.45, .1, -.95, -2.6]
    def panneau(self, titre, c):
        p = VGroup(RoundedRectangle(width=7.5, height=5.9, corner_radius=.35, color=c, stroke_width=6, fill_color=WHITE, fill_opacity=1), VGroup(RoundedRectangle(width=6.6, height=.8, corner_radius=.22, stroke_width=0, fill_color=c, fill_opacity=1), T(titre, 32, WHITE)).move_to([0, 2.35, 0])).move_to([3.25, .1, 0]); return p
    def ligne(self, b, dec_, y, c):
        """b × chaque chiffre de A ; les chiffres tombent sur la ligne y, décalés de dec_ colonnes."""
        A = str(self.A); q = 0; L = {}
        for i, ch in enumerate(reversed(A)):
            v = int(ch); s = v * b + q; k = i + dec_; cv = self.rg(i)[1]; cd = SurroundingRectangle(self.a[i], color=ORF, buff=.1, corner_radius=.12, stroke_width=6); self.play(Create(cd), run_time=.4)
            ex = Tx((str(b), c), ('×', ENCRE), (str(v), cv), ('=', ENCRE), (str(v * b), JUSTE if not q else ENCRE), s=66, buff=.26).move_to([3.25, 1.0, 0]); self.play(TransformFromCopy(self.b[0 if not dec_ else 1], ex[0]), TransformFromCopy(self.a[i], ex[2]), FadeIn(ex[1]), FadeIn(ex[3]), run_time=.8); self.play(FadeIn(ex[4], scale=1.5), run_time=.4); g = [cd, ex]; res = ex[4]
            if q: e2 = Tx((str(v * b), ENCRE), ('+', ENCRE), (str(q), ORF), ('=', ENCRE), (str(s), JUSTE), s=56, buff=.24).move_to([3.25, -.25, 0]); self.play(FadeIn(VGroup(*e2[:2], e2[3])), ReplacementTransform(self.rt, e2[2]), run_time=.6); self.play(FadeIn(e2[4], scale=1.5), run_time=.4); g.append(e2); res = e2[4]
            u, q = s % 10, s // 10; fin = i == len(A) - 1; t = T(f'J\'écris {s}.' if fin or not q else f'J\'écris {u}, je retiens {q}.', 32, BRUN).move_to([3.25, -1.45, 0]); self.play(FadeIn(t), run_time=.3); g.append(t)
            for kk, w in enumerate([str(u)] + ([str(q)] if fin and q else [])): z = T(w, self.S, self.rg(k + kk)[1]).move_to(res); self.play(z.animate(path_arc=-.5).move_to([self.x(k + kk), y, 0]), run_time=.8); L[k + kk] = z
            if q and not fin: self.rt = T(str(q), 40, ORF).move_to(res); self.play(self.rt.animate.move_to([6.35, -2.3, 0]), run_time=.6); lb = T('retenue', 22, ORF, False).next_to(self.rt, LEFT, buff=.2); self.add(lb); g.append(lb)
            self.play(*[FadeOut(m) for m in g], run_time=.4)
        return L
    def construct(self):
        A, B = str(self.A), str(self.B); u, z = int(B[1]), int(B[0]); P1, P2 = int(A) * u, int(A) * z * 10; R = P1 + P2; n = max(3, len(str(R))); self.larg(n); Y = self.Y
        self.a = {i: T(c, self.S, self.rg(i)[1]).move_to([self.x(i), Y[0], 0]) for i, c in enumerate(reversed(A))}; self.b = {i: T(c, self.S, self.rg(i)[1]).move_to([self.x(i), Y[1], 0]) for i, c in enumerate(reversed(B))}; tg = self.tete(range(n)); gx = self.x(n - 1) - self.DS * (.9 if n > 3 else 1)
        self.etape('pose'); self.play(LaggedStart(*[FadeIn(t, shift=DOWN * .3) for t in tg], lag_ratio=.2), run_time=.9)
        for d in (self.a, self.b): self.play(LaggedStart(*[FadeIn(d[k], shift=LEFT) for k in sorted(d, reverse=True)], lag_ratio=.3), run_time=1.1)
        self.fin(); self.etape('noms'); sg = T('×', self.S, ENCRE).move_to([self.x(max(len(A), 2) - 1) - self.PAS * .8, Y[1], 0]); l1 = Line([gx - .2, .8, 0], [self.X0 + .7, .8, 0], color=ENCRE, stroke_width=6); self.play(FadeIn(sg, scale=1.6), Create(l1), run_time=.7)
        et = [etiq('facteur 1', Y[0], BRUN), etiq('facteur 2', Y[1], BRUN), etiq('produit : ?', Y[4], JUSTE)]; [self.play(FadeIn(e, shift=LEFT * .3), run_time=.5) for e in et]
        dc = Tx((B, ENCRE), ('=', ENCRE), (str(z * 10), DI), ('+', ENCRE), (str(u), UN), s=54).move_to([2.9, -.5, 0]); self.play(FadeIn(dc), run_time=.6); self.wait(.6); self.fin(); self.rt = None
        self.etape('zoom', 0); self.play(FadeOut(VGroup(*et, dc)), run_time=.4); p = self.panneau(f'{fr(A)} × {u} : les unités', UN); cd = SurroundingRectangle(self.b[0], color=UN, buff=.12, corner_radius=.15, stroke_width=6); self.play(Create(cd), run_time=.4); self.play(TransformFromCopy(cd, p[0]), FadeIn(p[1]), self.b[1].animate.set_opacity(.25), run_time=.8); L1 = self.ligne(u, 0, Y[2], UN); t = Tx((fr(A), BRUN), ('×', ENCRE), (str(u), UN), ('=', ENCRE), (fr(P1), JUSTE), s=54).move_to([3.25, .3, 0]); self.play(FadeIn(t), run_time=.5); self.wait(.6); self.play(FadeOut(VGroup(p, t, cd)), self.b[1].animate.set_opacity(1), run_time=.5); self.fin()
        self.etape('zoom', 1); p = self.panneau(f'{fr(A)} × {z * 10} : les dizaines', DI); cd = SurroundingRectangle(self.b[1], color=DI, buff=.12, corner_radius=.15, stroke_width=6); self.play(Create(cd), run_time=.4); self.play(TransformFromCopy(cd, p[0]), FadeIn(p[1]), self.b[0].animate.set_opacity(.25), run_time=.8)
        t = VGroup(Tx((str(z), DI), ('dizaines' if z > 1 else 'dizaine', DI), ('=', ENCRE), (str(z * 10), DI), s=50), T('J\'écris 0 aux unités.', 36, BRUN)).arrange(DOWN, buff=.5).move_to([3.25, .4, 0]); self.play(FadeIn(t), run_time=.6); L2 = {0: T('0', self.S, UN).move_to([self.x(0), Y[3], 0])}; self.play(FadeIn(L2[0], scale=2), run_time=.6); self.wait(.4); self.play(FadeOut(t), run_time=.3); self.fin(); self.etape('dizaines'); L2.update(self.ligne(z, 1, Y[3], DI)); t = Tx((fr(A), BRUN), ('×', ENCRE), (str(z * 10), DI), ('=', ENCRE), (fr(P2), JUSTE), s=54).move_to([3.25, .3, 0]); self.play(FadeIn(t), run_time=.5); self.wait(.6); self.play(FadeOut(VGroup(p, t, cd)), self.b[0].animate.set_opacity(1), run_time=.5); self.fin()
        self.etape('zoom', 2); pl = T('+', self.S, ENCRE).move_to([gx, Y[3], 0]); l2 = Line([gx - .2, -1.65, 0], [self.X0 + .7, -1.65, 0], color=ENCRE, stroke_width=6); p = self.panneau('J\'additionne les deux lignes', JUSTE); self.play(FadeIn(pl), Create(l2), FadeIn(p), *[m.animate.set_opacity(.25) for m in [*self.a.values(), *self.b.values(), sg]], run_time=.8); q = 0; self.res = {}
        for k in range(len(str(R))):
            v = [int(L[k].text) for L in (L1, L2) if k in L]; c = self.rg(k)[1]; mm = [L[k] for L in (L1, L2) if k in L]; s = sum(v) + q
            if not mm: break
            cd = SurroundingRectangle(VGroup(*mm), color=c, buff=.12, corner_radius=.15, stroke_width=6); w = [str(x) for x in v] + ([str(q)] if q else []); mo = []
            for i, x in enumerate(w): mo += ([('+', ENCRE)] if i else []) + [(x, ORF if q and i == len(w) - 1 else c)]
            ex = Tx(*mo, ('=', ENCRE), (str(s), JUSTE), s=62, buff=.26).move_to([3.25, .6, 0]); u_, q = s % 10, s // 10; d_ = k + 1 not in L1 and k + 1 not in L2; t = T(f'J\'écris {s}.' if d_ or not q else f'J\'écris {u_}, je retiens {q}.', 32, BRUN).move_to([3.25, -.9, 0]); nm = T(self.rg(k)[0], 34, c).move_to([3.25, 1.75, 0]); self.play(Create(cd), FadeIn(nm), FadeIn(ex[:-1]), run_time=.6); self.play(FadeIn(ex[-1], scale=1.5), FadeIn(t), run_time=.5)
            for kk, x in enumerate([str(u_)] + ([str(q)] if d_ and q else [])): m = T(x, self.S, self.rg(k + kk)[1]).move_to(ex[-1]); self.play(m.animate(path_arc=-.5).move_to([self.x(k + kk), Y[4], 0]), run_time=.7); self.res[k + kk] = m
            self.play(FadeOut(VGroup(cd, ex, t, nm)), run_time=.3)
        self.play(FadeOut(p), *[m.animate.set_opacity(1) for m in [*self.a.values(), *self.b.values(), sg]], run_time=.5); self.fin()
        self.etape('somme'); et = [etiq('facteur 1', Y[0], BRUN), etiq('facteur 2', Y[1], BRUN), etiq(f'× {u}', Y[2], UN), etiq(f'× {z * 10}', Y[3], DI), etiq('produit', Y[4], JUSTE)]; self.play(Create(SurroundingRectangle(VGroup(*self.res.values()), color=JUSTE, stroke_width=6, buff=.15, corner_radius=.2)), run_time=.7); [self.play(FadeIn(e, shift=LEFT * .3), run_time=.4) for e in et]
        self.play(FadeIn(Tx((fr(A), BRUN), ('×', ENCRE), (B, BRUN), ('=', ENCRE), (fr(R), JUSTE), s=38, buff=.2).move_to([3.0, -3.55, 0]), scale=1.3), run_time=.7); self.wait(.8); self.fin()
class Division(Posee):
    """Potence : pour chaque chiffre du quotient, on cherche combien de fois, on multiplie, on soustrait, on abaisse."""
    A, B, S = 96, 4, 60; U = .82; H = .86
    def X(self, i): return -6.3 + i * self.U
    def construct(self):
        A, b = str(self.A), int(self.B); n = len(A); y0 = 3.2; col = lambda i: RG[n - 1 - i][1]; dv = [T(c, self.S, col(i)).move_to([self.X(i), y0, 0]) for i, c in enumerate(A)]; bx = self.X(n - 1) + .62; q0 = bx + .55; ds = T(str(b), self.S, ENCRE).move_to([q0, y0, 0]); lg = 2 * n * self.H + .4
        vt = Line([bx, y0 + .45, 0], [bx, y0 - lg, 0], color=BRUN, stroke_width=6); hz = Line([bx, y0 - .48, 0], [bx + 2.6, y0 - .48, 0], color=BRUN, stroke_width=6); Q0, R0 = divmod(int(A), b)
        self.etape('pose'); s0 = Tx((fr(A), BRUN), ('÷', ENCRE), (str(b), BRUN), s=70).move_to([3.4, 2, 0]); self.play(FadeIn(s0), run_time=.6); self.play(LaggedStart(*[FadeIn(m, shift=LEFT) for m in dv], lag_ratio=.3), run_time=1); self.play(Create(vt), Create(hz), run_time=.8); self.play(FadeIn(ds, shift=LEFT), run_time=.6); self.play(FadeOut(s0), run_time=.3); self.fin()
        self.etape('noms'); def_ = [('dividende : ce que je partage', BRUN, 3.2), ('diviseur : le nombre de parts', BRUN, 2.1), ('quotient : une part', JUSTE, 1.0), ('reste : ce qui n\'est pas partagé', ORF, -.1)]; E = [VGroup(RoundedRectangle(width=6.3, height=.85, corner_radius=.25, color=c, stroke_width=3, fill_color=WHITE, fill_opacity=1), T(t, 27, c if c != ORF else '#8A6A00')).move_to([3.75, y, 0]) for t, c, y in def_]
        for e, m in zip(E, (VGroup(*dv), ds, None, None)): self.play(FadeIn(e, shift=LEFT * .3), *([Indicate(m, color=ORF, scale_factor=1.3)] if m else []), run_time=.8)
        self.wait(.4); self.fin(); tout = [*dv, ds, vt, hz]; r = 0; i = 0; k_ = 0
        while i < n - 1 and int(A[:i + 1]) < b: i += 1
        r = int(A[:i]) if i else 0; act = VGroup(*dv[:i + 1]); prem = True; y = y0; self.res = []
        while i < n:
            v = r * 10 + int(A[i]); q = v // b; p = q * b; r2 = v - p; c = col(i); self.etape('zoom', k_)
            if prem: self.play(FadeOut(VGroup(*E)), run_time=.4)
            else: ab = dv[i].copy(); fl = DashedLine([self.X(i), y0 - .5, 0], [self.X(i), y + .45, 0], color=ORF, stroke_width=4); self.play(Create(fl), run_time=.4); self.play(ab.animate.move_to([self.X(i), y, 0]), run_time=.9); self.play(FadeOut(fl), run_time=.3); act = VGroup(*act, ab); tout.append(ab)
            cd = SurroundingRectangle(act, color=c, buff=.12, corner_radius=.15, stroke_width=6); aut = [m for m in tout if m not in list(act) and m is not ds]; self.play(Create(cd), *[m.animate.set_opacity(.25) for m in aut], run_time=.6)
            lp = RoundedRectangle(width=7.2, height=7.3, corner_radius=.35, color=c, stroke_width=6, fill_color=WHITE, fill_opacity=1).move_to([3.4, 0, 0]); self.play(TransformFromCopy(cd, lp), run_time=1); qu = Tx(('Dans', ENCRE), (str(v), c), (', combien de fois', ENCRE), (str(b), BRUN), ('?', ENCRE), s=34, buff=.16).move_to([3.4, 3.05, 0]); self.play(FadeIn(qu), run_time=.5); self.wait(.3); G = VGroup(); ta = min(.62, 3.5 / (q + (1 if r2 else 0) or 1), 3.7 / b); pt_ = 20 + 14 * (ta > .5) + 6 * (ta > .42)
            for j in range(q + (1 if r2 else 0)):
                m = b if j < q else r2; f = PALE[c] if j < q else OR; L = VGroup(*[Square(ta - .07, color=c if j < q else ORF, stroke_width=1.8, fill_color=f, fill_opacity=1).move_to([2.15 + (x + .5) * ta, 2.35 - (j + .5) * ta, 0]) for x in range(m)]); et = T(f'{(j + 1) * b}' if j < q else f'reste {r2}', pt_ - 2, JUSTE if j < q else '#8A6A00').next_to(L, RIGHT, buff=.25); L.add(et); L.add(T(f'{j + 1} fois', pt_ - 4, GRIS, False).move_to([1.2, 2.35 - (j + .5) * ta, 0])) if j < q else 0; G.add(L)
            if len(G): self.play(LaggedStart(*[FadeIn(L, shift=RIGHT * .3) for L in G], lag_ratio=.5), run_time=.6 + .28 * len(G))
            else: G = VGroup(Tx((str(v), c), ('<', ENCRE), (str(b), BRUN), s=64)).move_to([3.4, 1, 0]); self.play(FadeIn(G), run_time=.5)
            e1 = Tx((f'{q} fois', JUSTE), s=48).move_to([3.4, -1.75, 0]); self.play(FadeIn(e1, scale=1.5), run_time=.5); mq = T(str(q), self.S, c).move_to(e1); self.play(mq.animate(path_arc=.5).move_to([q0 + k_ * .72, y0 - 1.02, 0]), run_time=1); self.res.append(mq); tout.append(mq); self.fin()
            self.etape('ecrit', k_); e2 = Tx((str(b), BRUN), ('×', ENCRE), (str(q), c), ('=', ENCRE), (str(p), ENCRE), s=44, buff=.2).move_to([3.4, -2.5, 0]); self.play(FadeIn(e2), run_time=.5); y -= self.H; sp = str(p); mp = VGroup(*[T(w, self.S - 4, ENCRE).move_to([self.X(i - len(sp) + 1 + x), y, 0]) for x, w in enumerate(sp)]); ms = T('−', 40, GRIS).move_to([self.X(i - len(sp) + 1) - .55, y + .1, 0]); self.play(TransformFromCopy(e2[4], mp), FadeIn(ms), run_time=.9)
            e3 = Tx((str(v), c), ('−', ENCRE), (str(p), ENCRE), ('=', ENCRE), (str(r2), JUSTE), s=44, buff=.2).move_to([3.4, -3.15, 0]); br = Line([self.X(i - len(sp) + 1) - .35, y - .42, 0], [self.X(i) + .35, y - .42, 0], color=GRIS, stroke_width=4); self.play(FadeIn(e3), Create(br), run_time=.6); y -= self.H; sr = str(r2); mr = VGroup(*[T(w, self.S, JUSTE if i == n - 1 else c).move_to([self.X(i - len(sr) + 1 + x), y, 0]) for x, w in enumerate(sr)]); self.play(TransformFromCopy(e3[4], mr), run_time=.9)
            tout += [*mp, ms, br, *mr]; self.play(FadeOut(VGroup(lp, qu, G, e1, e2, e3, cd)), *[m.animate.set_opacity(1) for m in aut], run_time=.6); act = mr; r = r2; i += 1; k_ += 1; prem = False; self.fin()
        self.etape('somme'); lab = [('dividende', BRUN, 3.2, None), ('diviseur', BRUN, 2.3, None), (f'quotient : {fr(Q0)}', JUSTE, 1.4, None), (f'reste : {R0}', '#8A6A00', .5, None)]; E = [VGroup(RoundedRectangle(width=4.6, height=.78, corner_radius=.25, color=c, stroke_width=3, fill_color=WHITE, fill_opacity=1), T(t, 30, c)).move_to([4, y_, 0]) for t, c, y_, _ in lab]; ci = [VGroup(*dv), ds, VGroup(*self.res), act]
        for e, m in zip(E, ci): self.play(FadeIn(e, shift=LEFT * .3), Create(SurroundingRectangle(m, color=e[0].get_color(), buff=.1, corner_radius=.12, stroke_width=5)), run_time=.7)
        f = Tx((fr(A), BRUN), ('=', ENCRE), (f'{b} × {fr(Q0)}', JUSTE), *([('+', ENCRE), (str(R0), '#8A6A00')] if R0 else []), s=46, buff=.22).move_to([3.7, -.9, 0]); self.play(FadeIn(f, scale=1.3), run_time=.7); self.play(FadeIn(T(f'{R0} < {b} : le reste est plus petit.' if R0 else 'Il ne reste rien.', 30, ENCRE, False).move_to([3.7, -1.8, 0])), run_time=.5); self.wait(.8); self.fin()
class P01(Addition): A, B, VERIF = 347, 285, ('−', 285, 347, 'C\'est juste : je retrouve le terme 1.')
class P02(Soustraction): A, B, VERIF = 342, 158, ('+', 158, 342, 'C\'est juste : je retrouve le diminuende.')
class P04(Mult): A, B, VERIF = 125, 6, ('÷', 6, 125, 'C\'est juste : je retrouve le facteur 1.')
class P12(Addition): A, B, VERIF = '12,50', '3,75', ('−', '3,75', '12,50', 'C\'est juste : je retrouve le terme 1.'); DEB = {'pose', 'noms', 'zoom', 'somme', 'verif'}
class P05(Mult2): A, B = 32, 24
class P06(Division): A, B = 23, 4
class P07(Division): A, B = 96, 4
# corrections d'exercices : corr.json = {nom: [opération, a, b, mode]} ; mode « rangs » : un clip par rang ; « vite » : le même, plus rapide ; « seul » : un clip
import json, os
DEBUTS = {'rangs': {'pose', 'zoom', 'somme'}, 'vite': {'pose', 'zoom', 'somme'}, 'seul': {'pose'}}
for nom, (op, a_, b_, mode) in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'corr.json'))).items():
    if op == '×' and len(a_) < len(b_): a_, b_ = b_, a_
    globals()[nom] = type(nom, ({'+': Addition, '−': Soustraction, '×': Mult if len(b_) == 1 else Mult2, '÷': Division}[op],), dict(A=a_, B=b_, DEB=DEBUTS[mode], V={'rangs': .8, 'vite': .62, 'seul': .55}[mode], __module__=__name__))
