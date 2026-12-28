/* Coffre : une clé de données aléatoire chiffre la base (AES-256-GCM). Chaque mot de passe, et le code de secours, chiffrent une copie de cette clé (scrypt). */
const c = require('crypto'), fs = require('fs'), path = require('path');
const SC = { N: 32768, r: 8, p: 1, maxmem: 128 * 1024 * 1024 }, kdf = (m, sel) => c.scryptSync(String(m).normalize('NFKC'), sel, 32, SC);
const chiffrer = (k, buf) => { const iv = c.randomBytes(12), x = c.createCipheriv('aes-256-gcm', k, iv), d = Buffer.concat([x.update(buf), x.final()]); return Buffer.concat([Buffer.from('SOU4'), iv, x.getAuthTag(), d]); };
const dechiffrer = (k, b) => { if (b.subarray(0, 4).toString() !== 'SOU4') throw Error('Fichier non reconnu'); const x = c.createDecipheriv('aes-256-gcm', k, b.subarray(4, 16)); x.setAuthTag(b.subarray(16, 32)); try { return Buffer.concat([x.update(b.subarray(32)), x.final()]); } catch { throw Error('Mot de passe incorrect ou fichier modifié'); } };
const avecMdp = (mdp, buf) => { const s = c.randomBytes(16); return Buffer.concat([s, chiffrer(kdf(mdp, s), buf)]); }, sansMdp = (mdp, b) => dechiffrer(kdf(mdp, b.subarray(0, 16)), b.subarray(16));
const ecrireSur = (f, b) => { fs.mkdirSync(path.dirname(f), { recursive: true }); const t = f + '.tmp', h = fs.openSync(t, 'w', 0o600); fs.writeSync(h, b); fs.fsyncSync(h); fs.closeSync(h); fs.renameSync(t, f); };
const ALPH = 'ABCDEFGHJKLMNPQRSTUVWXYZ23456789', code = () => Array.from(c.randomBytes(20), x => ALPH[x % 32]).join('').replace(/(.{5})(?=.)/g, '$1-'), netCode = s => String(s).toUpperCase().replace(/[^A-Z0-9]/g, '');
class Coffre {
  constructor(dossier) { this.d = dossier; this.fc = path.join(dossier, 'comptes.json'); this.fb = path.join(dossier, 'donnees.soutien'); this.fs = path.join(dossier, 'sauvegardes'); this.k = null; this.essais = 0; }
  comptes() { return fs.existsSync(this.fc) ? JSON.parse(fs.readFileSync(this.fc, 'utf8')) : { v: 1, comptes: [], secours: null }; }
  ecrireComptes(x) { ecrireSur(this.fc, Buffer.from(JSON.stringify(x))); }
  existe() { return fs.existsSync(this.fb); }
  creer(id, nom, mdp, base) { if (this.existe()) throw Error('Une base existe déjà'); this.verifier(mdp); this.k = c.randomBytes(32); const s = code(); this.ecrireComptes({ v: 1, comptes: [{ id, nom, cle: avecMdp(mdp, this.k).toString('base64') }], secours: avecMdp(netCode(s), this.k).toString('base64') }); this.enregistrer(base); return s; }
  verifier(m) { if (String(m).length < 8) throw Error('Le mot de passe doit avoir au moins 8 caractères'); }
  ouvrir(id, mdp) { const x = this.comptes().comptes.find(a => a.id === id); if (!x) throw Error('Compte inconnu'); this.k = sansMdp(mdp, Buffer.from(x.cle, 'base64')); return this.lire(); }
  secours(id, codeS, mdp) { this.verifier(mdp); const x = this.comptes(); this.k = sansMdp(netCode(codeS), Buffer.from(x.secours, 'base64')); this.poserMdp(id, null, mdp); return this.lire(); }
  poserMdp(id, nom, mdp) { this.verifier(mdp); const x = this.comptes(), a = x.comptes.find(y => y.id === id), cle = avecMdp(mdp, this.k).toString('base64'); if (a) { a.cle = cle; if (nom) a.nom = nom; } else x.comptes.push({ id, nom, cle }); this.ecrireComptes(x); }
  controler(id, mdp) { const x = this.comptes().comptes.find(a => a.id === id); sansMdp(mdp, Buffer.from(x.cle, 'base64')); return true; }
  retirer(id) { const x = this.comptes(); x.comptes = x.comptes.filter(a => a.id !== id); this.ecrireComptes(x); }
  nouveauSecours() { const x = this.comptes(), s = code(); x.secours = avecMdp(netCode(s), this.k).toString('base64'); this.ecrireComptes(x); return s; }
  lire(f = this.fb) { return JSON.parse(dechiffrer(this.k, fs.readFileSync(f)).toString('utf8')); }
  enregistrer(base) { if (!this.k) throw Error('Session fermée'); if (this.existe()) this.copieDuJour(); ecrireSur(this.fb, chiffrer(this.k, Buffer.from(JSON.stringify(base)))); }
  copieDuJour() { const f = path.join(this.fs, new Date().toISOString().slice(0, 10) + '.soutien'); if (fs.existsSync(f)) return; fs.mkdirSync(this.fs, { recursive: true }); fs.copyFileSync(this.fb, f); const l = this.copies(); for (const x of l.slice(60)) fs.unlinkSync(path.join(this.fs, x.f)); }
  copies() { return fs.existsSync(this.fs) ? fs.readdirSync(this.fs).filter(f => f.endsWith('.soutien')).sort().reverse().map(f => ({ f, taille: fs.statSync(path.join(this.fs, f)).size })) : []; }
  restaurer(f) { if (path.basename(f) !== f) throw Error('Refusé'); const b = this.lire(path.join(this.fs, f)); ecrireSur(path.join(this.fs, 'avant-restauration-' + Date.now() + '.soutien'), fs.readFileSync(this.fb)); this.enregistrer(b); return b; }
  exporter(mdp, obj) { this.verifier(mdp); return avecMdp(mdp, Buffer.from(JSON.stringify(obj))); }
  importer(mdp, buf) { return JSON.parse(sansMdp(mdp, buf).toString('utf8')); }
  fermer() { this.k?.fill(0); this.k = null; }
}
module.exports = { Coffre };
