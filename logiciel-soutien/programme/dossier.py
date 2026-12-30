"""Dossier d'inspection : réunit les PDF dans l'ordre. python3 dossier.py <soutien-final2> <organisation> <sortie> <sommaire.json>"""
import glob, json, os, re, subprocess, sys
D, O, S, J = sys.argv[1:]; os.makedirs(S, exist_ok=True); g = lambda p: sorted(glob.glob(glob.escape(D) + '/' + p)); o = lambda p: [f'{O}/{p}.pdf']
T = "5 Tests de positionnement/PDF/"; seances = lambda m, k: [f for f in g(f'{m}/S*/*.pdf') if re.search(k, f)]
L = [('Listes des élèves', 'Les deux groupes, noms en français et en arabe', o('6 Organisation/Listes des élèves')),
 ('Emploi du temps et calendrier', 'Semaines A et B, dates de toutes les séances', o('6 Organisation/Emploi du temps, semaines A et B') + o('6 Organisation/Calendrier des séances')),
 ('Planification annuelle', 'Objet, objectif et critère de réussite par séance', o('6 Organisation/Planification annuelle')),
 ('Fiches de l\'enseignant, français', '26 séances, déroulement minute par minute', seances('2 Français', "Fiche de l'enseignant")),
 ('Fiches de l\'enseignant, mathématiques', '17 séances, déroulement minute par minute', seances('3 Mathématiques', "Fiche de l'enseignant")),
 ('Fiches de l\'élève, français', 'Deux pages par séance', seances('2 Français', "Fiches de l'élève")),
 ('Fiches de l\'élève, mathématiques', 'Deux pages par séance', seances('3 Mathématiques', "Fiches de l'élève")),
 ('Tests de positionnement', 'Cahiers de l\'élève et dossiers de l\'enseignant', [f for f in g(T + '*.pdf') if 'Arabe' not in f]),
 ('Bilans intermédiaires et finaux', 'Sujets, corrigés et critères, deux disciplines', seances('2 Français', 'Groupe') + seances('3 Mathématiques', 'Groupe')),
 ('Feuilles de présence', 'Toutes les séances, par groupe et par discipline', o('8 Suivi des élèves/Feuilles de présence')),
 ('Résultats et progrès', 'Tableaux à compléter après chaque évaluation', o('8 Suivi des élèves/Résultats et progrès')),
 ('Fiche de remédiation', 'Modèle à photocopier', o('8 Suivi des élèves/Fiche de remédiation (à photocopier)')),
 ('Bilans du programme', 'Synthèses à compléter, intermédiaire et finale', o('8 Suivi des élèves/Bilan intermédiaire et bilan final (à compléter)')),
 ('Cahier journal', 'Registre de français et de mathématiques', g('1 Cahier journal/*Français*.pdf'))]
R = []
for i, (t, c, F) in enumerate(L, 1):
    f = f'{S}/{i:02d} {t}.pdf'; assert F, t
    subprocess.run(['pdfunite', *F, f], check=True) if len(F) > 1 else subprocess.run(['cp', F[0], f], check=True)
    n = int(re.search(r'Pages:\s+(\d+)', subprocess.run(['pdfinfo', f], capture_output=True, text=True).stdout)[1]); R.append([i, t, c, n]); print(i, t, len(F), 'fichiers', n, 'pages', os.path.getsize(f) >> 10, 'Ko')
json.dump(R, open(J, 'w'), ensure_ascii=False)
