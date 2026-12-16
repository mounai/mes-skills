"""Modèles Excel à remplir pour importer les élèves et l'emploi du temps réels."""
import sys, os
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.worksheet.datavalidation import DataValidation

SORTIE = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(__file__), "..", "ressources", "modeles")
os.makedirs(SORTIE, exist_ok=True)
F = Font(name="Arial", size=11); FB = Font(name="Arial", size=11, bold=True, color="FFFFFF")
TETE = PatternFill("solid", fgColor="1F5F7A"); SAISIE = PatternFill("solid", fgColor="FFFF00")

def classeur(nom, feuille, entetes, exemple, largeurs, legende, validations):
    wb = Workbook(); ws = wb.active; ws.title = feuille
    ws.append(entetes); ws.append(exemple)
    for i, w in enumerate(largeurs): ws.column_dimensions[chr(65 + i)].width = w
    for c in ws[1]: c.font = FB; c.fill = TETE; c.alignment = Alignment(horizontal="center")
    for c in ws[2]: c.font = Font(name="Arial", size=11, italic=True, color="808080")
    for r in range(3, 43):
        for col in range(1, len(entetes) + 1):
            cell = ws.cell(row=r, column=col); cell.font = F; cell.fill = SAISIE
    for col, valeurs in validations.items():
        dv = DataValidation(type="list", formula1='"' + ",".join(valeurs) + '"', allow_blank=True)
        ws.add_data_validation(dv); dv.add(f"{col}3:{col}200")
    ws.freeze_panes = "A2"
    leg = wb.create_sheet("Mode d'emploi")
    for l in legende: leg.append([l])
    leg.column_dimensions["A"].width = 110
    for row in leg.iter_rows():
        for c in row: c.font = F
    leg["A1"].font = Font(name="Arial", size=12, bold=True)
    wb.save(os.path.join(SORTIE, nom)); print("XLSX :", os.path.join(SORTIE, nom))

classeur("modele_eleves.xlsx", "Eleves", ["nom", "prenom", "niveau", "groupe"], ["ALAMI", "Sami", "5AEP", "Groupe 5AEP"], [22, 22, 12, 22],
  ["Importer la liste des élèves", "1. Remplissez les cellules jaunes à partir de la ligne 3 (la ligne 2 grise est un exemple : supprimez-la ou remplacez-la).",
   "2. niveau : 5AEP ou 6AEP. groupe : nom du groupe tel qu'il apparaît dans le logiciel (un nom inconnu crée un nouveau groupe).",
   "3. Dans le logiciel : Groupes et suivi → Importer une liste d'élèves → choisir ce fichier (Excel ou CSV)."],
  {"C": ["5AEP", "6AEP"]})
classeur("modele_emploi_du_temps.xlsx", "EmploiDuTemps", ["jour", "debut", "fin", "enseignant", "groupe", "discipline"],
  ["Lundi", "14:30", "15:45", "Enseignant·e d'arabe (FICTIF)", "Groupe 5AEP", "arabe"], [12, 10, 10, 40, 20, 16],
  ["Importer l'emploi du temps", "1. Une ligne par créneau hebdomadaire, à partir de la ligne 3. Heures au format HH:MM (ex. 14:30).",
   "2. enseignant : nom exact de l'enseignant dans le logiciel (Paramètres). À défaut, l'enseignant est choisi selon la discipline.",
   "3. discipline : arabe, français ou mathématiques.",
   "4. Dans le logiciel : Emploi du temps → Importer l'emploi du temps. Les totaux et les écarts par rapport à 7 h 30 sont recalculés."],
  {"A": ["Lundi", "Mardi", "Mercredi", "Jeudi", "Vendredi", "Samedi"], "F": ["arabe", "français", "mathématiques"]})
