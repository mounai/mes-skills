/* Génère app/icones.js : icônes SVG (jeu Lucide, licence ISC, via react-icons) pour l'interface. */
const React = require("react"), { renderToStaticMarkup } = require("react-dom/server"), L = require("react-icons/lu"), fs = require("fs"), path = require("path");
const choix = {
  accueil: "LuLayoutDashboard", emploi: "LuCalendarDays", groupes: "LuUsers", programme: "LuRoute", seances: "LuPresentation",
  journal: "LuNotebookPen", parametres: "LuSettings", projeter: "LuMonitorPlay", imprimer: "LuPrinter", word: "LuFileText",
  pptx: "LuFileSliders", modifier: "LuPencil", ajouter: "LuPlus", suppr: "LuTrash2", horloge: "LuClock", alerte: "LuTriangleAlert",
  ok: "LuCircleCheck", livre: "LuBookOpen", calcul: "LuCalculator", langue: "LuLanguages", cible: "LuTarget", eclair: "LuZap",
  fleche: "LuArrowRight", gauche: "LuChevronLeft", droite: "LuChevronRight", import: "LuUpload", export: "LuDownload",
  ampoule: "LuLightbulb", eleve: "LuUser", etoile: "LuSparkles", sauver: "LuSave", reprise: "LuRotateCcw", tache: "LuListChecks",
  quitter: "LuX", plein: "LuMaximize", menu: "LuMenu"
};
const out = {};
for (const [k, n] of Object.entries(choix)) {
  if (!L[n]) throw new Error("icône absente : " + n);
  out[k] = renderToStaticMarkup(React.createElement(L[n], { size: "1em", "aria-hidden": "true", focusable: "false" }));
}
fs.writeFileSync(path.join(__dirname, "..", "app", "icones.js"), "/* Icônes Lucide (licence ISC), générées par outils/generer-icones.js */\nvar ICONES = " + JSON.stringify(out) + ";\nfunction ico(n) { return ICONES[n] || \"\"; }\n");
console.log(Object.keys(out).length, "icônes");
