/* Construit l'application de bureau pour macOS (Apple Silicon et Intel) et Windows.
 * Usage : node bureau/construire.js [darwin-arm64|darwin-x64|win32-x64 ...] */
const { packager } = require("@electron/packager");
const fs = require("fs"), path = require("path");
const RACINE = path.join(__dirname, ".."), ETAPE = path.join(require("os").tmpdir(), "soutien-app"), SORTIE = path.join(RACINE, "dist");
const cibles = process.argv.slice(2).length ? process.argv.slice(2) : ["darwin-arm64", "win32-x64"];
fs.rmSync(ETAPE, { recursive: true, force: true }); fs.mkdirSync(ETAPE, { recursive: true });
for (const e of ["index.html", "app", "data", "vendor", "ressources", "LISEZMOI.md"]) fs.cpSync(path.join(RACINE, e), path.join(ETAPE, e), { recursive: true });
for (const e of ["main.js", "preload.js", "icone.png"]) fs.copyFileSync(path.join(__dirname, e), path.join(ETAPE, e));
const version = require(path.join(RACINE, "package.json")).version || "1.0.0";
fs.writeFileSync(path.join(ETAPE, "package.json"), JSON.stringify({ name: "soutien-scolaire", productName: "Soutien scolaire", version, main: "main.js", description: "Logiciel de soutien scolaire 5AEP/6AEP" }, null, 1));
(async () => {
  for (const c of cibles) {
    const [platform, arch] = c.split("-");
    const chemins = await packager({ dir: ETAPE, out: SORTIE, overwrite: true, platform, arch, name: "Soutien scolaire", executableName: platform === "win32" ? "Soutien scolaire" : undefined,
      appBundleId: "ma.soutien.scolaire", appCategoryType: "public.app-category.education", icon: platform === "darwin" ? path.join(__dirname, "icone.icns") : undefined,
      electronVersion: require(path.join(RACINE, "node_modules/electron/package.json")).version, prune: false, asar: false, appCopyright: "Logiciel de soutien 5AEP-6AEP" });
    console.log("OK", chemins.join(", "));
  }
})().catch(e => { console.error(e); process.exit(1); });
