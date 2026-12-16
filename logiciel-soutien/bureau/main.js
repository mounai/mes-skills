/* Application de bureau (Electron) : ouvre le logiciel dans sa propre fenêtre.
 * Les données restent enregistrées dans le profil de l'application. */
const { app, BrowserWindow, shell, Menu, ipcMain } = require("electron");
const path = require("path"), fs = require("fs");

/* Les supports sont copiés dans Documents/Soutien scolaire puis ouverts avec PowerPoint, Word ou Excel.
 * Une copie déjà présente n'est jamais écrasée : les modifications de l'enseignant sont conservées. */
ipcMain.handle("ouvrir-ressource", async (_e, rel) => {
  const propre = path.normalize(String(rel));
  if (!/^ressources[\\/]/.test(propre) || propre.includes("..")) return "refusé";
  const source = path.join(__dirname, propre);
  const dossier = path.join(app.getPath("documents"), "Soutien scolaire", path.basename(path.dirname(propre)));
  fs.mkdirSync(dossier, { recursive: true });
  const cible = path.join(dossier, path.basename(propre));
  if (!fs.existsSync(cible)) fs.copyFileSync(source, cible);
  const err = await shell.openPath(cible);
  return err || cible;
});

function creerFenetre() {
  const fen = new BrowserWindow({
    width: 1440, height: 900, minWidth: 980, minHeight: 640,
    title: "Soutien scolaire 5AEP · 6AEP", backgroundColor: "#083f41", show: false,
    icon: path.join(__dirname, "icone.png"),
    webPreferences: { contextIsolation: true, sandbox: true, spellcheck: false, preload: path.join(__dirname, "preload.js") }
  });
  fen.once("ready-to-show", () => fen.show());
  fen.loadFile(path.join(__dirname, "index.html"));
  /* Liens vers des sites (références) : navigateur du système. */
  fen.webContents.setWindowOpenHandler(({ url }) => { if (/^https?:/.test(url)) shell.openExternal(url); return { action: "deny" }; });
}

const modele = [
  ...(process.platform === "darwin" ? [{ label: app.name, submenu: [{ role: "about", label: "À propos" }, { type: "separator" }, { role: "hide", label: "Masquer" }, { role: "quit", label: "Quitter" }] }] : []),
  { label: "Édition", submenu: [{ role: "undo", label: "Annuler" }, { role: "redo", label: "Rétablir" }, { type: "separator" }, { role: "cut", label: "Couper" }, { role: "copy", label: "Copier" }, { role: "paste", label: "Coller" }, { role: "selectAll", label: "Tout sélectionner" }] },
  { label: "Affichage", submenu: [{ role: "reload", label: "Recharger" }, { role: "togglefullscreen", label: "Plein écran" }, { type: "separator" }, { role: "zoomIn", label: "Agrandir" }, { role: "zoomOut", label: "Réduire" }, { role: "resetZoom", label: "Taille normale" }] }
];
app.whenReady().then(() => {
  Menu.setApplicationMenu(Menu.buildFromTemplate(modele));
  creerFenetre();
  app.on("activate", () => { if (BrowserWindow.getAllWindows().length === 0) creerFenetre(); });
});
app.on("window-all-closed", () => { if (process.platform !== "darwin") app.quit(); });
