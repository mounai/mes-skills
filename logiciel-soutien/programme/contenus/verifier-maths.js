// Vérifie toute réponse qui se calcule : opérations, comparaisons, compléments, durées.
const S = require('./ma-seances.js'); let ok = 0; const main = [], ko = [];
const N = s => String(s).replace(/(\d)\s(?=\d{3})/g, '$1').replace(/,/g, '.');
const ev = e => { e = N(e).replace(/×/g, '*').replace(/÷/g, '/').replace(/−/g, '-'); return /^[\d.\s+*\/()-]+$/.test(e) ? Function('return ' + e)() : null };
const h = s => { let m = /(\d+) h ?(\d+)?/.exec(s); if (m) return m[1] * 60 + +(m[2] || 0); m = /(\d+) min/.exec(s); return m ? +m[1] : null };
function test(n, q, r) {
  const t = N(q), R = N(r); let v = null, m;
  if (m = /^Compare : (.+) … (.+)$/.exec(t) || /^([\d.]+) … ([\d.]+)$/.exec(t)) { const d = ev(m[1]) - ev(m[2]); v = (d > 1e-9 ? '>' : d < -1e-9 ? '<' : '=') === r }
  else if (m = /^De (\d+ h ?\d*) à (\d+ h ?\d*)/.exec(q)) { let d = h(m[2]) - h(m[1]); if (d < 0) d += 1440; v = d === h(r) }
  else if (m = /^(\d+ h \d+) ([+−]) (.+)$/.exec(q)) v = h(m[1]) + (m[2] === '+' ? 1 : -1) * h(m[3]) === h(r);
  else if (m = /^(\d+) ÷ (\d+)$/.exec(t)) { const Q = /quotient (\d+). reste (\d+)/.exec(R); v = Q ? Math.floor(m[1] / m[2]) == Q[1] && m[1] % m[2] == Q[2] : m[1] / m[2] == R }
  else if (m = /^(\d+) % de ([\d.]+)/.exec(t)) v = Math.abs(m[1] * m[2] / 100 - parseFloat(R)) < 1e-9;
  else if (m = /^(.+) \+ … = (.+)$/.exec(t)) { const a = ev(m[1]); if (a != null) v = Math.abs(a + ev(R) - ev(m[2])) < 1e-9 }
  else if (m = /^… \+ (.+) = (.+)$/.exec(t)) v = Math.abs(ev(R) + ev(m[1]) - ev(m[2])) < 1e-9;
  else if ((m = /^([\d.\/\s+×÷−*()-]+)$/.exec(t)) && ev(t) != null && ev(R) != null) v = Math.abs(ev(t) - ev(R)) < 1e-9;
  else if (m = /^(Périmètre|Aire) d'un (carré|rectangle) de (\d+) \w+(?: sur (\d+))?/.exec(q)) { const a = +m[3], b = +(m[4] || a); v = parseInt(r) === (m[1] === 'Aire' ? a * b : 2 * (a + b)) }
  if (v === null) main.push(`${n} | ${q} => ${r}`); else if (v) ok++; else ko.push(`${n} | ${q} => ${r}`);
}
for (const s of S) if (s.cm) { for (const l of [s.cm.items, s.guide, s.A, s.B, s.C, s.billet, s.remed[1], [[s.err.q, s.err.juste]]]) for (const [q, r] of l) test(s.n, q, r);
  for (const p of [...Object.values(s.pb).map(x => x[1]), s.reinv[1], s.sit.rep, s.modele.rep, ...s.modele.pas.map(x => x[0])]) for (const m of N(p).matchAll(/([\d.]+(?: [+−×÷] [\d.]+)+) = ([\d.]+\d|\d)/g)) { const e = ev(m[1]); Math.abs(e - m[2]) < 1e-9 ? ok++ : ko.push(s.n + ' texte | ' + m[0]) } }
console.log('justes', ok, '| fausses', ko); if (process.argv[2]) console.log(main.join('\n')); process.exit(ko.length ? 1 : 0);
