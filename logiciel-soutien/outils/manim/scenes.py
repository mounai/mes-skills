"""Animations pédagogiques de mathématiques (Manim Community 0.19+).
Une scène par clé de data/animations.js. Rendu : outils/manim/rendre.sh (720p, 24 i/s).
Texte en français, police DejaVu Sans, palette du logiciel (vert maths, accent orange).
"""
from manim import *

VERT = "#137A4B"; FONCE = "#0B4D2F"; ORANGE = "#F08A3C"; BLEU = "#3B82F6"; CREME = "#FFFBF2"; ENCRE = "#15232A"
config.background_color = CREME
POLICE = "DejaVu Sans"


def T(txt, taille=36, couleur=ENCRE, **kw):
    return Text(txt, font=POLICE, font_size=taille, color=couleur, **kw)


class Base(Scene):
    titre = ""

    def entete(self):
        t = T(self.titre, 40, FONCE, weight=BOLD).to_edge(UP, buff=0.4)
        self.play(FadeIn(t, shift=DOWN * 0.3), run_time=0.8)
        return t

    def fin(self, txt):
        b = RoundedRectangle(corner_radius=0.2, width=11, height=1.1, fill_color=VERT, fill_opacity=1, stroke_width=0).to_edge(DOWN, buff=0.4)
        m = T(txt, 30, WHITE)
        if m.width > 10.4:
            m.scale_to_fit_width(10.4)
        m.move_to(b)
        self.play(FadeIn(b, shift=UP * 0.2), Write(m), run_time=1.2)
        self.wait(2)


def colonnes(chiffres, x0, y, pas=0.9, couleur=ENCRE, taille=56):
    g = VGroup()
    for i, c in enumerate(chiffres):
        g.add(T(c, taille, couleur).move_to([x0 + i * pas, y, 0]))
    return g


class AdditionRetenue(Base):
    titre = "L'addition posée avec retenue"

    def construct(self):
        self.entete()
        a = colonnes("2458", -1.6, 1.4); b = colonnes("+1367", -2.5, 0.4); trait = Line([-2.7, -0.2, 0], [1.6, -0.2, 0], color=ENCRE)
        self.play(FadeIn(a), FadeIn(b), Create(trait))
        res = "3825"; ret = {3: "1", 2: "1"}
        for k in [3, 2, 1, 0]:
            cadre = SurroundingRectangle(VGroup(a[k], b[k + 1]), color=ORANGE, buff=0.15)
            self.play(Create(cadre), run_time=0.5)
            r = T(res[k], 56, VERT).move_to([-1.6 + k * 0.9, -0.9, 0])
            self.play(Write(r), run_time=0.6)
            if k in ret:
                rr = T("1", 30, ORANGE).move_to([-1.6 + (k - 1) * 0.9, 2.2, 0])
                self.play(FadeIn(rr, shift=UP * 0.6), run_time=0.6)
            self.play(FadeOut(cadre), run_time=0.3)
        self.fin("8 + 7 = 15 : j'écris 5, je retiens 1 dizaine")


class SoustractionEmprunt(Base):
    titre = "Casser une dizaine pour soustraire"

    def construct(self):
        self.entete()
        diz = VGroup(*[Rectangle(width=0.35, height=2, fill_color=BLEU, fill_opacity=0.8, stroke_color=FONCE) for _ in range(5)]).arrange(RIGHT, buff=0.15).shift(LEFT * 3)
        uni = VGroup(*[Square(0.35, fill_color=ORANGE, fill_opacity=0.9, stroke_color=FONCE) for _ in range(2)]).arrange(RIGHT, buff=0.1).next_to(diz, RIGHT, buff=0.8)
        lab = T("52 − 38", 44).to_edge(RIGHT, buff=1).shift(UP)
        self.play(FadeIn(diz), FadeIn(uni), Write(lab))
        q = T("2 − 8 : impossible !", 32, ORANGE).next_to(lab, DOWN)
        self.play(Write(q))
        petits = VGroup(*[Square(0.35, fill_color=ORANGE, fill_opacity=0.9, stroke_color=FONCE) for _ in range(10)]).arrange_in_grid(2, 5, buff=0.08).next_to(uni, DOWN, buff=0.4)
        self.play(ReplacementTransform(diz[-1], petits), run_time=1.5)
        q2 = T("12 − 8 = 4", 36, VERT).next_to(q, DOWN)
        self.play(Write(q2))
        self.play(FadeOut(VGroup(*petits[:6])), FadeOut(VGroup(*uni[:2])), run_time=1)
        q3 = T("4 dizaines − 3 dizaines = 1", 32, VERT).next_to(q2, DOWN)
        self.play(Write(q3), FadeOut(VGroup(*diz[:3])))
        self.fin("52 − 38 = 14 : j'ai cassé 1 dizaine en 10 unités")


