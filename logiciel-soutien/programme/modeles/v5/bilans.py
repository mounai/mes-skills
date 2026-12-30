"""Assemble les quatre séances de bilan : PowerPoint, cahiers, dossiers, grille de la discipline.
Usage : python3 bilans.py dossier_source(/mnt/project-files/soutien) dossier_sortie"""
import sys, os, re, zipfile, shutil, subprocess, openpyxl
src, out = sys.argv[1:3]; ICI = os.path.dirname(os.path.abspath(__file__))
# personnages dessinés, jamais un prénom de la classe
NOMS = {'Yassine': 'Amine', 'Sara': 'Lila', 'Hiba': 'Nora', 'يَاسِينَ': 'أَمِينٍ'}
for disc, n, dos in (('ma', 10, 'bilan-intermediaire'), ('ma', 19, 'bilan-final'), ('fr', 13, 'bilan-intermediaire'), ('fr', 27, 'bilan-final')):
    nom, rang = ('Mathématiques', '3 Mathématiques') if disc == 'ma' else ('Français', '2 Français'); code = f'{disc.upper()} {n:02d}'; o = f'{out}/{rang}/S{n:02d}'; shutil.rmtree(o, True); os.makedirs(o)
    subprocess.run([sys.executable, 'passation.py', disc, str(n), o], cwd=ICI, check=True)
    for g in (1, 2):
        for a, b in (('cahier élève', "Cahier de l'élève"), ('dossier enseignant', "Dossier de l'enseignant")):
            e = zipfile.ZipFile(f'{src}/{dos}/Word/{nom} - groupe {g} - {a}.docx'); s = zipfile.ZipFile(f'{o}/{code} - Groupe {g} - {b}.docx', 'w', zipfile.ZIP_DEFLATED)
            for i in e.infolist():
                if i.is_dir(): continue
                x = e.read(i)
                if i.filename == 'word/document.xml':
                    t = x.decode()
                    for k, v in NOMS.items(): t = re.sub(rf'(?<!\w){k}(?!\w)', v, t)
                    x = t.encode()
                s.writestr(i.filename, x)
            s.close()
            if a.startswith('cahier'): c = f'{o}/{code} - Groupe {g} - {b}.docx'; subprocess.run([sys.executable, 'bilan_compact.py', disc, str(n), str(g), c, c], cwd=ICI, check=True)      # deux pages
    w = openpyxl.load_workbook(f'{src}/{dos}/Grilles de saisie - français et maths.xlsx')
    for t in w.sheetnames[1:]:
        if not t.startswith('Maths' if disc == 'ma' else 'Français'): del w[t]
    w.worksheets[0]['A2'] = "1. Choisir l'onglet du groupe."
    w.save(f'{o}/{code} - Grille de saisie.xlsx')
