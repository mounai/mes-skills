"""Outils des animations Manim de mathématiques : code couleur, matériel de numération, écriture. Une « section » = un clic de l'enseignant."""
from manim import *
import math
UN, DI, CE, MI, DX, CX = '#1F4FA3', '#C2571A', '#6B3FA0', '#A3246B', '#0E7C7B', '#8A6A00'      # unités, dizaines, centaines, mille, dixièmes, centièmes
JUSTE, FAUX, ENCRE, BRUN, OR, ORF, FOND, GRIS = '#1F7A3D', '#B3261E', '#2B211B', '#713D1C', '#FDE9B8', '#D4A21E', '#FFFEFB', '#8C8177'
config.background_color = FOND
PALE = {UN: '#C9D8F2', DI: '#F6D3BD', CE: '#DDCDF0', MI: '#F0C9DE', DX: '#C4E6E5', CX: '#EFE3B0'}
def T(t, s=44, c=ENCRE, gras=True): return Text(str(t), font='Liberation Sans', font_size=s, color=c, weight=BOLD if gras else NORMAL)
def Tx(*morceaux, s=44, buff=.24):
    """Écriture en plusieurs couleurs : (texte, couleur)…, tous posés sur la même ligne d'écriture."""
    v = VGroup(*[T(a, s, c) for a, c in morceaux]).arrange(RIGHT, buff=buff); bas = 0
    for m, (a, _) in zip(v, morceaux): m.shift(UP * (bas - m[0].get_bottom()[1])) if a[0].isdigit() else m.shift(UP * (T('0', s).height / 2 - m.get_center()[1]))
    return v.center()
def frac(n, d, s=44, c=ENCRE): a, b = T(n, s, c if c in (JUSTE, FAUX) else UN), T(d, s, FAUX); l = Line(LEFT * .32 * len(str(d)), RIGHT * .32 * len(str(d)), color=ENCRE, stroke_width=5); return VGroup(a, l, b).arrange(DOWN, buff=.1)
def case(w, h, f=WHITE, c=BRUN, ep=3, r=.15): return RoundedRectangle(width=w, height=h, corner_radius=r, color=c, stroke_width=ep, fill_color=f, fill_opacity=1)
U = .24
def unite(c=UN): return Square(U, color=c, stroke_width=1.6, fill_color=PALE[c], fill_opacity=1)
def barre(c=DI): return VGroup(*[Square(U, color=c, stroke_width=1.6, fill_color=PALE[c], fill_opacity=1) for _ in range(10)]).arrange(DOWN, buff=0)
def plaque(c=CE):
    v = VGroup(Square(10 * U, color=c, stroke_width=3, fill_color=PALE[c], fill_opacity=1)); h = 5 * U
    for i in range(1, 10): v.add(Line([-h, -h + i * U, 0], [h, -h + i * U, 0], color=c, stroke_width=1.2), Line([-h + i * U, -h, 0], [-h + i * U, h, 0], color=c, stroke_width=1.2))
    return v
def crayon(c=DI):
    p = VGroup(Rectangle(width=.16, height=.62, color=ENCRE, stroke_width=1.5, fill_color=c, fill_opacity=1), Polygon([-.08, .31, 0], [.08, .31, 0], [0, .52, 0], color=ENCRE, stroke_width=1.5, fill_color='#F3D9B1', fill_opacity=1), Rectangle(width=.16, height=.1, color=ENCRE, stroke_width=1.5, fill_color='#E58C8C', fill_opacity=1).shift(DOWN * .36)); return p
class Base(Scene):
    n = 0
    def clic(self): self.n += 1; self.next_section(str(self.n))
    def fin(self): self.wait(.4)
    def secoue(self, m, c=FAUX): self.play(Wiggle(m, scale_value=1.06, rotation_angle=.03 * TAU), run_time=.9)
    def entetes(self, noms, xs, cs, y=3.55, ws=None):
        g = VGroup()
        for i, (t, x, c) in enumerate(zip(noms, xs, cs)): w = ws[i] if ws else 3.6; g.add(VGroup(RoundedRectangle(width=w, height=.62, corner_radius=.2, color=c, fill_color=c, fill_opacity=1, stroke_width=0).move_to([x, y, 0]), T(t, 30, WHITE).move_to([x, y, 0])))
        self.add(g); return g
def pose(objs, x, y, cols, dx, dy):
    """Place des objets en grille, à partir du coin haut gauche."""
    for i, o in enumerate(objs): o.move_to([x + (i % cols) * dx, y - (i // cols) * dy, 0])
    return objs