class MultiplicationPosee(Base):
    titre = "La multiplication posée"

    def construct(self):
        self.entete()
        a = colonnes("125", -0.7, 1.4); b = colonnes("×4", -0.7 + 0.9, 0.4); trait = Line([-1.8, -0.2, 0], [1.6, -0.2, 0], color=ENCRE)
        self.play(FadeIn(a), FadeIn(b), Create(trait))
        etapes = [(2, "4 × 5 = 20 : j'écris 0, je retiens 2", "0", "2"), (1, "4 × 2 = 8, + 2 = 10 : j'écris 0, je retiens 1", "0", "1"), (0, "4 × 1 = 4, + 1 = 5", "5", None)]
        for k, txt, ch, ret in etapes:
            e = T(txt, 28, FONCE).to_edge(DOWN, buff=1.8)
            self.play(Indicate(a[k], color=ORANGE), FadeIn(e), run_time=0.8)
            self.play(Write(T(ch, 56, VERT).move_to([-0.7 + k * 0.9, -0.9, 0])), run_time=0.6)
            if ret:
                self.play(FadeIn(T(ret, 30, ORANGE).move_to([-0.7 + (k - 1) * 0.9, 2.2, 0]), shift=UP * 0.5), run_time=0.5)
            self.play(FadeOut(e), run_time=0.3)
        self.fin("125 × 4 = 500 : je multiplie, puis j'ajoute la retenue")


