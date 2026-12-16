/* Programme annuel (24 semaines jusqu'à fin juin), calendrier réglable, séance du jour par créneau,
 * et comptes enseignants (Mounaim : français + maths ; Mohamed : arabe). Chargé après store.js. */
var Programme = (function () {
  var P = window.SOUTIEN_PROGRAMME, S = Store;
  /* Les 336 séances programmées rejoignent la liste générale des séances. */
  if (window.SOUTIEN_SEANCES_PROGRAMME && !window._programmeFusionne) {
    SOUTIEN_SEANCES.push.apply(SOUTIEN_SEANCES, SOUTIEN_SEANCES_PROGRAMME);
    window._programmeFusionne = true;
  }
  var INDEX = {};
  SOUTIEN_SEANCES.forEach(function (s) { INDEX[s.id] = s; });

  /* ------------------------------------------------------------ comptes et migration des données */
  var ENSEIGNANTS = [
    { id: "ens-fm", nom: "Mounaim", disciplines: ["fr", "ma"], role: "frma" },
    { id: "ens-ar", nom: "Mohamed", disciplines: ["ar"], role: "ar" }
  ];
  var SLOTS = { c01: "A", c02: "A", c03: "B", c04: "B", c05: "C", c06: "C", c07: "A", c08: "A", c09: "A", c10: "A", c11: "B", c12: "B", c13: "B", c14: "B" };
  function migrer() {
    var e = S.etat;
    if ((e.versionProgramme || 0) >= 2) return;
    ENSEIGNANTS.forEach(function (n) {
      var x = S.enseignant(n.id);
      if (x) { if (/FICTIF|Enseignant·e/i.test(x.nom)) x.nom = n.nom; x.role = n.role; x.disciplines = n.disciplines.slice(); }
      else e.enseignants.push(JSON.parse(JSON.stringify(n)));
    });
    e.creneaux.forEach(function (c) { if (!c.slot && SLOTS[c.id]) c.slot = SLOTS[c.id]; if (c.slot) delete c.seanceId; });
    attribuerSlots();
    var et = e.etablissement = e.etablissement || {};
    if (!et.nom || /à renseigner/.test(et.nom)) et.nom = "ELHOUAOUES";
    if (!et.direction || /à renseigner/.test(et.direction)) et.direction = "Direction provinciale d'Ouezzane";
    if (!et.academie || /à renseigner/.test(et.academie)) et.academie = "AREF Tanger-Tétouan-Al Hoceïma";
    e.calendrier = e.calendrier || { debut: P.calendrier.debut, vacances: P.calendrier.vacances.slice() };
    e.comptes = e.comptes || {};
    e.versionProgramme = 2;
    S.sauver();
  }
  /* Créneaux importés sans lettre : A, B, C dans l'ordre de la semaine pour chaque groupe et discipline. */
  function attribuerSlots() {
    var vus = {};
    S.etat.creneaux.slice().sort(function (a, b) { return S.JOURS.indexOf(a.jour) - S.JOURS.indexOf(b.jour) || S.minutes(a.debut) - S.minutes(b.debut); }).forEach(function (c) {
      var k = c.groupeId + c.discipline; vus[k] = vus[k] || [];
      if (c.slot) { vus[k].push(c.slot); return; }
      var lettres = c.discipline === "ar" ? ["A", "B", "C"] : ["A", "B"];
      c.slot = lettres.filter(function (l) { return vus[k].indexOf(l) < 0; })[0] || "";
      vus[k].push(c.slot);
    });
  }

  /* ------------------------------------------------------------ calendrier */
  function cal() { return S.etat.calendrier || P.calendrier; }
  function lundis() {
    var c = cal(), vac = {}, r = [], d = new Date(c.debut + "T12:00:00");
    (c.vacances || []).forEach(function (v) { vac[S.iso(S.lundiDe(new Date(v + "T12:00:00")))] = true; });
    d = S.lundiDe(d);
    while (r.length < P.calendrier.semaines) {
      var i = S.iso(d);
      if (!vac[i]) r.push(i);
      d.setDate(d.getDate() + 7);
      if (r.length === 0 && d.getFullYear() > 2100) break;
    }
    return r;
  }
  function semaineDe(dateIso) {
    var l = S.iso(S.lundiDe(new Date(dateIso + "T12:00:00"))), L = lundis();
    var k = L.indexOf(l); return k < 0 ? null : k + 1;
  }
  function lundiDeSemaine(n) { return lundis()[n - 1]; }
  function pad(n) { return (n < 10 ? "0" : "") + n; }
  function idSeance(disc, niveau, semaine, slot) { return "p-" + disc + niveau.charAt(0) + "-s" + pad(semaine) + "-" + slot; }
  /* Séance prévue pour un créneau à une date donnée (programme annuel), sinon la séance liée au créneau. */
  function seancePour(cr, dateIso) {
    var g = S.groupe(cr.groupeId), w = semaineDe(dateIso);
    if (g && w && cr.slot) { var id = idSeance(cr.discipline, g.niveau, w, cr.slot); if (INDEX[id]) return id; }
    return cr.seanceId || "";
  }
  function seancesSemaine(n, disciplines, niveau) {
    return SOUTIEN_SEANCES.filter(function (s) { return s.programme && s.semaine === n && (!disciplines || disciplines.indexOf(s.discipline) >= 0) && (!niveau || s.niveau === niveau); });
  }
  function phaseDe(n) { return P.phases.filter(function (p) { return n >= p.semaines[0] && n <= p.semaines[1]; })[0]; }
  function titreSemaine(disc, niveau, n) {
    var k = disc === "fr" ? "fr" : disc + niveau.charAt(0), x = P[k] && P[k][n - 1];
    return x ? x.titre : "";
  }
  function semaineCourante() { return semaineDe(S.iso(new Date())) || (S.iso(new Date()) < lundis()[0] ? 1 : P.calendrier.semaines); }

  /* ------------------------------------------------------------ comptes (code à 4 chiffres, stocké haché) */
  function hache(ensId, code) {
    var s = "soutien|" + ensId + "|" + code, h = 2166136261;
    for (var t = 0; t < 2000; t++) for (var i = 0; i < s.length; i++) { h ^= s.charCodeAt(i) + t; h = Math.imul(h, 16777619) >>> 0; }
    return h.toString(16);
  }
  var CLE_SESSION = "soutien-session";
  function connecte() { try { return sessionStorage.getItem(CLE_SESSION); } catch (e) { return null; } }
  function deconnecter() { try { sessionStorage.removeItem(CLE_SESSION); } catch (e) {} ecranConnexion(); }
  function ouvrirSession(ensId) {
    try { sessionStorage.setItem(CLE_SESSION, ensId); } catch (e) {}
    S.etat.ui.enseignantId = ensId; S.sauver();
    var el = document.getElementById("connexion"); if (el) el.remove();
    document.body.classList.remove("verrouille");
    if (window.SoutienApp) { location.hash = "#/tableau"; window.SoutienApp.router(); }
  }
  function ecranConnexion() {
    document.body.classList.add("verrouille");
    var esc = Projection.esc, ex = document.getElementById("connexion"); if (ex) ex.remove();
    var d = document.createElement("div"); d.id = "connexion";
    var comptes = S.etat.enseignants.filter(function (e) { return e.role; });
    d.innerHTML = '<div class="cx-boite"><svg viewBox="0 0 40 40" class="logo"><g transform="translate(20 20)"><rect x="-12" y="-12" width="24" height="24" rx="3"/><rect x="-12" y="-12" width="24" height="24" rx="3" transform="rotate(45)"/><circle r="5"/></g></svg>' +
      "<h1>Soutien scolaire</h1><p class=\"muted\">Choisissez votre espace</p><div class=\"cx-comptes\">" +
      comptes.map(function (e) { return '<button class="cx-compte" data-cx="' + e.id + '"><span class="avatar">' + esc(e.nom.charAt(0)) + "</span><b>" + esc(e.nom) + "</b><small>" + esc(e.disciplines.map(S.discNom).join(" · ")) + "</small></button>"; }).join("") +
      '</div><div class="cx-code" hidden><p id="cx-msg"></p><input id="cx-pin" type="password" inputmode="numeric" maxlength="4" autocomplete="off" placeholder="• • • •"><input id="cx-pin2" type="password" inputmode="numeric" maxlength="4" autocomplete="off" placeholder="Confirmer" hidden><div><button class="btn" id="cx-ok">Entrer</button> <button class="btn sec" id="cx-ret">Retour</button></div><p class="muted petit-txt">Code enregistré seulement sur cet ordinateur. Il sépare les espaces des deux enseignants ; ce n\'est pas une protection forte.</p></div></div>';
    document.body.appendChild(d);
    var choisi = null;
    function msg(t, err) { var m = d.querySelector("#cx-msg"); m.textContent = t; m.className = err ? "erreur" : ""; }
    d.querySelectorAll("[data-cx]").forEach(function (b) {
      b.onclick = function () {
        choisi = b.getAttribute("data-cx"); var nouveau = !(S.etat.comptes || {})[choisi];
        d.querySelector(".cx-comptes").hidden = true; d.querySelector(".cx-code").hidden = false;
        d.querySelector("#cx-pin2").hidden = !nouveau;
        msg(nouveau ? "Première connexion de " + S.enseignant(choisi).nom + " : choisissez un code à 4 chiffres." : "Code de " + S.enseignant(choisi).nom);
        d.querySelector("#cx-pin").value = ""; d.querySelector("#cx-pin").focus();
      };
    });
    d.querySelector("#cx-ret").onclick = function () { d.querySelector(".cx-comptes").hidden = false; d.querySelector(".cx-code").hidden = true; };
    function valider() {
      var c = d.querySelector("#cx-pin").value, c2 = d.querySelector("#cx-pin2").value;
      if (!/^\d{4}$/.test(c)) return msg("Le code doit contenir 4 chiffres.", true);
      S.etat.comptes = S.etat.comptes || {};
      var enr = S.etat.comptes[choisi];
      if (!enr) {
        if (c !== c2) return msg("Les deux codes ne sont pas identiques.", true);
        S.etat.comptes[choisi] = { h: hache(choisi, c), cree: new Date().toISOString() }; S.sauver();
        return ouvrirSession(choisi);
      }
      if (enr.h !== hache(choisi, c)) return msg("Code incorrect.", true);
      ouvrirSession(choisi);
    }
    d.querySelector("#cx-ok").onclick = valider;
    d.querySelectorAll("input").forEach(function (i) { i.onkeydown = function (e) { if (e.key === "Enter") valider(); }; });
  }
  function reinitialiserCode(ensId) { if (S.etat.comptes) delete S.etat.comptes[ensId]; S.sauver(); }
  function demarrer() {
    migrer();
    var id = connecte();
    if (id && S.enseignant(id)) { S.etat.ui.enseignantId = id; document.body.classList.remove("verrouille"); }
    else ecranConnexion();
  }

  return { P: P, migrer: migrer, attribuerSlots: attribuerSlots, lundis: lundis, semaineDe: semaineDe, lundiDeSemaine: lundiDeSemaine, idSeance: idSeance, seancePour: seancePour,
    seancesSemaine: seancesSemaine, phaseDe: phaseDe, titreSemaine: titreSemaine, semaineCourante: semaineCourante,
    demarrer: demarrer, deconnecter: deconnecter, connecte: connecte, reinitialiserCode: reinitialiserCode, hache: hache, seanceParId: function (id) { return INDEX[id]; } };
})();
