/* Comptes, droits, échange entre deux ordinateurs, code de secours, copies, et circuit IA avec une réponse simulée.
   Noms fictifs. node droits.js <appli>   (chaque essai crée son propre dossier temporaire) */
const { _electron } = require('playwright'), fs = require('fs'), os = require('os'), path = require('path');
const app = process.argv[2], dir = fs.mkdtempSync(path.join(os.tmpdir(), 'soutien-droits-'));
(async () => {
  let n = 0, ko = 0;
  const t = (x, c, d = '') => { c ? n++ : ko++; if (!c) console.log('ÉCHEC', x, d); };
  const lancer = async s => {
    fs.mkdirSync(dir + s, { recursive: true });
    const el = await _electron.launch({ executablePath: process.env.ELECTRON, args: ['--no-sandbox', app], env: { ...process.env, SOUTIEN_ESSAI: dir + s } }), p = await el.firstWindow();
    p.setDefaultTimeout(8000); p.on('pageerror', e => t('page', 0, e.message)); return [el, p];
  };
  const creer = async (p, nom, ds, mdp) => {
    await p.waitForSelector('#f1'); await p.fill('[name=nom]', nom); for (const d of ds) await p.check(`[value=${d}]`);
    await p.fill('[name=mdp]', mdp); await p.fill('[name=mdp2]', mdp); await p.click('#f1 .btn'); await p.waitForSelector('.code-sec');
    const c = await p.textContent('.code-sec'); await p.click('#dlg .btn'); return c;
  };
  const ev = (p, f, a) => p.evaluate(f, a), erreur = (p, f, a) => p.evaluate(f, a).then(() => '', e => e.message);
  const [e1, p1] = await lancer('/un'), code = await creer(p1, 'PROF Alpha', ['fr', 'ma'], 'motdepasse-1');
  await ev(p1, async () => {
    for (let i = 1; i <= 6; i++) rec('eleves', { id: 'G1-0' + i, groupe: 1, num: i, latin: 'ELEVEFICTIF Numero' + 'ABCDEF'[i - 1], ar: 'متعلمتجريبي ' + 'أبتثجح'[i - 1], actif: true });
    await A.creerBilan('test|ma|1'); const e = DB.evaluations['test-ma-G1'];
    eleves(1).forEach((x, j) => { e.notes[x.id] = { p: 1, v: Object.fromEntries(e.items.map(i => [i.k, j < 2 ? 0 : i.max])), codes: [] }; });
    e.valide = Date.now(); rec('evaluations', e); await sauver('x');
  });

  /* IA : la réponse d'OpenAI est simulée, le reste du circuit est réel */
  await e1.evaluate(({ safeStorage, session }) => {
    safeStorage.isEncryptionAvailable = () => true; safeStorage.encryptString = s => Buffer.from('chiffre:' + Buffer.from(s).toString('base64')); safeStorage.decryptString = b => Buffer.from(b.toString().slice(8), 'base64').toString();
    global.envois = []; session.fromPartition('ia').fetch = async (u, o) => { global.envois.push([u, o.body]); return new Response(global.repIA, { status: global.codeIA || 200 }); };
  });
  t('clé mal formée refusée', await erreur(p1, () => api.cleEnregistrer('abc')));
  t('clé acceptée', !(await erreur(p1, () => api.cleEnregistrer('sk-essai-0123456789abcdefghij'))));
  await ev(p1, () => { location.hash = '#/ia'; }); await p1.waitForSelector('[data-a=envoyerIA]:not(:disabled)');
  const c = await ev(p1, () => ({ champs: Object.keys(IAX.q.text.format.schema.properties), charge: JSON.stringify(IAX.charge) })), id0 = 'Élève 1';
  const rep = Object.fromEntries(c.champs.map(k => [k, k.endsWith('_ar') ? [`يحتاج المتعلم ${id0} إلى دعم.`, 'النسبة 987.'] : [`${id0} a besoin d'aide.`, 'Le taux est de 987 %.']]));
  await e1.evaluate((_, r) => { global.repIA = r; }, JSON.stringify({ status: 'completed', output: [{ content: [{ type: 'output_text', text: JSON.stringify(rep) }] }], usage: { input_tokens: 1500, output_tokens: 700 }, model: 'essai' }));
  await p1.click('[data-a=envoyerIA]'); await p1.click('#dlg [value=oui]'); await p1.waitForSelector('[data-a=rapIA]');
  const env = await e1.evaluate(() => global.envois);
  t('un seul envoi, vers OpenAI', env.length === 1 && env[0][0] === 'https://api.openai.com/v1/responses');
  t('aucun nom envoyé', !/fictif|PROF|متعلمتجريبي|ELHOUAOUES|Ouezzane/i.test(env[0][1])); t('stockage refusé', JSON.parse(env[0][1]).store === false);
  t('nombre inventé signalé', await ev(p1, () => IAX.alertes.length) >= 1);
  await p1.click('[data-a=rapIA]'); await p1.waitForFunction(() => /#\/rapports\/./.test(location.hash)); await p1.waitForSelector('.feuille');
  const rt = await p1.textContent('.feuille');
  t('nom remis localement', /ELEVEFICTIF Numero[A-F] a besoin/.test(rt), `${id0} ${rt.match(/.{30}a besoin/)?.[0]}`); t('nombre inventé exclu du rapport', !rt.includes('987')); t('dépense comptée', await ev(p1, () => dep()) > 0);
  await e1.evaluate(() => { global.codeIA = 429; }); t('erreur OpenAI expliquée', /crédit/.test(await erreur(p1, () => api.ia(IAX.q))));
  t('nom bloqué par le processus principal', /contient un nom/.test(await erreur(p1, () => api.ia({ ...IAX.q, input: 'ELEVEFICTIF NumeroA' }))));
  t('Internet coupé pour la page', await ev(p1, () => fetch('https://example.com').then(() => false, () => true)));

  /* comptes et droits */
  await ev(p1, async () => {
    await api.compteAjouter('ens-ar', 'PROF Beta', 'motdepasse-2'); rec('enseignants', { id: 'ens-ar', nom: 'PROF Beta', nomAr: '', role: 'enseignant', disciplines: ['ar'] });
    await api.compteAjouter('vis', 'Direction', 'motdepasse-3'); rec('enseignants', { id: 'vis', nom: 'Direction', nomAr: '', role: 'consultation', disciplines: [] }); await sauver('comptes');
  });
  const chemin = await ev(p1, () => api.exporterChiffre('echange', 'motfichier-1', { genre: 'echange', de: 'PROF Alpha', cols: Object.fromEntries(COLS.map(c => [c, DB[c]])) }));
  t('échange chiffré', fs.existsSync(chemin) && !fs.readFileSync(chemin, 'latin1').includes('ELEVEFICTIF'));
  const entrer = async (p, id, m) => { await ev(p, () => { void A.verrouiller(); }); await p.waitForSelector('#f2'); await p.selectOption('[name=compte]', id); await p.fill('[name=mdp]', m); await p.click('#f2 .btn'); await p.waitForSelector('.ouvert'); };
  await entrer(p1, 'ens-ar', 'motdepasse-2');
  t('enseignant : autre discipline en lecture', /lecture seule/.test(await erreur(p1, () => A.etatS('FR01-G1|faite'))));
  t('enseignant : sa discipline', !(await erreur(p1, () => A.etatS('AR01-G1|faite'))));
  t('enseignant : pas de gestion de comptes', await erreur(p1, () => api.compteAjouter('z', 'Z', 'motdepasse-9')));
  t('enseignant : pas la clé', await erreur(p1, () => api.cleEnregistrer('sk-essai-0123456789abcdefghij')));
  await entrer(p1, 'vis', 'motdepasse-3');
  t('consultation : aucune écriture', await erreur(p1, () => api.enregistrer(DB))); t('consultation : lit', await ev(p1, () => eleves().length) === 6); t('consultation : imprime', !(await erreur(p1, () => A.jPdf('FR01-G1'))));
  await ev(p1, () => { location.hash = '#/evaluations/test-ma-G1'; }); await p1.waitForSelector('.saisie'); t('consultation : saisie fermée', await p1.locator('.pt:not(:disabled)').count() === 0);

  /* code de secours, copies */
  await ev(p1, () => { void A.verrouiller(); }); await p1.waitForSelector('#f2'); await p1.selectOption('[name=compte]', 'ens-fm'); await p1.click('#oubli'); await p1.fill('#dlg [name=code]', code); await p1.fill('#dlg [name=mdp]', 'nouveau-mdp-1'); await p1.click('#dlg [value=oui]'); await p1.waitForSelector('.ouvert');
  await entrer(p1, 'ens-fm', 'nouveau-mdp-1'); t('code de secours puis nouveau mot de passe', await ev(p1, () => admin())); t('copie automatique', (await ev(p1, () => api.copies())).length >= 1); await e1.close();

  /* second ordinateur */
  const [e2, p2] = await lancer('/deux'); await creer(p2, 'PROF Beta', ['ar'], 'motdepasse-4'); await e2.evaluate((_, x) => { global.essaiFichier = x; }, chemin);
  await ev(p2, () => { void A.importerE(); }); await p2.fill('#dlg [name=m]', 'motfichier-1'); await p2.click('#dlg [value=oui]'); await p2.waitForFunction(() => eleves().length === 6);
  t('second ordinateur : résultats reçus', await ev(p2, () => CALC.evals(DB, { disc: 'ma' }).length) === 1); t('second ordinateur : reste administrateur', await ev(p2, () => admin())); await e2.close();
  console.log(`${n} contrôles réussis, ${ko} échec(s)`); process.exit(ko ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
