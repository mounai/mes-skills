"""Modules de mathématiques hors calendrier (numéros internes 21 à 30). Un fichier par module : M = dict(z contenu, objectif, p images et explications, manip, ec, sch, regle, corr, appuis, pbx).
Le contenu a le même format que contenus/ma-seances.js, ma_plus.py, ma_anim.py et ma_regles2.py."""
import glob, os, importlib
MODS = {int(os.path.basename(f)[1:3]): importlib.import_module('mods.' + os.path.basename(f)[:-3]).M for f in sorted(glob.glob(os.path.dirname(os.path.abspath(__file__)) + '/m[23][0-9].py'))}
U, D, C, M_, V, B, R, T = '1F4FA3', 'C2571A', '6B3FA0', 'A3246B', '1F7A3D', '713D1C', 'B3261E', '0E7C7B'
