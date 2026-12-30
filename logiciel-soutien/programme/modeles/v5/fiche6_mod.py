"""Pages de matériel des modules : bandes pour triangles, rapporteur, patrons, aires, monnaie."""
from ma_fiches import *
import math
def page(m, L, T, grille):
    B = lambda x, y, w, h, t='', pt=14, f=BL, tir=False, nom='Case': L.forme('rect', x, y, w, h, f, NOIR, t, pt, True, al='c', tirets=tir, marge=(0, 0), nom=nom)
    if m == 'tiges':
        T('Découpe les bandes. Forme des triangles : les bouts se touchent. Note tes essais.'); y = 48
        for c, n in ((3, 3), (4, 3), (5, 3), (6, 2), (8, 2), (10, 1)):
            for j in range(n): B(12 + j * (c * 10 + 3), y, c * 10, 11, f'{c} cm', 13, nom=f'Bande {c} cm')
            y += 14
        L.exo(136, 1, 'Est-ce un triangle ? Quel nom ?', 'p-stylo'); grille(12, 146, 186, 11, [['3 bandes', 'triangle : oui ou non', 'nom du triangle'], ['5, 5, 5', '', ''], ['5, 5, 3', '', ''], ['3, 4, 5', '', ''], ['3, 4, 10', '', ''], ['…, …, …', '', '']], 13)
        L.exo(218, 2, 'Trace un cercle de 3 cm de rayon. Colorie le disque.', 'p-main'); L.boite(12, 228, 90, 44, r=3); L.boite(108, 228, 90, 44, ['rayon : …… cm', 'diamètre : …… cm', 'Le diamètre = …… rayons.'], r=3, pt=13, interl=1.4, marge=(4, 2))
    elif m == 'rapporteur':
        T('Découpe le rapporteur. Pose le centre sur le sommet et le zéro sur un côté.'); W = ToileWord(L, 0, 0, 1); x0, y0, R = 105, 138, 82; u = lambda d, r: (x0 + r * math.cos(math.radians(d)), y0 - r * math.sin(math.radians(d)))
        for d in range(0, 180, 5): W.trait(*u(d, R), *u(d + 5, R), ep=2)
        for d in range(0, 181, 5): W.trait(*u(d, R - (7 if d % 10 == 0 else 4)), *u(d, R), ep=1.6 if d % 10 == 0 else 1.25)
        for d in range(0, 181, 10): q = u(d, R - 12); q = (q[0], q[1] - (4 if d in (0, 180) else 0)); L.forme('rect', q[0] - 6, q[1] - 3.5, 12, 7, None, None, str(d), 11, True, al='c', marge=(0, 0), nom='Graduation')
        W.trait(x0 - R, y0, x0 + R, y0, ep=2.5); W.trait(x0, y0 - 6, x0, y0 + 3, ep=2); L.forme('rect', x0 - 20, y0 + 3, 40, 7, None, None, 'centre', 11, True, al='c', marge=(0, 0), nom='Centre')
        L.exo(154, 1, 'Mesure ces angles. Écris aigu, droit ou obtus.', 'p-loupe')
        for i, d in enumerate((30, 90, 120, 60, 135, 45)): x, y = 12 + (i % 3) * 62.5, 164 + (i // 3) * 55; L.boite(x, y, 61, 52, r=3); cx = x + (14 if d <= 90 else 32); cy = y + 38; W.trait(cx, cy, cx + (38 if d <= 90 else 26), cy, ep=3); W.trait(cx, cy, cx + (30 if d <= 90 else 24) * math.cos(math.radians(d)), cy - 30 * math.sin(math.radians(d)), ep=3); L.forme('rect', x + 2, y + 41, 57, 9, None, None, '……°   ……………………', 12, al='c', marge=(0, 0), nom='Réponse')
    elif m == 'patron':
        T('Découpe un patron, plie sur les traits et colle les languettes.')
        L.exo(47, 1, 'Le cube : 6 carrés de 3 cm', 'p-ciseaux'); [B(20 + i * 30, 94, 30, 30, nom='Face') for i in range(4)]; B(50, 64, 30, 30, nom='Face'); B(50, 124, 30, 30, nom='Face'); [B(x, y + 6, w, h, 'colle' if w > h else '', 9, G3, True, 'Languette') for x, y, w, h in ((140, 90, 7, 26), (22, 81, 26, 7), (22, 118, 26, 7), (82, 81, 26, 7), (82, 118, 26, 7), (52, 51, 26, 7), (52, 148, 26, 7))]
        L.boite(154, 62, 44, 84, [[('Je compte', {'gras': True})], 'faces : ……', 'arêtes : ……', 'sommets : ……', 'volume : 3 × 3 × 3 = …… cm³'], r=3, pt=12.5, interl=1.3, marge=(3, 2))
        L.exo(163, 2, 'Le pavé : 5 cm, 3 cm et 2 cm', 'p-ciseaux'); y = 199; [B(x, y, w, 30, nom='Face') for x, w in ((20, 20), (40, 50), (90, 20), (110, 50))]; B(40, 179, 50, 20, nom='Face'); B(40, 229, 50, 20, nom='Face'); [B(x, y + 7, w, h, 'colle' if w > h else '', 9, G3, True, 'Languette') for x, y, w, h in ((160, 194, 7, 26), (22, 185, 16, 7), (22, 222, 16, 7), (92, 185, 16, 7), (92, 222, 16, 7), (42, 242, 46, 7))]
        L.boite(112, 238, 86, 40, [[('Je calcule le volume', {'gras': True})], 'une couche : …… × …… = ……', 'toutes les couches : …… × …… = …… cm³'], r=3, pt=12.5, interl=1.35, marge=(3, 2))
    elif m == 'aires':
        T('Ce grand carré mesure 1 dm sur 1 dm. Chaque petit carré mesure 1 cm². Colorie et compte.'); [B(12 + j * 10, 48 + i * 10, 10, 10, nom='1 cm²') for i in range(10) for j in range(10)]; L.boite(118, 48, 80, 100, [[('Je complète', {'gras': True})], '1 rangée : …… cm²', '10 rangées : …… cm²', '1 dm² = …… cm²', '1 m² = …… dm²', 'Je colorie 25 cm² : c\'est …/100 de dm².'], r=3, pt=13.5, interl=1.6, marge=(5, 3))
        L.exo(155, 1, 'Deux chiffres par unité', 'p-stylo'); [B(12 + i * 46.5, 165, 46.5, 11, u, 15, G3, nom=u) for i, u in enumerate(('m²', 'dm²', 'cm²', 'mm²'))]; [B(12 + j * 23.25, 176 + i * 14, 23.25, 14) for i in range(5) for j in range(8)]; L.boite(12, 252, 186, 20, ['1 m² = 100 dm² = 10 000 cm²          1 cm² = 100 mm²'], r=4, pt=15, fill=G3, trait=None, marge=(5, 2), an='m')
    elif m == 'monnaie':
        T('Découpe. Joue au magasin avec ton voisin : l\'un paie, l\'autre rend la monnaie.')
        for i, v in enumerate(['200', '100', '100', '50', '50', '20', '20', '20', '20']): x, y = 12 + (i % 3) * 62.5, 48 + (i // 3) * 31; L.boite(x, y, 60, 28.5, r=2, tirets=True); L.forme('rect', x + 4, y + 4, 52, 20.5, G3 if v in ('200', '50') else BL, NOIR, f'{v} DH', 22, True, al='c', marge=(0, 0), nom=f'Billet de {v} DH')
        for i, v in enumerate(['10 DH'] * 4 + ['5 DH'] * 4 + ['2 DH'] * 6 + ['1 DH'] * 6 + ['½ DH'] * 4 + ['20 c'] * 4 + ['10 c'] * 4): x, y = 12 + (i % 8) * 23.4, 143 + (i // 8) * 23; L.forme('ellipse', x, y, 21, 21, G3 if v in ('10 DH', '½ DH') else BL, NOIR, v, 13, True, al='c', marge=(0, 0), nom=f'Pièce de {v}')
        L.exo(237, 1, 'Note tes achats.', 'p-stylo'); grille(12, 247, 186, 9, [['prix', 'je donne', 'on me rend', 'je vérifie : prix + rendu'], ['', '', '', ''], ['', '', '', '']], 11)
