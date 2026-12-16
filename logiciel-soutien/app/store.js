/* Données de l'application : chargement, sauvegarde locale (localStorage) et utilitaires. */
var Store = (function () {
  var CLE = "soutien-5-6-aep-v1";
  var JOURS = ["Lundi", "Mardi", "Mercredi", "Jeudi", "Vendredi", "Samedi"];
  var etat = null;

  function copie(o) { return JSON.parse(JSON.stringify(o)); }

  function charger() {
    var brut = null;
    try { brut = localStorage.getItem(CLE); } catch (e) { brut = null; }
    if (brut) {
      try { etat = JSON.parse(brut); } catch (e) { etat = null; }
    }
    if (!etat) { etat = copie(SOUTIEN_FICTIF); etat.ui = { enseignantId: "ens-fm" }; sauver(); }
    etat.seancesModifiees = etat.seancesModifiees || {};
    etat.affectations = etat.affectations || [];
    etat.journal = etat.journal || {};
    etat.suivi = etat.suivi || {};
    etat.ui = etat.ui || { enseignantId: etat.enseignants[0] && etat.enseignants[0].id };
    return etat;
  }
  function sauver() {
    etat.majLe = new Date().toISOString();
    localStorage.setItem(CLE, JSON.stringify(etat));
  }
  function reinitialiser() { localStorage.removeItem(CLE); etat = null; return charger(); }
  function remplacer(nouvel) { etat = nouvel; sauver(); return charger(); }

  function id(prefixe) { return prefixe + "-" + Date.now().toString(36) + Math.random().toString(36).slice(2, 6); }

  /* ---------- temps ---------- */
  function minutes(hhmm) { var p = String(hhmm || "0:0").split(":"); return (+p[0]) * 60 + (+p[1] || 0); }
  function duree(cr) { return Math.max(0, minutes(cr.fin) - minutes(cr.debut)); }
  function fmtDuree(m) { var h = Math.floor(m / 60), r = m % 60; return h + " h " + (r < 10 ? "0" : "") + r; }
  function totalEnseignant(ensId) { return etat.creneaux.filter(function (c) { return c.enseignantId === ensId; }).reduce(function (s, c) { return s + duree(c); }, 0); }
  function totalGroupe(gId, disc) { return etat.creneaux.filter(function (c) { return c.groupeId === gId && (!disc || c.discipline === disc); }).reduce(function (s, c) { return s + duree(c); }, 0); }
  function quota() { return (etat.etablissement && etat.etablissement.quotaHebdoMinutes) || 450; }
  function chevauchements() {
    var res = [];
    etat.creneaux.forEach(function (a, i) {
      etat.creneaux.slice(i + 1).forEach(function (b) {
        if (a.jour !== b.jour) return;
        var inter = minutes(a.debut) < minutes(b.fin) && minutes(b.debut) < minutes(a.fin);
        if (inter && (a.enseignantId === b.enseignantId || a.groupeId === b.groupeId)) res.push([a, b]);
      });
    });
    return res;
  }

  /* ---------- dates ---------- */
  function iso(d) { var m = d.getMonth() + 1, j = d.getDate(); return d.getFullYear() + "-" + (m < 10 ? "0" : "") + m + "-" + (j < 10 ? "0" : "") + j; }
  function lundiDe(d) { var x = new Date(d.getFullYear(), d.getMonth(), d.getDate()); var wd = (x.getDay() + 6) % 7; x.setDate(x.getDate() - wd); return x; }
  function dateDuJour(lundi, jour) { var x = new Date(lundi); x.setDate(x.getDate() + JOURS.indexOf(jour)); return iso(x); }
  function jourDeDate(isoDate) { var p = isoDate.split("-"); var d = new Date(+p[0], +p[1] - 1, +p[2]); var wd = (d.getDay() + 6) % 7; return wd < 6 ? JOURS[wd] : null; }
  function fmtDate(isoDate) {
    if (!isoDate) return "";
    var p = isoDate.split("-"); var d = new Date(+p[0], +p[1] - 1, +p[2]);
    return d.toLocaleDateString("fr-FR", { weekday: "long", day: "numeric", month: "long", year: "numeric" });
  }

  /* ---------- référentiel ---------- */
  function progression(niveau, disc) { return SOUTIEN_REFERENTIEL.progressions[niveau + "-" + disc]; }
  function competence(cid) {
    var p = SOUTIEN_REFERENTIEL.progressions, k, i;
    for (k in p) for (i = 0; i < p[k].competences.length; i++) if (p[k].competences[i].id === cid) {
      var c = p[k].competences[i]; c._cle = k; return c;
    }
    return null;
  }
  function seance(sid) {
    var base = null;
    for (var i = 0; i < SOUTIEN_SEANCES.length; i++) if (SOUTIEN_SEANCES[i].id === sid) base = SOUTIEN_SEANCES[i];
    var mod = etat.seancesModifiees[sid];
    if (!base && !mod) return null;
    var s = copie(base || {});
    if (mod) for (var k in mod) s[k] = mod[k];
    s._modifiee = !!mod;
    return s;
  }
  function seances() {
    var ids = SOUTIEN_SEANCES.map(function (s) { return s.id; });
    Object.keys(etat.seancesModifiees).forEach(function (k) { if (ids.indexOf(k) < 0) ids.push(k); });
    return ids.map(seance);
  }
  function discNom(d) { return (SOUTIEN_REFERENTIEL.disciplines[d] || { nom: d }).nom; }
  function enseignant(eid) { return etat.enseignants.filter(function (e) { return e.id === eid; })[0]; }
  function groupe(gid) { return etat.groupes.filter(function (g) { return g.id === gid; })[0]; }
  function eleve(eid) { return etat.eleves.filter(function (e) { return e.id === eid; })[0]; }
  function creneau(cid) { return etat.creneaux.filter(function (c) { return c.id === cid; })[0]; }

  /* ---------- suivi ---------- */
  function statut(eleveId, cid) { return ((etat.suivi[eleveId] || {})[cid]) || {}; }
  function setStatut(eleveId, cid, champ, val) {
    etat.suivi[eleveId] = etat.suivi[eleveId] || {};
    etat.suivi[eleveId][cid] = etat.suivi[eleveId][cid] || {};
    etat.suivi[eleveId][cid][champ] = val;
    sauver();
  }
  /* Statut retenu : la dernière évaluation si elle existe, sinon le diagnostic. */
  function statutCourant(eleveId, cid) { var s = statut(eleveId, cid); return s.eval || s.diag || ""; }
  function reprise(eleveId, cid) { var s = statutCourant(eleveId, cid); return s === "NA" || s === "EC"; }

  return {
    JOURS: JOURS, charger: charger, sauver: sauver, reinitialiser: reinitialiser, remplacer: remplacer, get etat() { return etat; },
    id: id, minutes: minutes, duree: duree, fmtDuree: fmtDuree, totalEnseignant: totalEnseignant, totalGroupe: totalGroupe, quota: quota, chevauchements: chevauchements,
    iso: iso, lundiDe: lundiDe, dateDuJour: dateDuJour, jourDeDate: jourDeDate, fmtDate: fmtDate,
    progression: progression, competence: competence, seance: seance, seances: seances, discNom: discNom,
    enseignant: enseignant, groupe: groupe, eleve: eleve, creneau: creneau,
    statut: statut, setStatut: setStatut, statutCourant: statutCourant, reprise: reprise, copie: copie
  };
})();
