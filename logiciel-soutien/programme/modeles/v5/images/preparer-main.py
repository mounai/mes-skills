"""Main qui écrit : retire le fond vert, agrandit, redessine le contour comme les autres illustrations.
Entrée : l'image générée (fond vert) ; sortie : main.png et main-nb.png, pointe du stylo en (PX, PY) du cadre."""
import sys, numpy as np
from PIL import Image, ImageFilter
src, out = sys.argv[1:3]; K = 6
im = Image.open(src).convert('RGB').resize((200*K, 200*K), Image.LANCZOS)
a = np.asarray(im).astype(float); r, g, b = a[..., 0], a[..., 1], a[..., 2]
vert = np.clip((g - np.maximum(r, b) - 8) / 60, 0, 1)
masque = Image.fromarray(((1 - vert) * 255).astype('uint8')).filter(ImageFilter.GaussianBlur(3)).point(lambda v: 255 if v > 150 else 0)
# manche coupée proprement, parallèle au poignet
M = np.asarray(masque).copy(); yy, xx = np.mgrid[0:M.shape[0], 0:M.shape[1]]; d = ((xx - 1021) * 255 + (yy - 818) * 200) / 324; M[(d > 165)] = 0; masque = Image.fromarray(M)
# ne garder que la plus grande composante
import collections
m = np.asarray(masque.resize((200, 200), Image.NEAREST)) > 0; vu = np.zeros_like(m); best = []
for y in range(200):
    for x in range(200):
        if m[y, x] and not vu[y, x]:
            q = collections.deque([(y, x)]); vu[y, x] = True; c = []
            while q:
                p = q.popleft(); c.append(p)
                for d in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    n = (p[0]+d[0], p[1]+d[1])
                    if 0 <= n[0] < 200 and 0 <= n[1] < 200 and m[n] and not vu[n]: vu[n] = True; q.append(n)
            if len(c) > len(best): best = c
g2 = np.minimum(g, np.maximum(r, b) + 4)          # enlève le reflet vert
rgb = Image.fromarray(np.stack([r, g2, b], -1).clip(0, 255).astype('uint8')).filter(ImageFilter.UnsharpMask(5, 110, 1))
bord = masque.filter(ImageFilter.MaxFilter(7)); T = (59, 42, 32)
f = Image.new('RGBA', im.size, (0, 0, 0, 0)); f.paste(Image.new('RGBA', im.size, T + (255,)), (0, 0), bord)
f.paste(rgb.convert('RGBA'), (0, 0), masque.filter(ImageFilter.MinFilter(3)))
f = f.filter(ImageFilter.GaussianBlur(.8)); al = np.asarray(f)[..., 3]; ys, xs = np.where(al > 128)
x0 = xs.min(); y_pointe = ys[xs <= x0 + 6].mean(); print('pointe', x0, y_pointe, im.size)
box = (x0, ys.min(), xs.max() + 1, ys.max() + 1); f = f.crop(box); print('taille', f.size, 'pointe relative', 0, (y_pointe - box[1]) / f.size[1])
f.save(out)
