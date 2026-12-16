"""Grille de programmation Excel modifiable (une ligne par séance). Usage : python3 outils/generer-grille.py grille.json cal.json sortie.xlsx"""
import json, sys, datetime
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
rows = json.load(open(sys.argv[1])); cal = json.load(open(sys.argv[2])); out = sys.argv[3]
F = "Arial"; H = PatternFill("solid", fgColor="137A4B"); JAUNE = PatternFill("solid", fgColor="FFFF00"); fin = Side(style="thin", color="B0B8BC")
B = Border(top=fin, bottom=fin, left=fin, right=fin)
wb = Workbook()
# ---- Légende
lg = wb.active; lg.title = "Légende"
lignes = ["Grille de programmation — soutien prolongé 5AEP-6AEP (arabe, français, mathématiques)",
 "Cellules jaunes (feuille Calendrier) : à modifier — date du premier lundi et semaines de vacances.",
 "Les dates de la feuille Programmation se recalculent seules à partir du Calendrier.",
 "Feuille Volume : contrôle des 7 h 30 (450 min) par enseignant et par semaine.",
 "Source : guide « الدعم الممتد بمؤسسات الريادة 2025-2026 », consulté le 16/12/2026 ; dates par défaut à ajuster.",
 "Exemple de ligne : semaine 1, 5AEP, Arabe, Mohamed, créneau A, 75 min — voir la première ligne de Programmation."]
for i, t in enumerate(lignes, 1):
    lg.cell(i, 1, t).font = Font(name=F, bold=(i == 1), size=13 if i == 1 else 11)
lg.column_dimensions["A"].width = 120
# ---- Calendrier
c = wb.create_sheet("Calendrier")
c["A1"] = "Premier lundi d'intervention"; c["A1"].font = Font(name=F, bold=True)
c["B1"] = datetime.date.fromisoformat(cal["debut"]); c["B1"].number_format = "dd/mm/yyyy"; c["B1"].fill = JAUNE; c["B1"].font = Font(name=F, color="0000FF")
hdr = ["Semaine", "Semaines de vacances juste avant", "Lundi", "Samedi"]
for j, h in enumerate(hdr, 1):
    x = c.cell(3, j, h); x.font = Font(name=F, bold=True, color="FFFFFF"); x.fill = H; x.border = B
vac = set(cal["vacances"]); d = datetime.date.fromisoformat(cal["debut"]); avant = []
for s in range(1, cal["semaines"] + 1):
    n = 0
    while d.isoformat() in vac: n += 1; d += datetime.timedelta(7)
    avant.append(n); d += datetime.timedelta(7)
for s in range(1, cal["semaines"] + 1):
    r = 3 + s
    c.cell(r, 1, s); v = c.cell(r, 2, avant[s - 1]); v.fill = JAUNE; v.font = Font(name=F, color="0000FF")
    c.cell(r, 3, "=$B$1+7*(A%d-1)+7*SUM($B$4:B%d)" % (r, r)).number_format = "dd/mm/yyyy"
    c.cell(r, 4, "=C%d+5" % r).number_format = "dd/mm/yyyy"
    for j in range(1, 5): c.cell(r, j).border = B; c.cell(r, j).font = Font(name=F, color=c.cell(r, j).font.color)
for j, w in enumerate([10, 32, 14, 14], 1): c.column_dimensions[get_column_letter(j)].width = w
# ---- Programmation
p = wb.create_sheet("Programmation")
cols = [("N°", 6), ("Semaine", 9), ("Lundi", 12), ("Phase", 7), ("Groupe", 9), ("Niveau", 8), ("Discipline", 13), ("Enseignant", 11), ("Créneau", 8), ("Durée (min)", 9), ("Titre", 34), ("Compétence", 40), ("Difficulté ciblée", 34), ("Objectif observable", 44), ("Activités (étapes)", 60), ("Aides (difficulté, moment)", 60), ("Support de projection", 38), ("Fiche Word", 30), ("Vérification finale", 60), ("Évaluation", 12), ("Jour et heure réels", 18)]
for j, (h, w) in enumerate(cols, 1):
    x = p.cell(1, j, h); x.font = Font(name=F, bold=True, color="FFFFFF"); x.fill = H; x.alignment = Alignment(wrap_text=True, vertical="center"); x.border = B
    p.column_dimensions[get_column_letter(j)].width = w
for i, r in enumerate(rows, 2):
    vals = [i - 1, r["semaine"], "=INDEX(Calendrier!$C$4:$C$27,B%d)" % i, r["phase"], r["groupe"], r["niveau"], r["discipline"], r["enseignant"], r["slot"], r["duree"], r["titre"], r["competence"], r["difficulte"], r["objectif"], r["activites"], r["aides"], r["support"], r["fiche"], r["verification"], r["evaluation"], ""]
    for j, v in enumerate(vals, 1):
        x = p.cell(i, j, v); x.font = Font(name=F, size=10); x.alignment = Alignment(wrap_text=True, vertical="top", readingOrder=2 if isinstance(v, str) and any("\u0621" <= ch <= "\u064A" for ch in v[:40]) else 0); x.border = B
    p.cell(i, 3).number_format = "dd/mm/yyyy"
    p.cell(i, 21).fill = JAUNE
p.freeze_panes = "E2"; p.auto_filter.ref = "A1:%s%d" % (get_column_letter(len(cols)), len(rows) + 1)
# ---- Volume
v = wb.create_sheet("Volume")
for j, h in enumerate(["Semaine", "Mohamed (min)", "Mounaim (min)", "Mohamed (h)", "Mounaim (h)", "Contrôle 450 min"], 1):
    x = v.cell(1, j, h); x.font = Font(name=F, bold=True, color="FFFFFF"); x.fill = H
n = len(rows) + 1
for s in range(1, cal["semaines"] + 1):
    r = s + 1; v.cell(r, 1, s)
    v.cell(r, 2, '=SUMIFS(Programmation!$J$2:$J$%d,Programmation!$B$2:$B$%d,A%d,Programmation!$H$2:$H$%d,"Mohamed")' % (n, n, r, n))
    v.cell(r, 3, '=SUMIFS(Programmation!$J$2:$J$%d,Programmation!$B$2:$B$%d,A%d,Programmation!$H$2:$H$%d,"Mounaim")' % (n, n, r, n))
    v.cell(r, 4, "=B%d/60" % r).number_format = "0.0"; v.cell(r, 5, "=C%d/60" % r).number_format = "0.0"
    v.cell(r, 6, '=IF(AND(B%d=450,C%d=450),"OK","À revoir")' % (r, r))
    for j in range(1, 7): v.cell(r, j).font = Font(name=F)
for j in range(1, 7): v.column_dimensions[get_column_letter(j)].width = 17
wb.save(out); print("XLSX", out)
