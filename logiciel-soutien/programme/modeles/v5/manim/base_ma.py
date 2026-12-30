"""Outils des animations Manim de mathématiques : code couleur, matériel de numération, écriture. Une « section » = un clic de l'enseignant."""
from manim import *
import math
UN, DI, CE, MI, DX, CX = '#1F4FA3', '#C2571A', '#6B3FA0', '#A3246B', '#0E7C7B', '#8A6A00'      # unités, dizaines, centaines, mille, dixièmes, centièmes
JUSTE, FAUX, ENCRE, BRUN, OR, ORF, FOND, GRIS = '#1F7A3D', '#B3261E', '#2B211B', '#713D1C', '#FDE9B8', '#D4A21E', '#FFFEFB', '#8C8177'
config.background_color = FOND
PALE = {UN: '#C9D8F2', DI: '#F6D3BD', CE: '#DDCDF0', MI: '#F0C9DE', DX: '#C4E6E5', CX: '#EFE3B0'}
import sys as _s, os as _o; _s.path.insert(0, _o.path.join(_o.path.dirname(_o.path.abspath(__file__)), '..')); import langue as LG
POL = 'Liberation Sans'; POLAR = 'Noto Sans Arabic'
def T(t, s=44, c=ENCRE, gras=True):
    t = LG.tr(str(t)); ar = bool(LG.ARA.search(t))
    return Text('\u200e\u202b' + LG.bidi(t) + '\u202c' if ar else t, font=POLAR if ar else POL, font_size=s * (.92 if ar else 1), color=c, weight=BOLD if gras else NORMAL)
def Tx(*morceaux, s=44, buff=.24):
    """Écriture en plusieurs couleurs : (texte, couleur)…, tous posés sur la même ligne d'écriture. En arabe, une phrase va de droite à gauche ; un calcul reste de gauche à droite."""
    if LG.AR and any(not LG.neutre(a) for a, _ in morceaux):
        j = LG.tr('‖'.join(a for a, _ in morceaux), False); P = j.split('‖') if LG.ARA.search(j) and j.count('‖') == len(morceaux) - 1 else [LG.tr(a) for a, _ in morceaux]
        morceaux = [('؟' if a == '?' and k == len(P) - 1 else a, c) for k, (a, (_, c)) in enumerate(zip(P, morceaux))]
    v = VGroup(*[T(a, s, c) for a, c in morceaux]).arrange(RIGHT, buff=buff); bas = 0
    if any(LG.ARA.search(a) for a, _ in morceaux):
        x = v.get_right()[0]; i = 0; op = lambda t: not t.strip() or t.strip() in '=:+−×÷<>≈→,.?؟'
        while i < len(v):                      # de droite à gauche ; une suite de nombres et de signes reste de gauche à droite
            j = i + 1
            if not LG.ARA.search(morceaux[i][0]) and not op(morceaux[i][0]):
                while j < len(v) and not LG.ARA.search(morceaux[j][0]): j += 1
                while j > i + 1 and op(morceaux[j - 1][0]): j -= 1
            g = VGroup(*v[i:j]); g.shift(RIGHT * (x - g.get_right()[0])); x = g.get_left()[0] - buff; i = j
    for m, (a, _) in zip(v, morceaux): m.shift(UP * (bas - m[0].get_bottom()[1])) if a[0].isdigit() and not LG.ARA.search(a) else m.shift(UP * (T('0', s).height / 2 - m.get_center()[1]))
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
