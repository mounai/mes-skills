/* Processus principal : fichiers, chiffrement, impression, Word, et seul point de sortie vers Internet (OpenAI, sur action de l'enseignant). */
const { app, BrowserWindow, ipcMain, dialog, shell, Menu, safeStorage, session } = require('electron'), fs = require('fs'), path = require('path'), { Coffre } = require('./coffre');
const ESSAI = process.env.SOUTIEN_ESSAI; if (ESSAI) app.setPath('userData', path.join(ESSAI, 'profil'));
app.commandLine.appendSwitch('lang', 'fr'); for (const s of ['disable-component-update', 'disable-background-networking', 'disable-domain-reliability', 'disable-sync']) app.commandLine.appendSwitch(s);
let fen, coffre, role = null, compte = null; const RES = path.join(__dirname, 'ressources'), docs = () => { const d = ESSAI ? path.join(ESSAI, 'documents') : path.join(app.getPath('documents'), 'Soutien scolaire'); fs.mkdirSync(d, { recursive: true }); return d; };
const propre = s => String(s).replace(/[\\/:*?"<>|\u0000-\u001f]/g, ' ').replace(/\s+/g, ' ').trim().slice(0, 120) || 'document';
const ouvrirF = async f => { if (ESSAI) return f; const e = await shell.openPath(f); if (e) shell.showItemInFolder(f); return f; };
/* Supports de français et de mathématiques : lus dans le dossier « soutien-final2 » de l'enseignant, jamais copiés dans le logiciel. Leurs chemins commencent par @. */
const bonDossier = d => { try { return !!d && ['2 Français', '3 Mathématiques'].every(x => fs.readdirSync(d).some(n => n.normalize('NFC') === x)); } catch { return false; } }, fDossier = () => path.join(app.getPath('userData'), 'dossier-supports.txt');
function dossierSupports() {
  let c = []; try { c.push(fs.readFileSync(fDossier(), 'utf8').trim()); } catch { /* pas encore choisi */ }
  if (ESSAI) c.push(process.env.SOUTIEN_DOSSIER); else for (const b of ['desktop', 'documents', 'downloads']) for (const s of ['soutien-final2', 'Soutien-final/soutien-final2']) c.push(path.join(app.getPath(b), s));
  return c.find(bonDossier) || null;
}
const trouver = rel => { rel = String(rel); if (!rel.startsWith('@')) return interne(rel); const d = dossierSupports(); if (!d) throw Error('Dossier « soutien-final2 » introuvable. Ouvrir Paramètres, puis « Choisir le dossier des supports ».'); let f = path.normalize(path.join(d, rel.slice(1))); if (!f.startsWith(d + path.sep)) throw Error('Document introuvable'); if (!fs.existsSync(f)) f = [f.normalize('NFD'), f.normalize('NFC')].find(x => fs.existsSync(x)); if (!f) throw Error('Document absent du dossier des supports : ' + rel.slice(1)); return f; };
const interne = rel => { const f = path.normalize(path.join(RES, String(rel))); if (!f.startsWith(RES + path.sep) || !fs.existsSync(f)) throw Error('Document introuvable : ' + rel); return f; };
/* Quand les supports fournis sont corrigés, les anciennes copies sont mises de côté sous un autre nom, jamais supprimées. */
const SUPPORTS = '5.0.0';
function rangerSupports() {
  const d = path.join(docs(), 'Supports'), m = path.join(d, '.version'); if (fs.existsSync(m) && fs.readFileSync(m, 'utf8') === SUPPORTS) return;
  if (fs.existsSync(d)) { let n = 1, c = path.join(docs(), 'Supports (anciennes copies)'); while (fs.existsSync(c)) c = path.join(docs(), `Supports (anciennes copies ${++n})`); try { fs.renameSync(d, c); } catch { throw Error('Fermez les documents ouverts dans PowerPoint et Word, puis réessayez : les supports corrigés doivent remplacer les anciens.'); } }
  fs.mkdirSync(d, { recursive: true }); fs.writeFileSync(m, SUPPORTS);
}
async function demander(nom, ext, titre) { if (ESSAI) return path.join(docs(), propre(nom) + '.' + ext); const r = await dialog.showSaveDialog(fen, { title: titre, defaultPath: path.join(docs(), propre(nom) + '.' + ext), filters: [{ name: ext.toUpperCase(), extensions: [ext] }] }); return r.canceled ? null : r.filePath; }
async function choisir(ext, titre) { if (ESSAI) return process.env.SOUTIEN_FICHIER || global.essaiFichier; const r = await dialog.showOpenDialog(fen, { title: titre, properties: ['openFile'], filters: [{ name: titre, extensions: ext }] }); return r.canceled ? null : r.filePaths[0]; }
const ecrit = () => { if (role === 'consultation' || !role) throw Error('Ce compte permet seulement la consultation'); }, admin = () => { if (role !== 'administrateur') throw Error('Action réservée à l\'administrateur'); };
const entrer = (b, id) => { compte = id; role = b.enseignants?.[id]?.role || 'enseignant'; coffre.essais = 0; return b; };
async function page(html, opt) {
  const w = new BrowserWindow({ show: false, webPreferences: { sandbox: true, contextIsolation: true } });
  try { await w.loadFile(path.join(__dirname, 'impression.html')); await w.webContents.executeJavaScript(`document.body.innerHTML=${JSON.stringify(html).replace(/</g, '\\u003c')};document.fonts.ready.then(()=>1)`); return await opt(w); } finally { if (!w.isDestroyed()) w.destroy(); }
}
const versPdf = (html, paysage) => page(html, w => w.webContents.printToPDF({ pageSize: 'A4', landscape: !!paysage, printBackground: true, preferCSSPageSize: false, margins: { top: .45, bottom: .5, left: .5, right: .5 }, displayHeaderFooter: true, headerTemplate: '<span></span>', footerTemplate: '<div style="font-size:8px;width:100%;text-align:center;color:#555"><span class="pageNumber"></span> / <span class="totalPages"></span></div>' }));
const API = {
  etat: () => ({ existe: coffre.existe(), comptes: coffre.comptes().comptes.map(({ id, nom }) => ({ id, nom })), version: app.getVersion(), systeme: process.platform }),
  creer: (id, nom, mdp, base) => { const s = coffre.creer(id, nom, mdp, base); entrer(base, id); return s; },
  ouvrir: async (id, mdp) => { if (coffre.essais >= 5) await new Promise(r => setTimeout(r, Math.min(30000, 2000 * (coffre.essais - 4)))); try { return entrer(coffre.ouvrir(id, mdp), id); } catch (e) { coffre.essais++; throw e; } },
  secours: (id, code, mdp) => entrer(coffre.secours(id, code, mdp), id),
  nouveauSecours: () => { admin(); return coffre.nouveauSecours(); },
  verrouiller: () => { coffre.fermer(); role = compte = null; return true; },
  enregistrer: b => { ecrit(); if (!b || !b.eleves || !b.reglages) throw Error('Données incomplètes, enregistrement refusé'); if (role !== 'administrateur') { const a = coffre.lire(); if (JSON.stringify(a.enseignants) !== JSON.stringify(b.enseignants)) throw Error('Seul l\'administrateur modifie les comptes'); } coffre.enregistrer(b); role = b.enseignants?.[compte]?.role || role; return true; },
  compteAjouter: (id, nom, mdp) => { admin(); coffre.poserMdp(id, nom, mdp); return true; },
  compteRetirer: id => { admin(); if (id === compte) throw Error('Impossible de supprimer le compte ouvert'); coffre.retirer(id); return true; },
  changerMdp: (ancien, nouveau) => { coffre.controler(compte, ancien); coffre.poserMdp(compte, null, nouveau); return true; },
  copies: () => coffre.copies(), restaurerCopie: f => { admin(); return entrer(coffre.restaurer(f), compte); },
  exporterChiffre: async (nom, mdp, obj) => { const b = coffre.exporter(mdp, obj), f = await demander(nom, 'soutien', 'Enregistrer le fichier chiffré'); if (!f) return null; fs.writeFileSync(f, b); return f; },
  importerChiffre: async mdp => { ecrit(); const f = await choisir(['soutien'], 'Fichier du logiciel de soutien'); return f ? coffre.importer(mdp, fs.readFileSync(f)) : null; },
  lireExcel: async () => { ecrit(); const f = await choisir(['xlsx', 'xls', 'csv'], 'Liste Excel'); return f ? { nom: path.basename(f), octets: fs.readFileSync(f) } : null; },
  ecrireOctets: async (nom, ext, o) => { if (!['xlsx', 'csv', 'json'].includes(ext)) throw Error('Refusé'); const f = await demander(nom, ext, 'Enregistrer'); if (!f) return null; fs.writeFileSync(f, Buffer.from(o)); return ouvrirF(f); },
  pdf: async (nom, html, paysage, muet) => { const f = muet ? path.join(docs(), muet, propre(nom) + '.pdf') : await demander(nom, 'pdf', 'Enregistrer en PDF'); if (!f) return null; fs.mkdirSync(path.dirname(f), { recursive: true }); fs.writeFileSync(f, await versPdf(html, paysage)); return muet ? f : ouvrirF(f); },
  imprimer: async (html, paysage) => { if (ESSAI) return (await versPdf(html, paysage)).length; return page(html, w => new Promise((ok, ko) => w.webContents.print({ silent: false, printBackground: true, landscape: !!paysage, pageSize: 'A4' }, (r, m) => r || /cancel/i.test(m) ? ok(r) : ko(Error('Impression impossible : ' + m))))); },
  word: async (nom, type, d, pied, titre, muet) => { const f = muet ? path.join(docs(), muet, propre(nom) + '.docx') : await demander(nom, 'docx', 'Enregistrer en Word'); if (!f) return null; fs.mkdirSync(path.dirname(f), { recursive: true }); await require('./word').ecrire(f, type, d, pied, titre); return muet ? f : ouvrirF(f); },
  dossierSup: () => { const d = dossierSupports(); return { chemin: d }; },
  choisirSup: async () => { let d = process.env.SOUTIEN_DOSSIER; if (!ESSAI) { const r = await dialog.showOpenDialog(fen, { title: 'Choisir le dossier soutien-final2', properties: ['openDirectory'] }); if (r.canceled) return null; d = r.filePaths[0]; } if (!bonDossier(d)) { const s = path.join(String(d), 'soutien-final2'); if (bonDossier(s)) d = s; else throw Error('Ce dossier ne contient pas « 2 Français » et « 3 Mathématiques ». Choisir le dossier « soutien-final2 ».'); } fs.writeFileSync(fDossier(), d); return { chemin: d }; },
  ressource: rel => { if (String(rel).startsWith('@')) return ouvrirF(trouver(rel)); rangerSupports(); const s = interne(rel), d = path.join(docs(), 'Supports', path.dirname(String(rel))); fs.mkdirSync(d, { recursive: true }); const c = path.join(d, path.basename(s)); if (!fs.existsSync(c)) fs.copyFileSync(s, c); return ouvrirF(c); },
  fusionner: async (nom, rels, muet) => { const { PDFDocument } = require('pdf-lib'), o = await PDFDocument.create(); for (const r of rels) { const x = await PDFDocument.load(fs.readFileSync(trouver(r.rel || r))); (await o.copyPages(x, r.p || x.getPageIndices())).forEach(p => o.addPage(p)); } const f = muet ? path.join(docs(), muet, propre(nom) + '.pdf') : await demander(nom, 'pdf', 'Enregistrer le document groupé'); if (!f) return null; fs.mkdirSync(path.dirname(f), { recursive: true }); fs.writeFileSync(f, await o.save()); return muet ? f : ouvrirF(f); },
  dossier: s => { const d = path.join(docs(), s ? propre(s) : ''); fs.mkdirSync(d, { recursive: true }); if (!ESSAI) shell.openPath(d); return d; },
  copierRessource: (rel, sous) => { const s = trouver(rel), d = path.join(docs(), sous); if (!path.normalize(d).startsWith(docs())) throw Error('Refusé'); fs.mkdirSync(d, { recursive: true }); fs.copyFileSync(s, path.join(d, path.basename(s))); return true; },
  cleEtat: () => ({ presente: fs.existsSync(fCle()), possible: safeStorage.isEncryptionAvailable() }),
  cleEnregistrer: k => { admin(); k = String(k).trim(); if (!/^sk-[\w-]{20,}$/.test(k)) throw Error('Cette clé n\'a pas la forme attendue (sk-…)'); if (!safeStorage.isEncryptionAvailable()) throw Error('Le coffre du système n\'est pas disponible : la clé n\'est pas enregistrée'); fs.writeFileSync(fCle(), safeStorage.encryptString(k), { mode: 0o600 }); return true; },
  cleEffacer: () => { admin(); fs.rmSync(fCle(), { force: true }); return true; },
  ia: async q => {
    ecrit(); const ok = ['model', 'store', 'instructions', 'input', 'max_output_tokens', 'text']; if (Object.keys(q).some(k => !ok.includes(k)) || q.store !== false) throw Error('Demande refusée'); if (!fs.existsSync(fCle())) throw Error('Aucune clé API enregistrée');
    const b = coffre.lire(), t = JSON.stringify(q).toLowerCase(); for (const e of [...Object.values(b.eleves), ...Object.values(b.enseignants)]) for (const n of [e.latin, e.ar, e.nom, e.nomAr]) if (n && t.includes(String(n).toLowerCase())) throw Error('Envoi bloqué : la demande contient un nom');
    const cle = safeStorage.decryptString(fs.readFileSync(fCle())); let r; try { r = await session.fromPartition('ia').fetch('https://api.openai.com/v1/responses', { method: 'POST', headers: { 'Content-Type': 'application/json', Authorization: 'Bearer ' + cle }, body: JSON.stringify(q), signal: AbortSignal.timeout(120000) }); } catch (e) { throw Error('Connexion impossible. Le rapport standard reste disponible sans Internet.'); }
    const j = await r.json().catch(() => ({})); if (!r.ok) throw Error(({ 401: 'Clé API refusée', 429: 'Limite ou crédit OpenAI épuisé', 404: 'Modèle indisponible pour ce compte' })[r.status] || `Erreur OpenAI ${r.status}`); if (j.status && j.status !== 'completed') throw Error('Réponse incomplète : ' + (j.incomplete_details?.reason || j.status));
    const c = (j.output || []).flatMap(x => x.content || []), s = c.find(x => x.type === 'output_text'); if (!s) throw Error('Réponse vide ou refusée'); return { texte: s.text, usage: j.usage, modele: j.model };
  }
};
const fCle = () => path.join(app.getPath('userData'), 'cle-api.bin');
ipcMain.handle('api', async (e, nom, a) => { if (e.senderFrame.url.split(/[?#]/)[0] !== require('url').pathToFileURL(path.join(__dirname, 'index.html')).href) return { err: 'Refusé' }; try { if (!Object.hasOwn(API, nom)) throw Error('Fonction inconnue'); return { ok: await API[nom](...a) }; } catch (x) { return { err: x.message }; } });
app.whenReady().then(() => {
  coffre = new Coffre(path.join(app.getPath('userData'), 'base'));
  session.defaultSession.webRequest.onBeforeRequest((d, cb) => cb({ cancel: !/^(file|devtools|data|blob):/.test(d.url) })); session.defaultSession.setPermissionRequestHandler((_w, _p, cb) => cb(false));
  const m = r => ({ role: r[0], label: r[1] }); Menu.setApplicationMenu(Menu.buildFromTemplate([...(process.platform === 'darwin' ? [{ label: app.name, submenu: [m(['about', 'À propos']), { type: 'separator' }, m(['hide', 'Masquer']), m(['quit', 'Quitter'])] }] : []), { label: 'Édition', submenu: [m(['undo', 'Annuler']), m(['redo', 'Rétablir']), { type: 'separator' }, m(['cut', 'Couper']), m(['copy', 'Copier']), m(['paste', 'Coller']), m(['selectAll', 'Tout sélectionner'])] }, { label: 'Affichage', submenu: [m(['togglefullscreen', 'Plein écran']), m(['zoomIn', 'Agrandir']), m(['zoomOut', 'Réduire']), m(['resetZoom', 'Taille normale'])] }]));
  const creer = () => { fen = new BrowserWindow({ width: 1440, height: 900, minWidth: 1000, minHeight: 640, title: 'Soutien scolaire', backgroundColor: '#f3f5f4', show: false, icon: path.join(__dirname, 'icone.png'), webPreferences: { contextIsolation: true, sandbox: true, nodeIntegration: false, spellcheck: false, preload: path.join(__dirname, 'preload.js') } }); fen.once('ready-to-show', () => fen.show()); fen.loadFile(path.join(__dirname, 'index.html')); fen.webContents.setWindowOpenHandler(() => ({ action: 'deny' })); fen.webContents.on('will-navigate', e => e.preventDefault()); };
  creer(); app.on('activate', () => { if (!BrowserWindow.getAllWindows().length) creer(); });
});
app.on('window-all-closed', () => { if (process.platform !== 'darwin') app.quit(); });
