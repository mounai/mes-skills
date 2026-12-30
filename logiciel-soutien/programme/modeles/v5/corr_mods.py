"""Corrections animées des modules hors calendrier : mêmes règles que corr_autres.py, scènes dans manim/scenes_mod.py."""
from math import gcd
U, D, C, V, B, R, X = '#1F4FA3', '#C2571A', '#6B3FA0', '#1F7A3D', '#713D1C', '#B3261E', '#2B211B'
PETIT = {(1, 2): '½', (1, 3): '⅓', (2, 3): '⅔', (1, 4): '¼', (3, 4): '¾', (1, 8): '⅛', (3, 8): '⅜', (5, 8): '⅝', (7, 8): '⅞'}
s_ = lambda n: 's' if n > 1 else ''
def mixte(n, d, phrase=None, mot='part'):
    """n/d → entier et fraction."""
    q, r = divmod(n, d); f = phrase or f'{n}/{d} = {q} + {r}/{d}' + (f' = {q}{PETIT[r, d]}' if (r, d) in PETIT else '')
    return ('Mixte', dict(n=n, d=d, fin=[(f, V)]), [(f'Combien de {mot}s en tout ? Combien pour faire 1 ?', f'{n} {mot}s. Il en faut {d} pour faire 1.'), ('Combien de paquets complets ?', f'{q} paquet{s_(q)} de {d} : {q} unité{s_(q)}. Il reste {r} {mot}{s_(r)}.'), ('Quelle division le dit ?', f'{n} = {d} × {q} + {r}. Le reste {r} va en haut.'), ('Qui lit la réponse ?', f'{f}.')])
def inverse(q, r, d, phrase=None):
    """entier et fraction → une seule fraction."""
    n = q * d + r; f = phrase or f'{q} + {r}/{d} = {n}/{d}'
    return ('MixteInv', dict(q=q, r=r, d=d, fin=[(f, V)]), [('Que voit-on ?', f'{q} unité{s_(q)} et {r}/{d}.'), (f'Combien de parts dans {"1 unité" if q == 1 else f"{q} unités"} ?', f'{d} parts par unité : {q} × {d} = {q * d}.'), ('Combien de parts en tout ?', f'{q * d} + {r} = {n} parts. Le bas reste {d}.'), ('Qui lit la réponse ?', f'{f}.')])
def ligne(a, b, d, x, fin, r1, r2):
    """Droite graduée de a à b, partagée en d ; x = [(numérateur, texte, couleur)]."""
    return ('LigneF', dict(a=a, b=b, d=d, x=x, fin=[(fin, V)]), [('Comment est partagée la droite ?', r1), ('Où est la fraction ?' if len(x) == 1 else 'Où placer les nombres ?', r2), ('Que lit-on ?', f'{fin}.')])
