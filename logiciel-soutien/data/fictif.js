/* DONNÉES FICTIVES — à remplacer par les listes et l'emploi du temps réels
 * (saisie manuelle ou import CSV / Excel depuis l'application). */
var SOUTIEN_FICTIF = {
  version: 1,
  fictif: true,
  etablissement: {
    nom: "École (à renseigner)",
    direction: "Direction provinciale (à renseigner)",
    academie: "AREF (à renseigner)",
    annee: "2026-2027",
    quotaHebdoMinutes: 450
  },
  enseignants: [
    { id: "ens-ar", nom: "Enseignant·e d'arabe (FICTIF)", disciplines: ["ar"] },
    { id: "ens-fm", nom: "Enseignant·e de français et maths (FICTIF)", disciplines: ["fr", "ma"] }
  ],
  groupes: [
    { id: "g5", nom: "Groupe 5AEP", niveau: "5AEP" },
    { id: "g6", nom: "Groupe 6AEP", niveau: "6AEP" }
  ],
  eleves: [
    { id: "e01", nom: "ALAMI", prenom: "Sami (fictif)", niveau: "5AEP", groupeId: "g5" },
    { id: "e02", nom: "BENNANI", prenom: "Nora (fictif)", niveau: "5AEP", groupeId: "g5" },
    { id: "e03", nom: "CHERKAOUI", prenom: "Yassine (fictif)", niveau: "5AEP", groupeId: "g5" },
    { id: "e04", nom: "DAOUDI", prenom: "Salma (fictif)", niveau: "5AEP", groupeId: "g5" },
    { id: "e05", nom: "EL FASSI", prenom: "Amine (fictif)", niveau: "5AEP", groupeId: "g5" },
    { id: "e06", nom: "FILALI", prenom: "Hiba (fictif)", niveau: "5AEP", groupeId: "g5" },
    { id: "e07", nom: "GHALI", prenom: "Ilyas (fictif)", niveau: "5AEP", groupeId: "g5" },
    { id: "e08", nom: "HAJJI", prenom: "Rim (fictif)", niveau: "5AEP", groupeId: "g5" },
    { id: "e09", nom: "IDRISSI", prenom: "Yanis (fictif)", niveau: "6AEP", groupeId: "g6" },
    { id: "e10", nom: "JABRI", prenom: "Salma (fictif)", niveau: "6AEP", groupeId: "g6" },
    { id: "e11", nom: "KADIRI", prenom: "Omar (fictif)", niveau: "6AEP", groupeId: "g6" },
    { id: "e12", nom: "LAHLOU", prenom: "Aya (fictif)", niveau: "6AEP", groupeId: "g6" },
    { id: "e13", nom: "MANSOURI", prenom: "Adam (fictif)", niveau: "6AEP", groupeId: "g6" },
    { id: "e14", nom: "NACIRI", prenom: "Malak (fictif)", niveau: "6AEP", groupeId: "g6" },
    { id: "e15", nom: "OUAZZANI", prenom: "Hamza (fictif)", niveau: "6AEP", groupeId: "g6" },
    { id: "e16", nom: "RAMI", prenom: "Kenza (fictif)", niveau: "6AEP", groupeId: "g6" }
  ],
  /* Créneaux hebdomadaires : 7 h 30 par enseignant (3 h 45 par groupe). */
  creneaux: [
    { id: "c01", jour: "Lundi", debut: "14:30", fin: "15:45", enseignantId: "ens-ar", groupeId: "g5", discipline: "ar", seanceId: "ar5-s1" },
    { id: "c02", jour: "Lundi", debut: "16:00", fin: "17:15", enseignantId: "ens-ar", groupeId: "g6", discipline: "ar", seanceId: "ar6-s1" },
    { id: "c03", jour: "Mercredi", debut: "09:00", fin: "10:15", enseignantId: "ens-ar", groupeId: "g5", discipline: "ar" },
    { id: "c04", jour: "Mercredi", debut: "10:30", fin: "11:45", enseignantId: "ens-ar", groupeId: "g6", discipline: "ar" },
    { id: "c05", jour: "Vendredi", debut: "14:30", fin: "15:45", enseignantId: "ens-ar", groupeId: "g5", discipline: "ar" },
    { id: "c06", jour: "Vendredi", debut: "16:00", fin: "17:15", enseignantId: "ens-ar", groupeId: "g6", discipline: "ar" },
    { id: "c07", jour: "Mardi", debut: "14:30", fin: "15:30", enseignantId: "ens-fm", groupeId: "g5", discipline: "fr", seanceId: "fr5-s1" },
    { id: "c08", jour: "Mardi", debut: "15:45", fin: "16:45", enseignantId: "ens-fm", groupeId: "g6", discipline: "fr", seanceId: "fr6-s4" },
    { id: "c09", jour: "Mercredi", debut: "14:30", fin: "15:30", enseignantId: "ens-fm", groupeId: "g5", discipline: "ma", seanceId: "ma5-s1" },
    { id: "c10", jour: "Mercredi", debut: "15:45", fin: "16:45", enseignantId: "ens-fm", groupeId: "g6", discipline: "ma", seanceId: "ma6-s1" },
    { id: "c11", jour: "Jeudi", debut: "14:30", fin: "15:15", enseignantId: "ens-fm", groupeId: "g5", discipline: "fr" },
    { id: "c12", jour: "Jeudi", debut: "15:30", fin: "16:15", enseignantId: "ens-fm", groupeId: "g6", discipline: "fr", seanceId: "fr6-s5" },
    { id: "c13", jour: "Samedi", debut: "09:00", fin: "10:00", enseignantId: "ens-fm", groupeId: "g5", discipline: "ma" },
    { id: "c14", jour: "Samedi", debut: "10:15", fin: "11:15", enseignantId: "ens-fm", groupeId: "g6", discipline: "ma" }
  ],
  /* Résultats fictifs du diagnostic : statut par élève et par compétence. */
  suivi: {
    e01: { "fr5-c1": { diag: "EC" }, "fr5-c3": { diag: "NA" }, "fr5-c4": { diag: "EC" }, "ma5-c5": { diag: "NA" }, "ar5-c2": { diag: "EC" }, "ar5-c3": { diag: "NA" } },
    e02: { "fr5-c3": { diag: "EC" }, "fr5-c4": { diag: "A" }, "ma5-c5": { diag: "EC" }, "ar5-c3": { diag: "EC" }, "ar5-c4": { diag: "A" } },
    e03: { "fr5-c1": { diag: "NA" }, "fr5-c2": { diag: "NA" }, "fr5-c3": { diag: "NA" }, "ma5-c2": { diag: "EC" }, "ma5-c5": { diag: "NA" }, "ar5-c1": { diag: "EC" } },
    e04: { "fr5-c3": { diag: "A" }, "fr5-c4": { diag: "EC" }, "ma5-c5": { diag: "A" }, "ar5-c3": { diag: "A" }, "ar5-c4": { diag: "EC" } },
    e05: { "fr5-c3": { diag: "EC" }, "ma5-c4": { diag: "NA" }, "ma5-c5": { diag: "NA" }, "ar5-c2": { diag: "NA" }, "ar5-c3": { diag: "EC" } },
    e06: { "fr5-c4": { diag: "NA" }, "fr5-c5": { diag: "NA" }, "ma5-c5": { diag: "EC" }, "ar5-c4": { diag: "NA" } },
    e07: { "fr5-c1": { diag: "EC" }, "fr5-c3": { diag: "EC" }, "ma5-c3": { diag: "NA" }, "ar5-c3": { diag: "NA" } },
    e08: { "fr5-c3": { diag: "A" }, "ma5-c5": { diag: "EC" }, "ar5-c2": { diag: "A" }, "ar5-c3": { diag: "EC" } },
    e09: { "fr6-c3": { diag: "NA" }, "fr6-c4": { diag: "EC" }, "ma6-c5": { diag: "NA" }, "ar6-c3": { diag: "EC" }, "ar6-c4": { diag: "NA" } },
    e10: { "fr6-c3": { diag: "EC" }, "fr6-c4": { diag: "NA" }, "ma6-c4": { diag: "EC" }, "ma6-c5": { diag: "EC" }, "ar6-c3": { diag: "A" } },
    e11: { "fr6-c2": { diag: "NA" }, "fr6-c3": { diag: "NA" }, "ma6-c5": { diag: "NA" }, "ar6-c1": { diag: "EC" }, "ar6-c4": { diag: "EC" } },
    e12: { "fr6-c3": { diag: "A" }, "fr6-c4": { diag: "EC" }, "ma6-c5": { diag: "A" }, "ar6-c3": { diag: "EC" } },
    e13: { "fr6-c4": { diag: "NA" }, "ma6-c2": { diag: "NA" }, "ma6-c5": { diag: "EC" }, "ar6-c4": { diag: "NA" } },
    e14: { "fr6-c3": { diag: "EC" }, "ma6-c5": { diag: "NA" }, "ar6-c3": { diag: "NA" }, "ar6-c4": { diag: "EC" } },
    e15: { "fr6-c3": { diag: "EC" }, "fr6-c4": { diag: "EC" }, "ma6-c5": { diag: "EC" }, "ar6-c2": { diag: "NA" } },
    e16: { "fr6-c4": { diag: "A" }, "ma6-c5": { diag: "A" }, "ar6-c3": { diag: "EC" }, "ar6-c4": { diag: "A" } }
  },
  affectations: [],
  journal: {}
};
if (typeof module !== "undefined") module.exports = SOUTIEN_FICTIF;
