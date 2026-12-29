from base_ma import *
XC, XD, XU = -4.35, .75, 4.75
def colonnes(s):
    s.entetes(['centaines', 'dizaines', 'unités'], [XC, XD, XU], [CE, DI, UN], ws=[5.2, 3.6, 3.4]); s.add(*[DashedLine([x, 3.9, 0], [x, -3.9, 0], color='#D9CBBD', stroke_width=2) for x in (-1.4, 2.85)])
def chiffre(v, x, c, y=-3.2, s=80): return T(v, s, c).move_to([x, y, 0])

class S01(Base):
    """347 + 285 : dix unités deviennent une dizaine, dix dizaines deviennent une centaine."""
    def construct(self):
        colonnes(self); y1, y2 = 1.75, -.95; px, dx, x0 = 2.0, .36, XD - 1.62; pl = lambda k: plaque().scale(.62)
        a = [pose([pl(0) for _ in range(3)], XC - 1.65, y1 + .1, 3, 1.62, 0), pose([barre() for _ in range(4)], x0, y1, 10, dx, 0), pose([unite() for _ in range(7)], XU - .7, y1 + .5, 5, .36, .42)]
        b = [pose([pl(0) for _ in range(2)], XC - 1.65, y2 - .1, 3, 1.62, 0), pose([barre() for _ in range(8)], x0, y2, 10, dx, 0), pose([unite() for _ in range(5)], XU - .7, y2 + .5, 5, .36, .42)]
        self.clic()
        for l in (a, b):
            for g in l: self.play(LaggedStart(*[FadeIn(o, shift=DOWN * .5) for o in g], lag_ratio=.12), run_time=.8)
        self.fin(); self.clic()
        un = a[2] + b[2]; self.play(*[o.animate.move_to([XU - .9 + (i % 5) * .45, .9 - (i // 5) * .45, 0]) for i, o in enumerate(un)], run_time=1.4)
        n = T('12', 60, UN).move_to([XU, 1.9, 0]); self.play(FadeIn(n, scale=1.5)); dix = un[:10]; c = SurroundingRectangle(VGroup(*dix), color=ORF, stroke_width=6, buff=.12, corner_radius=.1); self.play(Create(c)); self.fin(); self.clic()
        self.play(FadeOut(c), *[o.animate.move_to([XU - 1.1, 1.75 - i * U, 0]) for i, o in enumerate(dix)], run_time=1.3); br = barre().move_to(VGroup(*dix)); self.play(FadeOut(VGroup(*dix)), FadeIn(br), Flash(br, color=ORF, flash_radius=1.4, line_length=.4), run_time=.7)
        self.play(br.animate(path_arc=-1).move_to([x0 + 4 * dx, y1, 0]), Transform(n, T('2', 60, UN).move_to([XU, 1.9, 0])), run_time=1.5); self.play(Indicate(br, color=ORF, scale_factor=1.15)); self.fin(); self.clic()
        bs = a[1] + [br] + b[1]; m = T('13', 60, DI).move_to([XD + 1.5, y1 + .1, 0]); self.play(*[o.animate.move_to([x0 + (i % 10) * dx, (y2 if i < 10 else y1), 0]) for i, o in enumerate(bs)], run_time=1.5); self.play(FadeIn(m, scale=1.5)); d2 = bs[:10]; c = SurroundingRectangle(VGroup(*d2), color=ORF, stroke_width=6, buff=.1, corner_radius=.1); self.play(Create(c)); self.play(FadeOut(c), *[o.animate.move_to([XD - 5 * U + (i + .5) * U, y2, 0]) for i, o in enumerate(d2)], run_time=1)
        np = plaque().move_to([XD, y2, 0]); self.play(FadeOut(VGroup(*d2)), FadeIn(np), Flash(np, color=ORF, flash_radius=1.7, line_length=.4), run_time=.7); self.play(np.animate(path_arc=-.7).scale(.62).move_to([XC - 1.65 + 2 * 1.62, y2 - .1, 0]), Transform(m, T('3', 60, DI).move_to([XD + 1.5, y1 + .1, 0])), run_time=1.5); self.play(Indicate(np, color=ORF, scale_factor=1.12)); self.fin(); self.clic()
        r = [chiffre(2, XU, UN), chiffre(3, XD, DI), chiffre(6, XC, CE)]; self.play(ReplacementTransform(n, r[0]), ReplacementTransform(m, r[1])); self.play(LaggedStart(*[Indicate(o, color=ORF, scale_factor=1.08) for o in a[0] + b[0] + [np]], lag_ratio=.25), run_time=1.8); self.play(FadeIn(r[2], scale=1.6), run_time=.5)
        self.fin()

class S02(Base):
    """342 − 158 : j'échange une dizaine contre dix unités."""
    def construct(self):
        colonnes(self); y = 1.9; C = [plaque() for _ in range(3)]; pose(C, XC - 1.3, y, 2, 2.6, 2.55); D = [barre() for _ in range(4)]; pose(D, XD - 1.35, y, 7, .42, 2.6); E = [unite() for _ in range(2)]; pose(E, XU - .9, y + .9, 5, .45, .45); self.add(*C, *D, *E)
        moins = [T('− 1', 46, CE).move_to([XC + 1.3, -2.35, 0]), T('− 5', 46, DI).move_to([XD + 1.2, -2.35, 0]), T('− 8', 46, UN).move_to([XU + 1.1, -2.35, 0])]; self.clic()
        self.play(FadeIn(moins[2], scale=1.4)); self.secoue(VGroup(*E)); q = T('2 < 8', 50, FAUX).move_to([XU, .9, 0]); self.play(Write(q)); self.fin(); self.clic()
        br = D.pop(); self.play(FadeOut(q), br.animate(path_arc=-1).move_to([XU + 1.15, y, 0]), run_time=1.4); dix = [unite() for _ in range(10)]; [o.move_to(z) for o, z in zip(dix, br)]; self.play(FadeOut(br), *[FadeIn(o) for o in dix], Flash(br, color=ORF, flash_radius=1.4), run_time=.6); E += dix
        self.play(*[o.animate.move_to([XU - .9 + (i % 5) * .45, y + .9 - (i // 5) * .45, 0]) for i, o in enumerate(E)], run_time=1.3); n = T('12', 54, UN).move_to([XU, .45, 0]); self.play(FadeIn(n, scale=1.5)); self.fin(); self.clic()
        self.play(LaggedStart(*[o.animate.set_fill('#F3B9B4').set_stroke(FAUX).shift(DOWN * 2.6).set_opacity(0) for o in E[4:]], lag_ratio=.12), run_time=2.2); r = chiffre(4, XU, UN); self.play(ReplacementTransform(n, r)); self.fin(); self.clic()
        self.play(FadeIn(moins[1], scale=1.4)); pl = C.pop(); q = T('3 < 5', 50, FAUX).move_to([XD, .2, 0]); self.play(Write(q)); self.play(FadeOut(q), pl.animate(path_arc=-1).scale(.9).move_to([XD - .1, -.9, 0]), run_time=1.3); dd = [barre() for _ in range(10)]; [o.move_to([XD - .1 - 1.05 + i * .24, -.9, 0]) for i, o in enumerate(dd)]
        self.play(FadeOut(pl), *[FadeIn(o) for o in dd], run_time=.5); D += dd; self.play(*[o.animate.move_to([XD - 1.35 + (i % 7) * .42, y - (i // 7) * 2.6, 0]) for i, o in enumerate(D)], run_time=1.3)
        self.play(LaggedStart(*[o.animate.set_stroke(FAUX).shift(DOWN * 1.2).set_opacity(0) for o in D[8:]], lag_ratio=.15), run_time=1.6); r2 = chiffre(8, XD, DI); self.play(FadeIn(r2, scale=1.5)); self.fin(); self.clic()
        self.play(FadeIn(moins[0], scale=1.4)); self.play(C[1].animate.set_opacity(0).shift(DOWN * 1.5), run_time=1); r3 = chiffre(1, XC, CE); self.play(FadeIn(r3, scale=1.5)); self.play(Circumscribe(VGroup(r, r2, r3), color=JUSTE, stroke_width=6), run_time=1.2); self.fin()

class S03(Base):
    """58 400 et 58 040 : la place du chiffre change sa valeur."""
    def construct(self):
        W = 2.0; xs = [-5.0 + i * W + (0.0) for i in range(6)]; cols = [MI, MI, MI, CE, DI, UN]; noms = ['c', 'd', 'u', 'c', 'd', 'u']
        for i, x in enumerate(xs): self.add(Rectangle(width=W, height=.6, color=BRUN, stroke_width=2, fill_color=cols[i], fill_opacity=1).move_to([x, 2.9, 0]), T(noms[i], 28, WHITE).move_to([x, 2.9, 0]), *[Rectangle(width=W, height=1.55, color=BRUN, stroke_width=2, fill_color=WHITE, fill_opacity=1).move_to([x, 1.82 - j * 1.55, 0]) for j in range(2)])
        self.add(T('mille', 30, MI).move_to([xs[1], 3.6, 0]), T('unités', 30, BRUN).move_to([xs[4], 3.6, 0])); y1, y2 = 1.82, .27
        A = [T(v, 76, cols[i + 1]).move_to([xs[i + 1], y1, 0]) for i, v in enumerate('58400')]; self.clic(); self.play(LaggedStart(*[FadeIn(a, shift=DOWN * 2) for a in A], lag_ratio=.25), run_time=2); self.fin(); self.clic()
        val = [T(t, 38, c).move_to([x, -1.6, 0]) for t, c, x in (('50 000', MI, xs[1]), ('8 000', MI, xs[2]), ('400', CE, xs[3]))]
        for a, v in zip(A, val): self.play(TransformFromCopy(a, v), run_time=.8)
        self.fin(); self.clic()
        B = [a.copy().move_to([xs[i + 1], y2, 0]) for i, a in enumerate(A)]; self.play(*[TransformFromCopy(a, b) for a, b in zip(A, B)], run_time=1.2)
        self.play(B[2].animate(path_arc=-1.2).move_to([xs[4], y2, 0]).set_color(DI), B[3].animate(path_arc=-1.2).move_to([xs[3], y2, 0]).set_color(CE), run_time=1.6); v2 = T('40', 38, DI).move_to([xs[4], -1.6, 0]); f = Arrow(val[2].get_right(), v2.get_left(), color=ENCRE, buff=.15, stroke_width=5); self.play(GrowArrow(f), TransformFromCopy(B[2], v2)); self.fin(); self.clic()
        B[2], B[3] = B[3], B[2]; s = RoundedRectangle(width=1.7, height=3.0, corner_radius=.2, color=ORF, stroke_width=8).move_to([xs[1], 1.05, 0]); self.play(Create(s))
        eg = [T('=', 46, GRIS).move_to([xs[1], -1.0 - .0, 0]) for _ in range(1)]
        for i in (2, 3): self.play(s.animate.move_to([xs[i], 1.05, 0]), run_time=.9)
        self.play(s.animate.set_color(JUSTE), Indicate(A[2], color=JUSTE), Indicate(B[2], color=JUSTE)); c = Tx(('58 400', JUSTE), ('>', ENCRE), ('58 040', ENCRE), s=60).move_to([0, -2.8, 0]); self.play(Write(c)); self.fin(); self.clic()
        self.play(FadeOut(s), Circumscribe(B[2], Circle, color=FAUX), run_time=1); self.play(B[2].animate.set_opacity(0).shift(DOWN), run_time=.6); self.play(B[0].animate.move_to([xs[2], y2, 0]), B[1].animate.move_to([xs[3], y2, 0]).set_color(CE), run_time=1.2)
        k = Tx(('5 840', FAUX), ('≠', ENCRE), ('58 040', JUSTE), s=60).move_to([0, -2.8, 0]); self.play(FadeOut(c), FadeIn(k)); self.fin()

class S04(Base):
    """125 × 6 : six rangées ; les produits remplissent les colonnes."""
    def construct(self):
        self.entetes(['100', '20', '5'], [-3.9, .5, 4.1], [CE, DI, UN], ws=[4.6, 2.8, 1.8]); R = []
        for j in range(6):
            y = 2.75 - j * .66; R.append([VGroup(case(w, .54, PALE[c], c, 2.5, .1), T(t, 28, c)).move_to([x, y, 0]) for x, w, c, t in ((-3.9, 4.4, CE, '100'), (.5, 2.6, DI, '20'), (4.1, 1.6, UN, '5'))])
        self.clic(); self.play(LaggedStart(*[AnimationGroup(*[FadeIn(b, shift=RIGHT * .6) for b in r]) for r in R], lag_ratio=.4), run_time=2.6); fx = T('6 fois', 40, BRUN).rotate(PI / 2).move_to([-6.7, 1.1, 0]); self.play(Write(fx)); self.fin()
        X = [-3.9, .5, 4.1]; y = -1.75; P = [['6 × 5 = 30', UN], ['6 × 20 = 120', DI], ['6 × 100 = 600', CE]]; res = []
        for e, c in enumerate((2, 1, 0)):
            self.clic(); col = VGroup(*[r[c] for r in R]); t = T(P[e][0], 38, P[e][1]).move_to([X[c], y, 0]); self.play(Indicate(col, color=ORF, scale_factor=1.05)); self.play(TransformFromCopy(col, t), run_time=1.2)
            if e == 0: dz = VGroup(*[VGroup(case(.9, .5, PALE[DI], DI, 2.5, .1), T('10', 24, DI)) for _ in range(3)]).arrange(RIGHT, buff=.08).move_to([4.1, -2.5, 0]); self.play(TransformFromCopy(t, dz)); self.play(dz.animate(path_arc=.8).move_to([.5, -2.5, 0]), run_time=1.3); res.append(chiffre(0, X[2], UN, -3.4, 66)); self.play(FadeIn(res[-1], scale=1.5))
            if e == 1: s = T('120 + 30 = 150', 36, DI).move_to([.5, -2.5, 0]); self.play(ReplacementTransform(dz, s)); ct = VGroup(case(1.3, .5, PALE[CE], CE, 2.5, .1), T('100', 24, CE)).move_to([.5, -2.5, 0]); self.play(FadeIn(ct)); self.play(ct.animate(path_arc=.8).move_to([-3.9, -2.5, 0]), run_time=1.3); res.append(chiffre(5, X[1], DI, -3.4, 66)); self.play(FadeIn(res[-1], scale=1.5))
            if e == 2: s2 = T('600 + 100 = 700', 36, CE).move_to([-3.9, -2.5, 0]); self.play(ReplacementTransform(ct, s2)); res.append(chiffre(7, X[0], CE, -3.4, 66)); self.play(FadeIn(res[-1], scale=1.5))
            self.fin()
        self.clic(); self.play(*[r.animate.move_to([x, -3.35, 0]) for r, x in zip(res, (.6, 0, -.6))], run_time=1.3); self.play(Circumscribe(VGroup(*res), color=JUSTE, stroke_width=6)); self.fin()

class S05(Base):
    """32 × 24 : un rectangle coupé en deux bandes, 4 rangées puis 20 rangées."""
    def construct(self):
        k = .235; w = 32 * k; X0 = -5.6
        def grille(n): return VGroup(*[Dot([X0 + (i + .5) * k, -(j + .5) * k, 0], radius=.06, color=BRUN) for j in range(n) for i in range(32)])
        P = VGroup(grille(20), Rectangle(width=w, height=20 * k, color=DI, stroke_width=4).move_to([X0 + w / 2, -10 * k, 0])); Q = VGroup(grille(4), Rectangle(width=w, height=4 * k, color=UN, stroke_width=4).move_to([X0 + w / 2, -2 * k, 0])); P.shift(UP * 3.1); Q.shift(UP * (3.1 - 20 * k)); P[1].set_stroke(BRUN); Q[1].set_stroke(BRUN)
        h = T('32 chaises', 34, BRUN).move_to([X0 + w / 2, 3.55, 0]); g = T('24 rangées', 34, BRUN).rotate(PI / 2).move_to([X0 - .5, .3, 0]); self.clic(); self.play(Write(h), Write(g)); self.play(LaggedStart(*[FadeIn(P[0][j * 32:(j + 1) * 32]) for j in range(20)], *[FadeIn(Q[0][j * 32:(j + 1) * 32]) for j in range(4)], lag_ratio=.1), run_time=2.4); self.play(Create(P[1]), Create(Q[1])); self.fin(); self.clic()
        self.play(Q.animate.shift(DOWN * .75), FadeOut(g), run_time=1.2); self.play(P[1].animate.set_stroke(DI, 6), P[0].animate.set_color(DI), Q[1].animate.set_stroke(UN, 6), Q[0].animate.set_color(UN)); a = T('20 rangées', 34, DI).rotate(PI / 2).move_to([X0 - .45, P.get_y(), 0]); b = T('4', 40, UN).move_to([X0 - .45, Q.get_y(), 0]); self.play(Write(a), Write(b)); self.fin(); xr = 4.6
        self.clic(); self.play(Indicate(Q, color=UN, scale_factor=1.05)); t1 = T('32 × 4 = 128', 42, UN).move_to([xr, Q.get_y(), 0]); self.play(FadeIn(t1, shift=RIGHT * 1.5), run_time=1); self.fin(); self.clic()
        self.play(Indicate(P, color=DI, scale_factor=1.03)); t2 = T('32 × 20 = 640', 42, DI).move_to([xr, 1.6, 0]); self.play(FadeIn(t2, shift=RIGHT * 1.5), run_time=1); d = T('32 × 2 dizaines', 32, DI, False).move_to([xr, .85, 0]); self.play(FadeIn(d)); self.fin(); self.clic()
        s = Tx(('128', UN), ('+', ENCRE), ('640', DI), s=48).move_to([xr, -.35, 0]); r = T('= 768', 56, JUSTE).move_to([xr, -1.25, 0]); self.play(TransformFromCopy(t1, s[0]), TransformFromCopy(t2, s[2]), FadeIn(s[1])); self.play(P.animate.shift(DOWN * .375), Q.animate.shift(UP * .375), a.animate.shift(DOWN * .375), b.animate.shift(UP * .375), Write(r), run_time=1.3); self.fin()

class S06(Base):
    """23 ÷ 4 : on distribue, tour par tour."""
    def construct(self):
        bx = [case(3.1, 2.7, WHITE, TEAL_D, 4).move_to([-5.1 + i * 3.4, -.9, 0]) for i in range(4)]; self.add(*bx, *[T(f'groupe {i + 1}', 28, GRIS).move_to([-5.1 + i * 3.4, -2.6, 0]) for i in range(4)]); C = [crayon() for _ in range(23)]; [o.move_to([-6 + i * .545, 2.7, 0]) for i, o in enumerate(C)]; self.add(*C); cible = lambda t, g: [-5.1 + g * 3.4 - 1.1 + t * .55, -.9, 0]; tour = T('', 40)
        def donne(t, v, lag): 
            nonlocal tour
            nt = T(f'tour {t + 1}', 40, DI).move_to([0, 1.35, 0]); self.play(ReplacementTransform(tour, nt) if len(tour) else FadeIn(nt), run_time=.35); tour = nt
            self.play(LaggedStart(*[C[t * 4 + g].animate(path_arc=.5).move_to(cible(t, g)) for g in range(4)], lag_ratio=lag), run_time=v)
        self.clic(); donne(0, 3, .8); self.fin(); self.clic(); [donne(t, 1.3, .3) for t in (1, 2, 3)]; self.fin(); self.clic(); donne(4, 1.8, .4); self.play(*[Indicate(b, color=JUSTE, scale_factor=1.04) for b in bx]); self.fin(); self.clic()
        r = VGroup(*C[20:]); self.play(FadeOut(tour), r.animate.move_to([-1.6, 2.6, 0]).set_z_index(3)); self.secoue(r); t = Tx(('3', ORF), ('<', ENCRE), ('4 groupes', TEAL_D), s=46).move_to([2.2, 2.6, 0]); self.play(Write(t)); self.fin(); self.clic()
        e = Tx(('23', ENCRE), ('=', ENCRE), ('4', TEAL_D), ('×', ENCRE), ('5', DI), ('+', ENCRE), ('3', ORF), s=66).move_to([0, 1.35, 0]); self.play(FadeOut(t)); self.play(TransformFromCopy(VGroup(*bx), e[2]), FadeIn(e[3]), TransformFromCopy(VGroup(*C[:20]), e[4]), run_time=1.4); self.play(FadeIn(e[5]), TransformFromCopy(r, e[6]), run_time=.9); self.play(FadeIn(e[0], e[1])); self.fin()
TEAL_D = '#176068'

class S07(Base):
    """96 ÷ 4 : je partage les dizaines, j'échange, je partage les unités."""
    def construct(self):
        self.add(*[case(3.1, 3.3, WHITE, TEAL_D, 4).move_to([-5.1 + i * 3.4, -1.55, 0]) for i in range(4)], *[T(f'sac {i + 1}', 28, GRIS).move_to([-5.1 + i * 3.4, -3.5, 0]) for i in range(4)]); B = [barre().scale(.95) for _ in range(9)]; [o.move_to([-5.9 + i * .5, 2.35, 0]) for i, o in enumerate(B)]; N = [unite() for _ in range(6)]; pose(N, 0, 3.2, 3, .4, .4); self.add(*B, *N); eq = T('96 ÷ 4', 50).move_to([5, 2.9, 0]); self.add(eq); x = lambda g: -5.1 + g * 3.4
        self.clic(); [self.play(LaggedStart(*[B[t * 4 + g].animate(path_arc=.4).move_to([x(g) - 1.1 + t * .45, -1.45, 0]) for g in range(4)], lag_ratio=.35), run_time=2) for t in (0, 1)]; q = T('2 dizaines par sac', 34, DI).move_to([4.2, 2.0, 0]); self.play(Write(q)); self.fin(); self.clic()
        br = B[8]; self.play(br.animate.move_to([-3.6, 2.35, 0])); self.secoue(br); dix = [unite() for _ in range(10)]; [o.move_to(z) for o, z in zip(dix, br)]; self.play(FadeOut(br), *[FadeIn(o) for o in dix], Flash(br, color=ORF, flash_radius=1.4), run_time=.6); N += dix; self.play(*[o.animate.move_to([-2 + (i % 8) * .42, 2.7 - (i // 8) * .45, 0]) for i, o in enumerate(N)], run_time=1.3); s = Tx(('10', DI), ('+', ENCRE), ('6', UN), ('=', ENCRE), ('16', UN), s=40).move_to([-.5, 1.55, 0]); self.play(Write(s)); self.fin(); self.clic()
        for t in range(4): self.play(LaggedStart(*[N[t * 4 + g].animate(path_arc=.4).move_to([x(g) + .35 + (t % 2) * .45, -.9 - (t // 2) * .45, 0]) for g in range(4)], lag_ratio=.25), run_time=1.6 if t == 0 else .9)
        q2 = T('4 unités par sac', 34, UN).move_to([4.2, 1.4, 0]); self.play(Write(q2), FadeOut(s)); self.fin(); self.clic()
        R = [Tx(('2', DI), ('4', UN), s=54, buff=.05).move_to([x(g) + .65, -2.45, 0]) for g in range(4)]; self.play(LaggedStart(*[FadeIn(r, scale=1.5) for r in R], lag_ratio=.25)); v = Tx(('24', JUSTE), ('×', ENCRE), ('4', TEAL_D), ('=', ENCRE), ('96', ENCRE), s=54).move_to([-3, 2.4, 0]); self.play(TransformFromCopy(VGroup(*R), v), run_time=1.3); self.fin()

class S08(Base):
    """3/8 d'un pain : couper en parts égales, prendre, écrire."""
    def construct(self):
        c, r = [-3.6, -.1, 0], 2.7; rond = Circle(r, color=BRUN, stroke_width=6, fill_color='#EFC98B', fill_opacity=1).move_to(c); self.add(rond); S = [Sector(radius=r, angle=PI / 4, start_angle=PI / 2 - (i + 1) * PI / 4, color='#EFC98B', fill_opacity=1, stroke_color=BRUN, stroke_width=4).shift(c) for i in range(8)]
        self.clic(); L_ = [Line([c[0] + r * math.cos(a), c[1] + r * math.sin(a), 0], [c[0] - r * math.cos(a), c[1] - r * math.sin(a), 0], color=BRUN, stroke_width=5) for a in (PI / 2, 0, PI / 4, -PI / 4)]; [self.play(Create(l), run_time=.6) for l in L_]; self.add(*S); self.remove(*L_, rond); nb = [T(i + 1, 32, BRUN).move_to(np.array(c) + .66 * r * np.array([math.cos(PI / 2 - (i + .5) * PI / 4), math.sin(PI / 2 - (i + .5) * PI / 4), 0])) for i in range(8)]; self.play(LaggedStart(*[FadeIn(n) for n in nb], lag_ratio=.2), run_time=1.6); self.fin(); self.clic()
        self.play(*[FadeOut(n) for n in nb]); d = lambda i: .45 * np.array([math.cos(PI / 2 - (i + .5) * PI / 4), math.sin(PI / 2 - (i + .5) * PI / 4), 0]); [self.play(S[i].animate.shift(d(i)).set_fill(DI), run_time=.7) for i in range(3)]; self.fin(); self.clic()
        x = 3.3; barf = Line([x - .8, 0, 0], [x + .8, 0, 0], color=ENCRE, stroke_width=8); h, b = T('3', 100, DI).move_to([x, .95, 0]), T('8', 100, TEAL_D).move_to([x, -.95, 0]); self.play(TransformFromCopy(VGroup(*S), b), Create(barf), run_time=1.3); lb = T('parts en tout', 32, TEAL_D).next_to(b, RIGHT, .4); self.play(Write(lb)); self.play(TransformFromCopy(VGroup(*S[:3]), h), run_time=1.3); lh = T('parts prises', 32, DI).next_to(h, RIGHT, .4); self.play(Write(lh)); self.fin(); self.clic()
        gr = VGroup(*S, barf, h, b); self.play(FadeOut(lb, lh)); self.play(gr.animate.scale(.72).move_to([-3.05, .5, 0])); ok = T('parts égales', 38, JUSTE).move_to([-4.6, -2.3, 0]); self.play(Write(ok)); m = Circle(1.9, color=BRUN, stroke_width=5, fill_color='#EFC98B', fill_opacity=1).move_to([4.2, .5, 0]); self.play(FadeIn(m)); cu = [Line([4.2 + a, .5 + math.sqrt(3.61 - a * a), 0], [4.2 + a, .5 - math.sqrt(3.61 - a * a), 0], color=BRUN, stroke_width=5) for a in (-1.45, -.15, .9)]; [self.play(Create(z), run_time=.4) for z in cu]; cr = Cross(m, stroke_color=FAUX, stroke_width=10).scale(.9); ko = T('parts inégales', 38, FAUX).move_to([4.2, -2.3, 0]); self.play(Create(cr), Write(ko)); self.fin()

class S09(Base):
    """2/7 + 3/7, puis 1/2 = 2/4 = 4/8."""
    def bande(self, y, d, k, c, w=9.1, x0=-5.2, h=1.0): u = w / d; return VGroup(*[Rectangle(width=u, height=h, color=ENCRE, stroke_width=3, fill_color=c if i < k else WHITE, fill_opacity=1).move_to([x0 + (i + .5) * u, y, 0]) for i in range(d)])
    def construct(self):
        A, B, R = self.bande(2.6, 7, 2, DI), self.bande(.9, 7, 3, UN), self.bande(-1.2, 7, 0, WHITE); ta, tb = frac(2, 7, 40, DI).move_to([5.3, 2.6, 0]), frac(3, 7, 40, UN).move_to([5.3, .9, 0]); self.clic(); self.play(FadeIn(A), Write(ta)); self.play(FadeIn(B), Write(tb)); self.fin(); self.clic()
        self.play(FadeIn(R)); u = 9.1 / 7; pa = [A[i].copy() for i in range(2)] + [B[i].copy() for i in range(3)]; self.play(LaggedStart(*[p.animate(path_arc=.3).move_to(R[i]) for i, p in enumerate(pa)], lag_ratio=.35), run_time=3); tr = frac(5, 7, 44, JUSTE).move_to([5.3, -1.2, 0]); self.play(Write(tr)); self.fin(); self.clic()
        F_ = self.bande(-3.0, 14, 5, '#E8A29D'); tf = frac(5, 14, 38, FAUX).move_to([5.3, -3, 0]); self.play(FadeIn(F_), Write(tf)); g = DashedLine([-5.2 + 5 * u, -.6, 0], [-5.2 + 5 * u, -3.6, 0], color=JUSTE, stroke_width=5); self.play(Create(g)); self.play(Create(Cross(tf, stroke_color=FAUX, stroke_width=8))); self.fin(); self.clic()
        self.clear(); E = [self.bande(2.2, 2, 1, DI), self.bande(0, 4, 2, DI), self.bande(-2.2, 8, 4, DI)]; tt = [frac(*t, 44, DI).move_to([5.3, y, 0]) for t, y in (((1, 2), 2.2), ((2, 4), 0), ((4, 8), -2.2))]; self.play(FadeIn(E[0]), Write(tt[0])); [self.play(TransformFromCopy(E[i], E[i + 1]), Write(tt[i + 1]), run_time=1.5) for i in (0, 1)]; l = DashedLine([-.65, 3.1, 0], [-.65, -3.1, 0], color=JUSTE, stroke_width=7); self.play(Create(l)); self.fin()

class S11(Base):
    """6,5 et 6,25 : je zoome sur la droite graduée."""
    def droite(self, y, a, b, n, c, lab, w=11.6, s=30):
        g = VGroup(Line([-w / 2, y, 0], [w / 2, y, 0], color=ENCRE, stroke_width=5))
        for i in range(n + 1):
            x = -w / 2 + w * i / n; g.add(Line([x, y - .16, 0], [x, y + .16, 0], color=c, stroke_width=4)); t = lab(i)
            if t != '': g.add(T(t, s, c).move_to([x, y - .48, 0]))
        return g
    def construct(self):
        X = lambda i, n, w=11.6: -w / 2 + w * i / n; d1 = self.droite(3.0, 0, 10, 10, UN, lambda i: i); self.add(d1); self.clic()
        z = Rectangle(width=1.16, height=.5, color=ORF, stroke_width=7).move_to([(X(6, 10) + X(7, 10)) / 2, 3, 0]); self.play(Create(z)); d2 = self.droite(.55, 6, 7, 10, DX, lambda i: ('6' if i == 0 else '7' if i == 10 else f'6,{i}')); r = VGroup(DashedLine([X(6, 10), 2.65, 0], [-5.8, .9, 0], color=ORF), DashedLine([X(7, 10), 2.65, 0], [5.8, .9, 0], color=ORF)); self.play(Create(r), FadeIn(d2, scale=.1, target_position=z), run_time=1.8); self.fin(); self.clic()
        p = Dot([X(5, 10), .55, 0], radius=.17, color=DI); tp = T('6,5', 52, DI).move_to([X(5, 10), 1.3, 0]); self.play(FadeIn(p, scale=3), Write(tp)); self.fin(); self.clic()
        z2 = Rectangle(width=1.16, height=.5, color=ORF, stroke_width=7).move_to([(X(2, 10) + X(3, 10)) / 2, .55, 0]); self.play(Create(z2)); d3 = self.droite(-2.1, 0, 0, 10, CX, lambda i: ('6,20' if i == 0 else '6,30' if i == 10 else '6,25' if i == 5 else ''), s=32); r2 = VGroup(DashedLine([X(2, 10), .2, 0], [-5.8, -1.75, 0], color=ORF), DashedLine([X(3, 10), .2, 0], [5.8, -1.75, 0], color=ORF)); self.play(Create(r2), FadeIn(d3, scale=.1, target_position=z2), run_time=1.8); q = Dot([X(5, 10), -2.1, 0], radius=.17, color=CE); self.play(FadeIn(q, scale=3)); self.fin(); self.clic()
        q2 = q.copy(); self.play(q2.animate.move_to([(X(2, 10) + X(3, 10)) / 2, .55, 0]), run_time=1.3); tq = T('6,25', 52, CE).move_to([(X(2, 10) + X(3, 10)) / 2, 1.3, 0]); self.play(Write(tq)); e = Tx(('6,25', CE), ('<', ENCRE), ('6,5', DI), s=64).move_to([0, -3.4, 0]); self.play(TransformFromCopy(VGroup(tq, tp), e), run_time=1.3); self.fin()

class S12(Base):
    """2,4 + 1,35 : la virgule guide l'alignement."""
    def construct(self):
        k = 1.35; P = {'u': UN, 'x': DX, 'c': CX}
        def nombre(e, f, y, dx=0): x = lambda i: dx + i * k; v = VGroup(T(e, 90, UN).move_to([x(-1), y, 0]), T(',', 90, ENCRE).move_to([x(-.35), y - .42, 0])); [v.add(T(q, 90, (DX, CX)[i]).move_to([x(.3 + i), y, 0])) for i, q in enumerate(f)]; return v
        a, b = nombre('2', '4', 2.0, k), nombre('1', '35', .3); pl = T('+', 80, BRUN).move_to([-3.6, .3, 0]); tr = Line([-4, -.7, 0], [3.2, -.7, 0], color=BRUN, stroke_width=7); self.add(a, b, pl, tr); X = [-k, .3 * k, 1.3 * k]; self.clic()
        w = SurroundingRectangle(VGroup(a[2], b[3]), color=FAUX, buff=.2, stroke_width=6, corner_radius=.15); self.play(Create(w)); t = VGroup(T('dixièmes', 34, DX), T('sur centièmes', 34, CX)).arrange(DOWN).move_to([5, 1.15, 0]); self.play(Write(t)); self.play(Create(Cross(t, stroke_color=FAUX, stroke_width=6).scale(.8))); cr = self.mobjects[-1]; self.fin(); self.clic()
        rail = Rectangle(width=.5, height=6.3, color=ORF, stroke_width=2, fill_color=OR, fill_opacity=.8).move_to([-.35 * k, -.35, 0]).set_z_index(-1); self.play(FadeOut(w, t, cr), FadeIn(rail)); self.play(a.animate.shift(LEFT * k), run_time=1.8, rate_func=rate_functions.ease_in_out_back); self.play(Flash([-.35 * k, 1.6, 0], color=ORF)); en = VGroup(*[T(n, 26, c).move_to([x, 3.35, 0]) for n, c, x in (('unités', UN, X[0] - .15), ('dixièmes', DX, X[1]), ('centièmes', CX, X[2] + .55))]); self.play(FadeIn(en)); self.fin(); self.clic()
        z = T('0', 90, '#B9A9A0').move_to([X[2], 2, 0]); self.play(FadeIn(z, shift=LEFT * 1.5), run_time=1); s = Tx(('2,4', UN), ('=', ENCRE), ('2,40', UN), s=44).move_to([5, 2, 0]); self.play(Write(s)); self.fin(); self.clic()
        for i, (o, v, c) in enumerate(((VGroup(z, b[3]), '5', CX), (VGroup(a[2], b[2]), '7', DX), (VGroup(a[0], b[0]), '3', UN))): f = SurroundingRectangle(o, color=c, buff=.15, corner_radius=.15, stroke_width=5); self.play(Create(f), run_time=.5); r = T(v, 90, c).move_to([X[2 - i], -1.75, 0]); self.play(TransformFromCopy(o, r), FadeOut(f), run_time=1.1)
        vi = T(',', 90, ENCRE).move_to([-.35 * k, -2.17, 0]); self.play(TransformFromCopy(VGroup(a[1], b[1]), vi), run_time=1); self.fin()

class S13(Base):
    """1,5 L = 150 cL : l'escalier des unités, puis les verres."""
    def construct(self):
        N = ['L', 'dL', 'cL', 'mL']; xs = [-5 + i * 3.1 for i in range(4)]; ys = [.9 - i * 1.0 for i in range(4)]; M = VGroup(*[VGroup(Polygon([xs[i] - 1.55, ys[i], 0], [xs[i] + 1.55, ys[i], 0], [xs[i] + 1.55, -3.8, 0], [xs[i] - 1.55, -3.8, 0], color=BRUN, stroke_width=4, fill_color=OR, fill_opacity=1), T(N[i], 46, BRUN).move_to([xs[i], ys[i] - .55, 0])) for i in range(4)]); self.clic(); self.play(LaggedStart(*[FadeIn(m, shift=UP * .5) for m in M], lag_ratio=.3), run_time=1.8); n = T('1,5', 64, UN).move_to([xs[0], ys[0] + .6, 0]); self.play(FadeIn(n, scale=1.5)); self.fin()
        FL = []
        for i, v in ((0, '15'), (1, '150')):
            self.clic(); f = CurvedArrow([xs[i] + .7, ys[i] + 1.1, 0], [xs[i + 1] - .1, ys[i + 1] + 1.25, 0], angle=-1, color=DI, stroke_width=7); x = T('× 10', 40, DI).move_to([xs[i] + 1.9, ys[i] + 1.75, 0]); FL += [f, x]; self.play(Create(f), Write(x)); self.play(Transform(n, T(v, 64, UN).move_to([xs[i + 1], ys[i + 1] + .6, 0]), path_arc=-1), run_time=1.4); self.fin()
        self.clic(); self.play(FadeOut(*FL)); f = CurvedArrow([xs[2], ys[2] + 1.15, 0], [xs[0] + .2, ys[0] + 1.0, 0], angle=1.2, color=TEAL_D, stroke_width=7); x = T('÷ 100', 40, TEAL_D).move_to([xs[0] + 3.6, 3.5, 0]); self.play(Create(f), Write(x), run_time=1.3); g = T('1,5', 64, TEAL_D).move_to([xs[0], ys[0] + .6, 0]); self.play(TransformFromCopy(n, g), run_time=1.2); self.fin(); self.clic()
        self.clear(); car = Rectangle(width=2.2, height=4.8, color=UN, stroke_width=5).move_to([-5.2, -.2, 0]); eau = Rectangle(width=2.1, height=4.5, color=UN, stroke_width=0, fill_color='#A9CBE8', fill_opacity=1).move_to([-5.2, -.3, 0]); self.play(FadeIn(eau, car), FadeIn(T('150 cL', 38, UN).move_to([-5.2, 2.7, 0]))); tot = T('0 cL', 50, DI).move_to([1.6, 2.7, 0]); self.play(FadeIn(tot))
        for i in range(6):
            x = -2.6 + (i % 3) * 3.2 + 1.2; y = .6 - (i // 3) * 2.9; v = VGroup(Polygon([x - .75, y + .9, 0], [x - .55, y - .9, 0], [x + .55, y - .9, 0], [x + .75, y + .9, 0], color=BRUN, stroke_width=4)); w = Polygon([x - .7, y + .6, 0], [x - .54, y - .87, 0], [x + .54, y - .87, 0], [x + .7, y + .6, 0], color=UN, stroke_width=0, fill_color='#A9CBE8', fill_opacity=1); h = 4.5 * (5 - i) / 6 + .001
            self.play(FadeIn(v), GrowFromEdge(w, DOWN), Transform(eau, Rectangle(width=2.1, height=max(h, .02), stroke_width=0, fill_color='#A9CBE8', fill_opacity=1).move_to([-5.2, -2.55 + h / 2, 0])), Transform(tot, T(f'{25 * (i + 1)} cL', 50, DI).move_to([1.6, 2.7, 0])), run_time=.9)
        self.play(Indicate(tot, color=JUSTE)); self.fin()

class S14(Base):
    """De 8 h 40 à 10 h 15 : les aiguilles tournent, la ligne du temps avance."""
    def construct(self):
        c = np.array([-3.9, 1.25, 0]); R = 2.4; cad = VGroup(Circle(R, color=BRUN, stroke_width=8, fill_color=WHITE, fill_opacity=1).move_to(c)); [cad.add(Line(c + R * .97 * np.array([math.sin(i * PI / 30), math.cos(i * PI / 30), 0]), c + R * (.86 if i % 5 == 0 else .92) * np.array([math.sin(i * PI / 30), math.cos(i * PI / 30), 0]), color=ENCRE, stroke_width=4 if i % 5 == 0 else 2)) for i in range(60)]; [cad.add(T(i, 32, ENCRE).move_to(c + R * .72 * np.array([math.sin(i * PI / 6), math.cos(i * PI / 6), 0]))) for i in range(1, 13)]
        t = ValueTracker(520); bout = lambda a, l: c + l * np.array([math.sin(a), math.cos(a), 0]); H_ = always_redraw(lambda: Line(c, bout((t.get_value() / 60) * PI / 6, 1.15), color=UN, stroke_width=14)); M_ = always_redraw(lambda: Line(c, bout((t.get_value() % 60) * PI / 30, 1.42), color=DI, stroke_width=9)); axe = Dot(c, radius=.13, color=ENCRE); dig = always_redraw(lambda: T(f'{int(t.get_value() + .01) // 60} h {int(t.get_value() + .01) % 60:02d}', 60, ENCRE).move_to([3.2, 2.7, 0])); y = -2.9; X = lambda m: -6.1 + (m - 520) * 12.2 / 95
        lig = Line([-6.1, y, 0], [6.1, y, 0], color=ENCRE, stroke_width=6); rep_ = lambda m, l: VGroup(Line([X(m), y - .2, 0], [X(m), y + .2, 0], color=ENCRE, stroke_width=5), T(l, 30).move_to([min(5.9, max(-5.9, X(m))), y - .55, 0])); cur = always_redraw(lambda: Triangle(color=DI, fill_opacity=1).scale(.18).rotate(PI).move_to([X(t.get_value()), y + .33, 0])); self.add(cad, H_, M_, axe, dig, lig, rep_(520, '8 h 40'), rep_(615, '10 h 15'), cur); D = []
        for i, (m, l, s, dur) in enumerate(((540, '9 h', '20 min', 2.2), (600, '10 h', '1 h', 4), (615, None, '15 min', 1.8))):
            self.clic(); a = t.get_value(); self.play(t.animate.set_value(m), run_time=dur, rate_func=smooth); arc = ArcBetweenPoints([X(m), y + .3, 0], [X(a), y + .3, 0], angle=PI / 3 if m - a < 40 else PI / 5, color=(TEAL_D, CE, DI)[i], stroke_width=7); e = T(s, 38, (TEAL_D, CE, DI)[i]).move_to([(X(a) + X(m)) / 2, y + .95 + (.55 if i == 1 else 0), 0]); self.play(Create(arc), Write(e), *( [FadeIn(rep_(m, l))] if l else [])); D.append(e); self.fin()
        self.clic(); L_ = [T(t_, 44, z.color).move_to([3.2, 1.6 - i * .75, 0]) for i, (z, t_) in enumerate(zip(D, ('20 min', '1 h', '15 min')))]; self.play(*[TransformFromCopy(a, b) for a, b in zip(D, L_)], run_time=1.3); r = T('= 1 h 35 min', 50, JUSTE).move_to([3.2, -.85, 0]); self.play(Write(r)); self.fin()

class S15(Base):
    """Le tour se marche, la surface se couvre."""
    def construct(self):
        k = 1.05; x0, y0 = -6.0, -2.0; P = lambda i, j: np.array([x0 + i * k, y0 + j * k, 0]); f = Rectangle(width=6 * k, height=4 * k, color=ENCRE, stroke_width=4, fill_color=WHITE, fill_opacity=1).move_to((P(0, 0) + P(6, 4)) / 2); self.add(f, T('6 m', 36).move_to(P(3, 4) + UP * .75), T('4 m', 36).move_to(P(6, 2) + RIGHT * .75)); x = 4.0
        bon = VGroup(Circle(.2, color=BRUN, fill_color='#EFC98B', fill_opacity=1, stroke_width=3).shift(UP * .42), RoundedRectangle(width=.34, height=.5, corner_radius=.12, color=DI, fill_color=DI, fill_opacity=1)).move_to(P(0, 0)).set_z_index(5); self.add(bon); self.clic(); ch = [P(0, 0), P(6, 0), P(6, 4), P(0, 4), P(0, 0)]; som = 0; S = []
        tour = T('Le tour', 42, DI).move_to([x, 3.2, 0]); self.play(Write(tour)); prec = None
        for i, v in enumerate((6, 4, 6, 4)):
            l = Line(ch[i], ch[i + 1], color=DI, stroke_width=14); som += v; n = T(f'{som} m', 56, DI).move_to([x, 2.3, 0]); self.play(Create(l), bon.animate.move_to(ch[i + 1]), *( [ReplacementTransform(prec, n)] if prec else [FadeIn(n)]), run_time=v * .32, rate_func=linear); prec = n
        self.fin(); self.clic(); e = T('(6 + 4) × 2 = 20', 38, DI).move_to([x, 1.5, 0]); self.play(Write(e)); self.fin(); self.clic()
        s = T('La surface', 42, JUSTE).move_to([x, .3, 0]); self.play(Write(s), FadeOut(bon)); prec = None
        for j in range(4): C = [Square(k, color=JUSTE, stroke_width=3, fill_color='#CBE8D2', fill_opacity=1).move_to(P(i + .5, 3.5 - j)) for i in range(6)]; n = T(f'{6 * (j + 1)} carrés', 50, JUSTE).move_to([x, -.6, 0]); self.play(LaggedStart(*[FadeIn(c, scale=.3) for c in C], lag_ratio=.15), *( [ReplacementTransform(prec, n)] if prec else [FadeIn(n)]), run_time=1.1); prec = n
        self.fin(); self.clic(); e2 = T('6 × 4 = 24', 38, JUSTE).move_to([x, -1.4, 0]); self.play(Write(e2)); u = Square(k, color=JUSTE, stroke_width=5, fill_color='#CBE8D2', fill_opacity=1).move_to([x - 1.2, -2.7, 0]); self.play(TransformFromCopy(C[0], u)); self.play(Write(T('1 m²', 40, JUSTE).next_to(u, RIGHT, .3)), Write(T('1 m', 28).next_to(u, DOWN, .12))); self.fin()

class S16(Base):
    """Équerre, règle : vérifier au lieu de deviner."""
    def construct(self):
        d = Line([-6.4, -2.2, 0], [-.4, -2.2, 0], color=ENCRE, stroke_width=8); o = np.array([-3.6, -2.2, 0]); g = Line(o, o + 4.6 * np.array([math.sin(.35), math.cos(.35), 0]), color=UN, stroke_width=8); self.add(d, g, T('(d)', 32).move_to([-.7, -2.7, 0])); self.clic()
        eq = Polygon([0, 0, 0], [2.1, 0, 0], [0, 3.1, 0], color=TEAL_D, stroke_width=6, fill_color='#CDE8E8', fill_opacity=.75).move_to([-1.2, 1.8, 0]); self.play(FadeIn(eq)); but = np.array([-3.6, -2.2, 0]); self.play(eq.animate.shift(but + np.array([1.05, 1.55, 0]) - eq.get_center()), run_time=1.6); no = T('≠ angle droit', 34, FAUX).move_to([-3.4, 3.3, 0]); self.play(Write(no)); self.fin(); self.clic()
        self.play(Rotate(g, .35, about_point=o), run_time=1.8); ad = Square(.45, color=FAUX, stroke_width=6).move_to(o + np.array([.225, .225, 0])); self.play(FadeOut(no), Create(ad)); pp = T('perpendiculaires', 36, JUSTE).move_to([-3.4, 3.3, 0]); self.play(Write(pp), FadeOut(eq)); self.fin(); self.clic()
        a, b = Line([.8, 1.6, 0], [6.4, 1.6, 0], color=ENCRE, stroke_width=8), Line([.8, .2, 0], [6.4, .2, 0], color=UN, stroke_width=8); self.play(Create(a), Create(b)); e = VGroup(DoubleArrow([1.4, 1.6, 0], [1.4, .2, 0], buff=0, color=DI, stroke_width=6, max_tip_length_to_length_ratio=.18)); t = T('3 cm', 30, DI).next_to(e, RIGHT, .12); G = VGroup(e, t); self.play(FadeIn(G)); self.play(G.animate.shift(RIGHT * 3.7), run_time=2.4, rate_func=there_and_back_with_pause); self.play(Write(T('parallèles', 36, JUSTE).move_to([3.6, 2.4, 0]))); self.fin(); self.clic()
        self.play(FadeOut(G)); m, n = Line([.8, -1.2, 0], [3.0, -1.6, 0], color=ENCRE, stroke_width=8), Line([.8, -2.9, 0], [3.0, -2.45, 0], color=UN, stroke_width=8); self.play(Create(m), Create(n)); q = T('?', 60, ORF).move_to([4.2, -2.02, 0]); self.play(Write(q)); s = lambda l: (l.get_end() - l.get_start()); xi = 1.7 / (.85 / 2.2) + .8
        m2, n2 = [DashedLine(l.get_end(), l.get_start() + s(l) / 2.2 * (xi + .7 - .8), color=l.get_color(), stroke_width=6) for l in (m, n)]; self.fin(); self.clic(); self.play(FadeOut(q), Create(m2), Create(n2), run_time=2); pt = Dot([xi, -1.2 - .4 / 2.2 * (xi - .8), 0], radius=.16, color=FAUX) if xi < 7 else None
        if pt: self.play(FadeIn(pt, scale=3))
        self.play(Write(T('elles se coupent', 34, FAUX).move_to([3.2, -3.5, 0]))); self.fin()

class S17(Base):
    """36 DH pour 3 kg : revenir à 1, puis 20 % de 200 DH."""
    def construct(self):
        def pomme(): return VGroup(Circle(.3, color='#9E2B25', stroke_width=3, fill_color='#D9534A', fill_opacity=1), Line([0, .28, 0], [.08, .48, 0], color=BRUN, stroke_width=5))
        S = [VGroup(case(1.35, 1.35, '#FBF3E4', BRUN, 3), pomme(), T('1 kg', 24, BRUN).shift(DOWN * .5)).move_to([-4.8 + i * 1.7, 2.6, 0]) for i in range(5)]; P = [VGroup(case(1.35, .85, OR, ORF, 4), T('12 DH', 30, BRUN)).move_to([-4.8 + i * 1.7, .9, 0]) for i in range(5)]; self.add(*S[:3]); br = Brace(VGroup(*S[:3]), DOWN, color=ENCRE, buff=.1); t = T('36 DH', 48, DI).next_to(br, DOWN, .1); self.add(br, t); self.clic()
        self.play(FadeOut(br), LaggedStart(*[TransformFromCopy(t, p) for p in P[:3]], lag_ratio=.3), run_time=1.8); self.remove(t); e = T('36 ÷ 3 = 12', 46, DI).move_to([4.8, 1.8, 0]); self.play(FadeOut(t), Write(e)); self.fin(); self.clic()
        for i in (3, 4): self.play(FadeIn(S[i], shift=LEFT), run_time=.6); self.play(TransformFromCopy(S[i], P[i]), run_time=.6)
        e2 = T('12 × 5 = 60', 46, JUSTE).move_to([4.8, .9, 0]); self.play(Write(e2)); self.fin(); self.clic()
        u = 1.15; B = [VGroup(Rectangle(width=u, height=1.1, color=ENCRE, stroke_width=3, fill_color='#C9D8F2', fill_opacity=1), T('10 %', 24, UN)).move_to([-5.2 + i * u, -1.5, 0]) for i in range(10)]; tot = VGroup(Brace(VGroup(*B), UP, color=UN, buff=.08), T('200 DH', 34, UN).move_to([0, -.35 + .05, 0])); tot[1].next_to(tot[0], UP, .02); self.play(LaggedStart(*[FadeIn(b) for b in B], lag_ratio=.12), run_time=1.6); self.play(FadeIn(tot)); d = [T('20', 28, ENCRE).move_to([-5.2 + i * u, -2.4, 0]) for i in range(10)]; self.play(LaggedStart(*[Write(x) for x in d], lag_ratio=.1), run_time=1.2); self.fin(); self.clic()
        g = VGroup(*B[8:], *d[8:]); self.play(*[b[0].animate.set_fill('#F3B9B4') for b in B[8:]]); self.play(g.animate.shift(DOWN * .9 + RIGHT * .3), FadeOut(tot), run_time=1.3); r = Tx(('200', UN), ('−', ENCRE), ('40', FAUX), ('=', ENCRE), ('160', JUSTE), s=52).move_to([-1.6, -3.35, 0]); self.play(Write(r)); self.fin()

class S18(Base):
    """12, 18, 9, 15 livres : les livres forment les barres, puis se regroupent."""
    def construct(self):
        V = [12, 18, 9, 15]; J = ['lundi', 'mardi', 'mercredi', 'jeudi']; C = [UN, DI, CE, TEAL_D]; h = .3; b0 = -2.6; X = [-4.2 + i * 2.6 for i in range(4)]; ax = VGroup(Line([-5.8, b0, 0], [5.8, b0, 0], color=ENCRE, stroke_width=5), Line([-5.8, b0, 0], [-5.8, 3.4, 0], color=ENCRE, stroke_width=5)); [ax.add(Line([-5.8, b0 + k * h, 0], [5.8, b0 + k * h, 0], color='#E3D8CC', stroke_width=2), T(k, 26).move_to([-6.3, b0 + k * h, 0])) for k in (5, 10, 15, 20)]; self.add(ax, *[T(j, 28, c).move_to([x, b0 - .4, 0]) for j, x, c in zip(J, X, C)])
        L_ = [[Rectangle(width=1.5, height=h * .92, color=c, stroke_width=2, fill_color=c, fill_opacity=.55).move_to([x, b0 + (k + .5) * h, 0]) for k in range(v)] for v, x, c in zip(V, X, C)]; self.clic(); self.play(*[LaggedStart(*[FadeIn(r, shift=DOWN * 1.2) for r in l], lag_ratio=.12) for l in L_], run_time=3); self.fin(); self.clic()
        y = b0 + 18 * h; g = DashedLine([X[1] - .75, y, 0], [-5.8, y, 0], color=FAUX, stroke_width=6); self.play(Create(g)); self.play(FadeIn(T('18', 40, DI).move_to([X[1], y + .4, 0]), scale=1.5)); self.play(*[FadeIn(T(v, 40, c).move_to([x, b0 + v * h + .4, 0])) for v, x, c in list(zip(V, X, C))[0:1] + list(zip(V, X, C))[2:]]); self.fin(); self.clic()
        self.clear(); w = .235; R = [VGroup(*[Rectangle(width=w, height=1, color=c, stroke_width=1.5, fill_color=c, fill_opacity=.55) for _ in range(v)]).arrange(RIGHT, buff=0) for v, c in zip(V, C)]; pos = [(-6.4, 2.4), (-6.4 + 12 * w, 2.4), (-6.4, .6), (-6.4 + 9 * w, .6)]; [r.move_to([x + v * w / 2, y, 0]) for r, (x, y), v in zip(R, pos, V)]; self.play(*[FadeIn(r, shift=RIGHT) for r in R], run_time=1.4); a, b = Tx(('12', UN), ('+', ENCRE), ('18', DI), ('=', ENCRE), ('30', JUSTE), s=46).move_to([4, 2.4, 0]), Tx(('9', CE), ('+', ENCRE), ('15', TEAL_D), ('=', ENCRE), ('24', JUSTE), s=46).move_to([4, .6, 0]); self.play(Write(a)); self.play(Write(b)); self.fin(); self.clic()
        g = VGroup(*R); w2 = 12.8 / 54; self.play(*[r.animate.move_to([-6.4 + (s + v / 2) * w2, -1.6, 0]) for r, s, v in zip(R, (0, 12, 30, 39), V)], run_time=1.8); br = Brace(g, DOWN, color=JUSTE); self.play(GrowFromCenter(br)); self.play(Write(T('30 + 24 = 54', 56, JUSTE).move_to([0, -3.2, 0]))); self.fin()