class DivisionPartage(Base):
    titre = "Partager en parts égales"

    def construct(self):
        self.entete()
        jet = VGroup(*[Circle(0.16, fill_color=ORANGE, fill_opacity=1, stroke_width=0) for _ in range(29)]).arrange_in_grid(3, 10, buff=0.12).shift(UP * 1.2)
        boites = VGroup(*[RoundedRectangle(corner_radius=0.1, width=2.2, height=1.6, color=VERT) for _ in range(4)]).arrange(RIGHT, buff=0.4).shift(DOWN * 1.2)
        self.play(FadeIn(jet), Create(boites))
        self.play(Write(T("29 dattes pour 4 enfants", 30).next_to(jet, UP)))
        for i in range(28):
            b = boites[i % 4]; tour = i // 4
            self.play(jet[i].animate.move_to(b.get_center() + LEFT * 0.75 + RIGHT * (tour % 4) * 0.5 + UP * (0.35 - (tour // 4) * 0.6)), run_time=0.12)
        self.play(Indicate(jet[28], color=VERT, scale_factor=1.6))
        self.fin("29 = 4 × 7 + 1 : 7 chacun, il en reste 1 (1 < 4)")


class DivisionPosee(Base):
    titre = "La division posée"

    def construct(self):
        self.entete()
        dv = T("845", 56).move_to([-2, 1.4, 0]); d = T("5", 56).move_to([0.6, 1.4, 0])
        pot = VGroup(Line([0, 2, 0], [0, 0.9, 0], color=ENCRE), Line([0, 0.9, 0], [2, 0.9, 0], color=ENCRE))
        self.play(Write(dv), Write(d), Create(pot))
        lignes = [("8 ÷ 5 = 1, reste 3", "1"), ("j'abaisse 4 : 34 ÷ 5 = 6, reste 4", "16"), ("j'abaisse 5 : 45 ÷ 5 = 9, reste 0", "169")]
        q = None
        for txt, quo in lignes:
            e = T(txt, 30, FONCE).move_to([0, -1, 0])
            nq = T(quo, 56, VERT).move_to([0.9 + 0.15 * len(quo), 0.4, 0])
            self.play(FadeIn(e), (ReplacementTransform(q, nq) if q else Write(nq)), run_time=1)
            q = nq
            self.wait(0.6); self.play(FadeOut(e), run_time=0.3)
        self.fin("845 ÷ 5 = 169 ; vérification : 5 × 169 = 845")


class FractionBande(Base):
    titre = "Une fraction sur une bande"

    def construct(self):
        self.entete()
        bande = Rectangle(width=10, height=1.2, color=FONCE).shift(UP * 0.6)
        self.play(Create(bande))
        parts = VGroup(*[Rectangle(width=2.5, height=1.2, color=FONCE) for _ in range(4)]).arrange(RIGHT, buff=0).move_to(bande)
        self.play(ReplacementTransform(bande, parts))
        self.play(Write(T("4 parts égales", 30, FONCE).next_to(parts, DOWN)))
        for i in range(3):
            self.play(parts[i].animate.set_fill(ORANGE, 0.85), run_time=0.5)
        f = VGroup(T("3", 60, ORANGE), Line(LEFT * 0.5, RIGHT * 0.5, color=ENCRE), T("4", 60, FONCE)).arrange(DOWN, buff=0.1).shift(DOWN * 1.8)
        self.play(Write(f))
        self.fin("En bas : 4 parts égales. En haut : 3 parts prises")


class FractionsEgales(Base):
    titre = "Des fractions égales"

    def construct(self):
        self.entete()
        lignes = VGroup()
        for n in [2, 4, 8]:
            g = VGroup(*[Rectangle(width=8 / n, height=0.8, color=FONCE) for _ in range(n)]).arrange(RIGHT, buff=0)
            for i in range(n // 2):
                g[i].set_fill(ORANGE, 0.85)
            lab = T("%d/%d" % (n // 2, n), 34, FONCE).next_to(g, LEFT, buff=0.4)
            lignes.add(VGroup(lab, g))
        lignes.arrange(DOWN, buff=0.5, aligned_edge=RIGHT).shift(DOWN * 0.2)
        for l in lignes:
            self.play(FadeIn(l, shift=RIGHT * 0.3), run_time=0.8)
        trait = DashedLine(lignes[0][1][0].get_right() + UP * 0.6, lignes[2][1][3].get_right() + DOWN * 0.6, color=VERT, stroke_width=6)
        self.play(Create(trait))
        self.fin("1/2 = 2/4 = 4/8 : même longueur coloriée")


class FractionDeFraction(Base):
    titre = "Prendre une fraction d'une fraction"

    def construct(self):
        self.entete()
        r = VGroup(*[Rectangle(width=2, height=3, color=FONCE) for _ in range(4)]).arrange(RIGHT, buff=0)
        for i in range(3):
            r[i].set_fill(BLEU, 0.5)
        self.play(FadeIn(r)); self.play(Write(T("3/4 de la bande", 30, BLEU).next_to(r, UP)))
        h = VGroup(*[Line(r.get_left() + UP * (1.5 - k), r.get_right() + UP * (1.5 - k), color=FONCE) for k in [1, 2]])
        self.play(Create(h))
        zone = Rectangle(width=6, height=2, fill_color=ORANGE, fill_opacity=0.7, stroke_width=0).align_to(r, LEFT).align_to(r, DOWN)
        self.play(FadeIn(zone))
        self.play(Write(T("2/3 de 3/4 = 6/12 = 1/2", 36, FONCE).next_to(r, DOWN)))
        self.fin("Numérateurs × numérateurs, dénominateurs × dénominateurs")


class FractionQuantite(Base):
    titre = "Calculer 3/4 de 24"

    def construct(self):
        self.entete()
        jet = VGroup(*[Circle(0.18, fill_color=BLEU, fill_opacity=1, stroke_width=0) for _ in range(24)]).arrange_in_grid(4, 6, buff=0.2)
        self.play(FadeIn(jet))
        groupes = VGroup(*[VGroup(*jet[i * 6:(i + 1) * 6]) for i in range(4)])
        self.play(groupes.animate.arrange(RIGHT, buff=0.8))
        self.play(*[Create(SurroundingRectangle(g, color=FONCE)) for g in groupes])
        self.play(Write(T("24 ÷ 4 = 6", 34).to_edge(DOWN, buff=2)))
        self.play(*[g.animate.set_color(ORANGE) for g in groupes[:3]])
        self.fin("3 groupes de 6 : 3/4 de 24 = 18")


class DecimauxDroite(Base):
    titre = "Zoom sur la droite graduée"

    def construct(self):
        self.entete()
        d = NumberLine(x_range=[3, 4, 0.1], length=11, include_numbers=False, color=ENCRE).shift(UP * 0.5)
        labs = VGroup(*[T(("%.1f" % (3 + k / 10)).replace(".", ","), 22).next_to(d.n2p(3 + k / 10), DOWN) for k in range(0, 11, 2)])
        self.play(Create(d), FadeIn(labs))
        z = SurroundingRectangle(VGroup(Dot(d.n2p(3.1)), Dot(d.n2p(3.2))), color=ORANGE)
        self.play(Create(z))
        d2 = NumberLine(x_range=[3.1, 3.2, 0.01], length=11, color=VERT).shift(DOWN * 1.8)
        l2 = VGroup(T("3,1", 24).next_to(d2.n2p(3.1), DOWN), T("3,15", 24, ORANGE).next_to(d2.n2p(3.15), DOWN), T("3,2", 24).next_to(d2.n2p(3.2), DOWN))
        self.play(TransformFromCopy(z, d2), run_time=1.2); self.play(FadeIn(l2))
        self.play(Indicate(l2[1], color=ORANGE))
        self.fin("Entre deux dixièmes, il y a 10 centièmes")


class DecimauxVirgule(Base):
    titre = "La virgule et les rangs"

    def construct(self):
        self.entete()
        e = T("12,75 × 6", 48).shift(UP * 1.6)
        self.play(Write(e))
        s = T("1 275 × 6 = 7 650", 44, BLEU)
        self.play(TransformFromCopy(e, s))
        c = T("12,75 : 2 chiffres après la virgule", 32, ORANGE).shift(DOWN * 1.1)
        self.play(FadeIn(c))
        r = T("76,50", 60, VERT).shift(DOWN * 2.2)
        self.play(Write(r))
        self.fin("Résultat : 2 chiffres après la virgule → 76,50")


class ProportionnaliteTableau(Base):
    titre = "Le tableau de proportionnalité"

    def construct(self):
        self.entete()
        t = Table([["1", "3", "5"], ["8", "24", "40"]], row_labels=[T("Masse (kg)", 26), T("Prix (DH)", 26)], include_outer_lines=True, element_to_mobject=lambda x: T(x, 34), line_config={"color": FONCE}).scale(0.9)
        self.play(Create(t))
        for c in range(3):
            a = t.get_cell((1, c + 2)); b = t.get_cell((2, c + 2))
            fl = CurvedArrow(a.get_right() + RIGHT * 0.1, b.get_right() + RIGHT * 0.1, color=ORANGE, angle=-PI / 2)
            self.play(Create(fl), Write(T("× 8", 26, ORANGE).next_to(fl, RIGHT, buff=0.05)), run_time=0.7)
        self.fin("On multiplie toujours par le même nombre : × 8")


class PourcentageGrille(Base):
    titre = "Le pourcentage sur une grille de 100"

    def construct(self):
        self.entete()
        g = VGroup(*[Square(0.42, stroke_color=FONCE, stroke_width=1.5) for _ in range(100)]).arrange_in_grid(10, 10, buff=0).shift(LEFT * 2.5 + DOWN * 0.3)
        self.play(FadeIn(g))
        self.play(LaggedStart(*[g[i].animate.set_fill(ORANGE, 0.9) for i in range(100) if (i % 10) < 5 and i < 50], lag_ratio=0.02), run_time=2)
        lab = T("25 cases sur 100\n= 25 %\n= le quart", 36, FONCE).shift(RIGHT * 3.2)
        self.play(Write(lab))
        self.fin("25 % de 240 DH = 240 ÷ 4 = 60 DH")


class EchelleZoom(Base):
    titre = "De la carte à la réalité"

    def construct(self):
        self.entete()
        carte = Line(LEFT * 1, RIGHT * 1, color=BLEU, stroke_width=10).shift(UP * 1.2 + LEFT * 3)
        self.play(Create(carte), Write(T("1 cm sur la carte", 28, BLEU).next_to(carte, DOWN)))
        reel = Line(LEFT * 5, RIGHT * 5, color=VERT, stroke_width=10).shift(DOWN * 1)
        self.play(TransformFromCopy(carte, reel), run_time=1.5)
        self.play(Write(T("100 000 cm = 1 km en réalité", 30, VERT).next_to(reel, DOWN)))
        self.fin("Échelle 1/100 000 : je multiplie par 100 000 puis je convertis")


class VitesseTrajet(Base):
    titre = "Distance, vitesse et durée"

    def construct(self):
        self.entete()
        route = NumberLine(x_range=[0, 180, 60], length=11, include_numbers=False, color=ENCRE)
        labs = VGroup(*[T("%d km" % (k * 60), 24).next_to(route.n2p(k * 60), DOWN) for k in range(4)])
        self.play(Create(route), FadeIn(labs))
        car = RoundedRectangle(corner_radius=0.1, width=0.8, height=0.4, fill_color=ORANGE, fill_opacity=1, stroke_width=0).next_to(route.n2p(0), UP)
        self.play(FadeIn(car))
        for h in range(1, 4):
            self.play(car.animate.next_to(route.n2p(h * 60), UP), run_time=1)
            self.play(FadeIn(T("%d h" % h, 26, VERT).next_to(route.n2p(h * 60), UP, buff=0.7)), run_time=0.4)
        self.fin("60 km/h pendant 3 h : d = 60 × 3 = 180 km")


class ConversionTableau(Base):
    titre = "Le tableau de conversion"

    def construct(self):
        self.entete()
        u = ["km", "hm", "dam", "m", "dm", "cm", "mm"]
        t = Table([["", "", "", "", "", "", ""]], col_labels=[T(x, 26) for x in u], include_outer_lines=True, element_to_mobject=lambda x: T(x, 34), line_config={"color": FONCE}).scale(0.9)
        self.play(Create(t))
        vals = [("3", 4, ENCRE), ("5", 5, ENCRE), ("0", 6, ORANGE)]
        for ch, col, c in vals:
            self.play(Write(T(ch, 40, c).move_to(t.get_cell((2, col)))), run_time=0.6)
        self.play(Write(T("3,5 m = 350 cm", 40, VERT).next_to(t, DOWN, buff=0.6)))
        self.fin("Je complète par des 0 jusqu'à la nouvelle unité")


class DureesHorloge(Base):
    titre = "Ajouter une durée"

    def construct(self):
        self.entete()
        frise = NumberLine(x_range=[0, 120, 15], length=11, include_numbers=False, color=ENCRE)
        lab = VGroup(T("14 h 45", 24).next_to(frise.n2p(0), DOWN), T("15 h", 24).next_to(frise.n2p(15), DOWN), T("16 h", 24).next_to(frise.n2p(75), DOWN), T("16 h 20", 24, VERT).next_to(frise.n2p(95), DOWN))
        self.play(Create(frise), FadeIn(lab))
        b1 = ArcBetweenPoints(frise.n2p(0), frise.n2p(15), angle=-PI / 2, color=ORANGE); b2 = ArcBetweenPoints(frise.n2p(15), frise.n2p(75), angle=-PI / 2, color=ORANGE); b3 = ArcBetweenPoints(frise.n2p(75), frise.n2p(95), angle=-PI / 2, color=ORANGE)
        for b, t in [(b1, "15 min"), (b2, "1 h"), (b3, "20 min")]:
            self.play(Create(b), FadeIn(T(t, 24, ORANGE).next_to(b, UP, buff=0.1)), run_time=0.8)
        self.fin("14 h 45 + 1 h 35 = 16 h 20 (bonds jusqu'aux heures rondes)")


class PerimetreContour(Base):
    titre = "Le périmètre se déroule"

    def construct(self):
        self.entete()
        r = Rectangle(width=4.8, height=2.8, color=BLEU, stroke_width=8).shift(UP * 0.7)
        self.play(Create(r))
        self.play(Write(T("12 m", 28).next_to(r, UP)), Write(T("7 m", 28).next_to(r, RIGHT)))
        ligne = Line(LEFT * 5.2, RIGHT * 5.2, color=ORANGE, stroke_width=8).shift(DOWN * 2)
        self.play(TransformFromCopy(r, ligne), run_time=2)
        self.play(Write(T("12 + 7 + 12 + 7 = 38 m", 32, VERT).next_to(ligne, UP, buff=0.2)))
        self.fin("Périmètre du rectangle : (L + l) × 2")


class AirePavage(Base):
    titre = "Paver un rectangle"

    def construct(self):
        self.entete()
        g = VGroup(*[Square(0.6, stroke_color=FONCE, fill_color=BLEU, fill_opacity=0.35) for _ in range(48)]).arrange_in_grid(6, 8, buff=0)
        self.play(LaggedStart(*[FadeIn(c) for c in g[:8]], lag_ratio=0.1))
        self.play(Write(T("8 carrés par rangée", 28, FONCE).next_to(g, UP)))
        self.play(LaggedStart(*[FadeIn(c) for c in g[8:]], lag_ratio=0.02), run_time=2)
        self.play(Write(T("6 rangées", 28, FONCE).next_to(g, LEFT)))
        self.fin("Aire = 8 × 6 = 48 m²")


class AireTriangle(Base):
    titre = "Le triangle, moitié du rectangle"

    def construct(self):
        self.entete()
        r = Rectangle(width=6, height=3.6, color=FONCE).shift(DOWN * 0.2)
        tri = Polygon(r.get_corner(DL), r.get_corner(DR), r.get_corner(UR), fill_color=ORANGE, fill_opacity=0.8, stroke_color=FONCE)
        self.play(Create(r)); self.play(FadeIn(tri))
        self.play(Write(T("base", 26).next_to(r, DOWN)), Write(T("hauteur", 26).next_to(r, RIGHT)))
        copie = tri.copy().set_fill(BLEU, 0.6)
        self.play(Rotate(copie, PI, about_point=r.get_center()), run_time=1.5)
        self.fin("Aire du triangle = (base × hauteur) ÷ 2")


class AireTrapeze(Base):
    titre = "Deux trapèzes font un parallélogramme"

    def construct(self):
        self.entete()
        tr = Polygon([-4, -1, 0], [0, -1, 0], [-1, 1, 0], [-3, 1, 0], fill_color=ORANGE, fill_opacity=0.8, stroke_color=FONCE)
        self.play(FadeIn(tr)); self.play(Write(T("B", 28).next_to(tr, DOWN)), Write(T("b", 28).next_to(tr, UP)))
        c = tr.copy().set_fill(BLEU, 0.6)
        self.play(Rotate(c, PI, about_point=[-0.5, 0, 0]), run_time=1.5)
        self.play(Write(T("base = B + b", 32, VERT).to_edge(DOWN, buff=1.8)))
        self.fin("Aire du trapèze = (B + b) × h ÷ 2")


class CercleDeroule(Base):
    titre = "Dérouler un cercle"

    def construct(self):
        self.entete()
        sol = Line(LEFT * 6, RIGHT * 6, color=ENCRE).shift(DOWN * 1.5)
        c = Circle(radius=0.8, color=BLEU, stroke_width=8).move_to([-5, -0.7, 0])
        diam = Line(c.get_left(), c.get_right(), color=ORANGE)
        self.play(Create(sol), Create(c), Create(diam))
        trace = Line([-5, -1.5, 0], [-5 + 2 * PI * 0.8, -1.5, 0], color=BLEU, stroke_width=10)
        self.play(c.animate.shift(RIGHT * 2 * PI * 0.8), Create(trace), FadeOut(diam), run_time=2.5, rate_func=linear)
        for k in range(3):
            self.play(FadeIn(Line([-5 + k * 1.6, -1.9, 0], [-5 + (k + 1) * 1.6, -1.9, 0], color=ORANGE, stroke_width=8)), run_time=0.4)
        self.play(Write(T("Périmètre ≈ 3,14 × diamètre", 32, VERT).shift(UP * 1)))
        self.fin("P = d × 3,14 ; A = r × r × 3,14")


class VolumeCubes(Base):
    titre = "Remplir un pavé de cubes"

    def construct(self):
        self.entete()
        couches = VGroup()
        for h in range(3):
            couche = VGroup(*[Square(0.55, fill_color=[BLEU, ORANGE, VERT][h], fill_opacity=0.7, stroke_color=FONCE) for _ in range(12)]).arrange_in_grid(3, 4, buff=0).shift(LEFT * 3 + RIGHT * h * 0.35 + UP * h * 0.35)
            couches.add(couche)
        self.play(FadeIn(couches[0])); self.play(Write(T("1 couche = 4 × 3 = 12 cubes", 28).to_edge(RIGHT).shift(UP * 1.5)))
        self.play(FadeIn(couches[1], shift=UP * 0.3)); self.play(FadeIn(couches[2], shift=UP * 0.3))
        self.play(Write(T("3 couches", 28).to_edge(RIGHT).shift(UP * 0.8)))
        self.fin("V = 4 × 3 × 3 = 36 cubes")


class Angles(Base):
    titre = "Angles et droites"

    def construct(self):
        self.entete()
        o = ORIGIN + DOWN * 1
        a = Line(o, o + RIGHT * 3, color=ENCRE, stroke_width=6)
        b = Line(o, o + RIGHT * 3, color=ORANGE, stroke_width=6)
        self.play(Create(a), Create(b))
        ang = ValueTracker(0)
        b.add_updater(lambda m: m.put_start_and_end_on(o, o + 3 * np.array([np.cos(ang.get_value()), np.sin(ang.get_value()), 0])))
        self.play(ang.animate.set_value(PI / 6), run_time=1); self.play(Write(T("aigu", 30, BLEU).shift(RIGHT * 4 + UP * 1)))
        self.play(ang.animate.set_value(PI / 2), run_time=1)
        eq = Polygon(o, o + RIGHT * 0.6, o + RIGHT * 0.6 + UP * 0.6, o + UP * 0.6, color=VERT)
        self.play(Create(eq), Write(T("droit (90°)", 30, VERT).shift(RIGHT * 4)))
        self.play(ang.animate.set_value(2 * PI / 3), run_time=1); self.play(Write(T("obtus", 30, ORANGE).shift(RIGHT * 4 + DOWN * 1)))
        b.clear_updaters()
        self.fin("Aigu < droit (90°) < obtus ; je vérifie avec l'équerre")


class SchemaBarres(Base):
    titre = "Le schéma en barres"

    def construct(self):
        self.entete()
        achat = Rectangle(width=6, height=0.8, fill_color=BLEU, fill_opacity=0.6, stroke_color=FONCE).shift(UP * 1.6 + LEFT * 1.5)
        vente = Rectangle(width=8, height=0.8, fill_color=VERT, fill_opacity=0.6, stroke_color=FONCE).align_to(achat, LEFT).shift(DOWN * 0.1)
        self.play(FadeIn(achat), Write(T("achat : 1 800 DH", 26).move_to(achat)))
        self.play(FadeIn(vente), Write(T("vente : 2 400 DH", 26).move_to(vente)))
        ecart = Brace(Line([achat.get_right()[0], vente.get_bottom()[1], 0], vente.get_corner(DR)), DOWN, color=ORANGE)
        self.play(Create(ecart), Write(T("bénéfice = ?", 28, ORANGE).next_to(ecart, DOWN)))
        self.fin("Question intermédiaire, puis question finale : 2 400 − 1 800 = 600")


class DiagrammeBarres(Base):
    titre = "Construire un diagramme en barres"

    def construct(self):
        self.entete()
        ax = Axes(x_range=[0, 5, 1], y_range=[0, 10, 2], x_length=8, y_length=4.5, axis_config={"color": ENCRE}).shift(DOWN * 0.4)
        graduations = VGroup(*[T(str(k), 22).next_to(ax.c2p(0, k), LEFT) for k in range(0, 11, 2)])
        self.play(Create(ax), FadeIn(graduations))
        vals = [("Orange", 8), ("Banane", 5), ("Pomme", 7), ("Datte", 4)]
        for i, (nom, v) in enumerate(vals):
            b = Rectangle(width=1, height=0.001, fill_color=[ORANGE, "#E2A600", VERT, "#8A4F1D"][i], fill_opacity=0.9, stroke_width=0).move_to(ax.c2p(i + 1, 0), aligned_edge=DOWN)
            self.add(b)
            self.play(b.animate.stretch_to_fit_height(ax.c2p(0, v)[1] - ax.c2p(0, 0)[1]).move_to(ax.c2p(i + 1, 0), aligned_edge=DOWN), FadeIn(T(nom, 22).next_to(ax.c2p(i + 1, 0), DOWN)), run_time=0.7)
        self.fin("La plus haute barre : l'orange (8 élèves)")


class MoyenneEgaliser(Base):
    titre = "La moyenne : égaliser"

    def construct(self):
        self.entete()
        vals = [12, 15, 9, 14]
        barres = VGroup(*[VGroup(*[Rectangle(width=0.7, height=0.22, fill_color=BLEU, fill_opacity=0.8, stroke_width=0.5, stroke_color=WHITE) for _ in range(v)]).arrange(UP, buff=0) for v in vals]).arrange(RIGHT, buff=1, aligned_edge=DOWN).shift(DOWN * 0.3)
        labs = VGroup(*[T(str(v), 26).next_to(b, DOWN) for v, b in zip(vals, barres)])
        self.play(FadeIn(barres), FadeIn(labs))
        moy = DashedLine(barres.get_left() + LEFT * 0.3, barres.get_right() + RIGHT * 0.3, color=ORANGE).move_to([0, barres.get_bottom()[1] + 12.5 * 0.22, 0])
        self.play(Create(moy))
        self.play(Write(T("50 ÷ 4 = 12,5", 34, VERT).to_edge(RIGHT, buff=0.8)))
        self.fin("Moyenne = somme ÷ nombre de valeurs")


SCENES = {
    "addition-retenue": AdditionRetenue, "soustraction-emprunt": SoustractionEmprunt, "multiplication-posee": MultiplicationPosee,
    "division-partage": DivisionPartage, "division-posee": DivisionPosee, "fraction-bande": FractionBande, "fractions-egales": FractionsEgales,
    "fraction-de-fraction": FractionDeFraction, "fraction-quantite": FractionQuantite, "decimaux-droite": DecimauxDroite,
    "decimaux-virgule": DecimauxVirgule, "proportionnalite-tableau": ProportionnaliteTableau, "pourcentage-grille": PourcentageGrille,
    "echelle-zoom": EchelleZoom, "vitesse-trajet": VitesseTrajet, "conversion-tableau": ConversionTableau, "durees-horloge": DureesHorloge,
    "perimetre-contour": PerimetreContour, "aire-pavage": AirePavage, "aire-triangle": AireTriangle, "aire-trapeze": AireTrapeze,
    "cercle-deroule": CercleDeroule, "volume-cubes": VolumeCubes, "angles": Angles, "schema-barres": SchemaBarres,
    "diagramme-barres": DiagrammeBarres, "moyenne-egaliser": MoyenneEgaliser,
}