def denom(a, b, op, c, d, D_, fin=None, S=None):
    """a/b op c/d avec le dénominateur commun D_ ; op : + − ou < > = pour comparer."""
    A_, C_ = a * D_ // b, c * D_ // d; r = A_ + C_ if op == '+' else A_ - C_; comp = op in '<>='
    if not fin:
        if comp: fin = f'{a}/{b} {op} {c}/{d}'
        else: g = gcd(r, D_); fin = f'{a}/{b} {op} {c}/{d} = {r}/{D_}' + (f' = {r // g}/{D_ // g}' if g > 1 and D_ // g > 1 else ' = 1' if r == D_ else '')
    ch = [f'{x}/{y} = {z}/{D_}' for x, y, z in ((a, b, A_), (c, d, C_)) if y != D_]
    return ('DenCom', dict(a=a, b=b, c=c, d=d, D=D_, op=op, fin=[(fin, V)]), S or [('Les parts ont-elles la même taille ?', f'Non : des parts en {b} et des parts en {d}.'), ('Comment avoir des parts égales ?', f'Je coupe tout en {D_} : ' + ' et '.join(ch) + '.'), ('Que compare-t-on ?' if comp else 'Que calcule-t-on ?', f'{A_} {op} {C_} : je compare le haut.' if comp else f'{A_} {op} {C_} = {r}. Le bas reste {D_}.'), ('Quel signe écrire ?' if comp else 'Qui lit le résultat ?', f'{fin}.')])
def simplifie(n, d, k):
    N, D_ = n // k, d // k; f = f'{n}/{d} = {N}/{D_}'; return ('Simplifie', dict(n=n, d=d, k=k, fin=[(f, V)]), [('Que voit-on ?', f'{n} parts coloriées sur {d}.'), ('Par quel nombre peut-on diviser le haut et le bas ?', f'Par {k} : je regroupe les parts par {k}.'), ('Qui lit la réponse ?', f'{f}. La surface est la même.')])
def produit(a, b, c, d, fin=None):
    n, m = a * c, b * d; g = gcd(n, m); fin = fin or f'{a}/{b} × {c}/{d} = {n}/{m}' + (f' = {n // g}/{m // g}' if g > 1 else '')
    return ('FracMul', dict(a=a, b=b, c=c, d=d, fin=[(fin, V)]), [(f'Que montrent les colonnes ?', f'{d} colonnes, {c} coloriée{s_(c)} : c\'est {c}/{d}.'), (f'Comment prendre {a}/{b} de cette partie ?', f'Je coupe en {b} rangées et j\'en prends {a}.'), ('Combien de cases en double ? Combien en tout ?', f'Haut : {a} × {c} = {n}. Bas : {b} × {d} = {m}.'), ('Qui lit le résultat ?', f'{fin}.')])
def fois(k, n, d, fin=None):
    """k × n/d : k fois la même fraction."""
    N = k * n; q, r = divmod(N, d); fin = fin or f'{k} × {n}/{d} = {N}/{d}' + (f' = {q}' if not r else f' = {q} + {r}/{d}' if q else ''); return ('FoisF', dict(k=k, n=n, d=d, fin=[(fin, V)]), [('Que répète-t-on ?', f'{k} fois {n}/{d}.'), ('Combien de parts en tout ?', f'{k} × {n} = {N} parts. Le bas reste {d}.'), ('Qui lit le résultat ?', f'{fin}.')])
def quotient(a, b, c, d, fin=None):
    n, m = a * d, b * c; g = gcd(n, m); N, M = n // g, m // g; q, r = divmod(N, M); fin = fin or f'{a}/{b} ÷ {c}/{d} = {n}/{m}' + (f' = {N}/{M}' if g > 1 and M > 1 else '') + (f' = {q}' if not r else '')
    return ('FracDiv', dict(a=a, b=b, c=c, d=d, fin=[(fin, V)]), [('Que cherche-t-on ?', f'Combien de fois {c}/{d} dans {a}/{b} ?'), ('Que voit-on sur les bandes ?', (f'{c}/{d} entre {q} fois.' if not r else f'{c}/{d} entre {q} fois, et il reste un morceau.' if q else f'{c}/{d} est plus grand : il n\'entre pas une fois entière.')), ('Quel calcul le donne ?', f'Je multiplie par l\'inverse : {a}/{b} × {d}/{c}.'), ('Qui lit le résultat ?', f'{fin}.')])
def partie(n, d, tot, un, fin):
    """n/d de tot."""
    u = tot // d; return ('PartieDe', dict(n=n, d=d, tot=tot, un=un, fin=[(fin, V)]), [('Que veut dire le bas ?', f'Je partage {tot} {un} en {d} parts égales.'), ('Combien pour une part ?', f'{tot} ÷ {d} = {u} {un}.'), (f'Et pour {n} part{s_(n)} ?', f'{u} × {n} = {u * n}. {fin}.')])

def egale(n, d, N, D_): k = D_ // d; f = f'{n}/{d} = {N}/{D_}'; return ('Fraction', dict(mode='egale', n=n, d=d, N=N, D=D_, fin=[(f, V)]), [('Que voit-on ?', f'{n} part{s_(n)} sur {d}.'), (f'Comment obtenir {D_} parts ?', f'Je coupe chaque part en {k} : le haut et le bas × {k}.'), ('Qui lit l\'égalité ?', f'{f}. La surface est la même.')])
def etapes(don, ch, et, fin, S): return ('Etapes', dict(donnees=don, cherche=ch, etapes=et, fin=[(fin, V)]), S)

C3_ = '#6B3FA0'
def geo(f, pas, tx, fin, S): return ('Geo', dict(f=f, pas=pas, tx=tx, fin=[(fin, V)]), S)
def nature(a): t, sg = ('aigu', 'plus petit') if a < 90 else ('obtus', 'plus grand'); return ('Angle_', dict(mode='nature', a=a, tx=[('je compare avec l\'équerre', U), (f'{sg} qu\'un angle droit', D)], fin=[(f'{a}° : angle {t}', V)]), [('À quoi comparer cet angle ?', 'À l\'angle droit : 90°.'), ('Est-il plus ouvert que l\'angle droit ?', f'Il est {sg}.'), ('Quel est son nom ?', f'Un angle {t}.')])
def mesure(a, tr=False, fin=None): t = 'aigu' if a < 90 else 'obtus' if a > 90 else 'droit'; return ('Angle_', dict(mode='trace' if tr else 'mesure', a=a, tx=[('le sommet et un côté' if tr else f'angle {t}', U), ('centre et zéro bien placés', R), (f'je marque {a}°, puis je trace' if tr else 'je lis en partant de 0', D)], fin=[(fin or (f'Angle de {a}°, {t}' if tr else f'L\'angle mesure {a}°'), V)]), [('Que trace-t-on d\'abord ?', 'Un côté, et le sommet.') if tr else ('Est-il aigu, droit ou obtus ?', f'Angle {t} : {"moins de 90°" if a < 90 else "plus de 90°" if a > 90 else "90°"}.'), ('Où poser le rapporteur ?', 'Le centre sur le sommet, le zéro sur un côté.'), (f'Où marquer {a}° ?' if tr else 'Dans quel sens lire ?', 'Je pars de 0, je compte, je marque un point.' if tr else f'Je pars de 0 et je monte jusqu\'à {a}°.'), ('Mon angle est-il juste ?' if tr else 'Qui lit la mesure ?', f'{a}° : {t}. Je vérifie avec l\'équerre.' if tr else f'{a} degrés.')])
def reste(parts, tot=180, tri=False, fin=None, r2=None):
    x = tot - sum(parts); so = sum(parts); cal = ([(str(parts[0]), U), ('+', X), (str(parts[1]), D), ('=', X), (f'{so}°', C3_), (';', X)] if len(parts) > 1 else []) + [(str(tot), R), ('−', X), (str(so), C3_ if len(parts) > 1 else U), ('=', X), (f'{x}°', V)]; f = fin or f'Le troisième angle mesure {x}°' if tri else fin or f'L\'angle cherché mesure {x}°'
    return ('Reste', dict(parts=parts, tot=tot, tri=tri, cal=cal, fin=[(f, V)]), [('Que connaît-on ?', (f'Deux angles : {parts[0]}° et {parts[1]}°.' if len(parts) > 1 else f'Un angle de {parts[0]}°.')), ('Combien font tous les angles ensemble ?', r2 or ('Les 3 angles d\'un triangle font 180°.' if tri else f'{tot}° en tout.')), ('Quel calcul ?', (f'{parts[0]} + {parts[1]} = {so}, puis {tot} − {so} = {x}.' if len(parts) > 1 else f'{tot} − {so} = {x}.')), ('Qui lit la réponse ?', f + '.')])
def volume(a, b, c, un='cm', fin=None, v=None, boite=False, n=None, r=None):
    v = v or (a, b, c); g = lambda z: f'{z:,}'.replace(',', ' '); f = fin or f'Volume : {g(v[0] * v[1] * v[2])} {un}³'; cal = [f'base : {v[0]} × {v[1]} = {g(v[0] * v[1])}' if boite else f'1 couche : {a} × {b} = {a * b}', f'hauteur : {v[2]} {un}' if boite else '', f'{g(v[0] * v[1])} × {v[2]} = {g(v[0] * v[1] * v[2])}']
    return ('Volume', dict(a=a, b=b, c=c, v=v, un=un, cal=cal, mode='boite' if boite else 'cubes', fin=[(f, V)]), r or [('Combien de cubes dans une couche ?' if not boite else 'Que calcule-t-on au fond ?', f'{v[0]} × {v[1]} = {g(v[0] * v[1])}{" cubes" if not boite else f" {un}²"}.'), ('Combien de couches ?' if not boite else 'Que mesure la hauteur ?', f'{v[2]} couche{"s" if v[2] > 1 else ""}.' if not boite else f'{v[2]} {un}.'), ('Quel calcul ?', f'{g(v[0] * v[1])} × {v[2]} = {g(v[0] * v[1] * v[2])}.'), ('Qui lit la réponse ? Quelle unité ?', f + '.')])
def aconv(v, de, a, r, fin=None):
    U_ = ['m²', 'dm²', 'cm²', 'mm²']; i, j = U_.index(de), U_.index(a); n = abs(i - j); k = f'{100 ** n:,}'.replace(',', ' '); sg = '×' if j > i else '÷'; G, e = U_[min(i, j)], U_[min(i, j) + 1]; f = fin or f'{v} {de} = {r} {a}'
    return ('AireConv', dict(v=v, de=de, a=a, sens=sg, k=k, fin=[(f, V)]), [(f'Combien de {e} dans 1 {G} ?', f'10 rangées de 10 : 100 {e}.'), ('Où placer le nombre ?', f'Le chiffre des unités à droite, sous « {de} ».'), ('Que fait-on ensuite ?', (f'J\'écris des zéros jusqu\'à « {a} » : × {k}.' if sg == '×' else f'La virgule va après « {a} » : ÷ {k}.')), ('Qui lit la réponse ?', f + '.')])
def paie(pi, cu, fin=None, r=None): f = fin or f'En tout : {cu[-1]} DH'; return ('Paie', dict(pi=pi, cu=cu, fin=[(f, V)]), r or [('Par quoi commencer ?', 'Par la plus grande valeur.'), ('Combien à chaque fois ?', ', '.join(str(c) for c in cu) + ' DH.'), ('Qui lit la somme ?', f + '.')])
def rendu(p, do, pi, cu, r, fin=None): f = fin or f'On rend {r} DH'; g = ' + '.join(str(x) for x in do) if len(do) > 1 else do[0]; c = ' + '.join(pi) + f' = {r}' if len(pi) > 1 else f'{pi[0]} DH'; return ('Rendu', dict(p=p, do=do, pi=pi, cu=cu, cal=c, fin=[(f, V)]), [('Quel est le prix ? Que donne-t-on ?', f'Prix : {p} DH. Je donne {g} DH.'), (f'Comment aller de {p} à {cu[-1]} ?', 'J\'ajoute des pièces : ' + ', '.join(str(x) for x in cu) + '.'), ('Combien a-t-on ajouté ?', c + '.'), ('Qui lit la réponse ?', f + '.')])
