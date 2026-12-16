/* Import des listes d'élèves et de l'emploi du temps depuis CSV ou Excel (SheetJS). */
var Import = (function () {
  function norm(s) {
    return String(s == null ? "" : s).trim().toLowerCase()
      .normalize("NFD").replace(/[̀-ͯ]/g, "").replace(/[\u0654\u0655]/g, "").replace(/[^a-z0-9\u0600-\u06ff]/g, "");
  }
  var ALIAS = {
    nom: ["nom", "name", "nomdefamille", "الاسمالعائلي", "النسب"],
    prenom: ["prenom", "firstname", "الاسم"],
    niveau: ["niveau", "classe", "level", "المستوى"],
    groupe: ["groupe", "group", "المجموعة"],
    jour: ["jour", "day", "اليوم"],
    debut: ["debut", "heuredebut", "start", "de"],
    fin: ["fin", "heurefin", "end", "a"],
    enseignant: ["enseignant", "professeur", "teacher", "الاستاذ"],
    discipline: ["discipline", "matiere", "subject", "المادة"]
  };
  function champ(cle) {
    var n = norm(cle);
    for (var k in ALIAS) if (ALIAS[k].map(norm).indexOf(n) >= 0) return k;
    return null;
  }
  function lireFichier(fichier) {
    return new Promise(function (ok, ko) {
      var r = new FileReader();
      r.onerror = function () { ko(new Error("Lecture du fichier impossible")); };
      r.onload = function () {
        try {
          var wb = XLSX.read(new Uint8Array(r.result), { type: "array", raw: false });
          var ws = wb.Sheets[wb.SheetNames[0]];
          var lignes = XLSX.utils.sheet_to_json(ws, { defval: "", raw: false });
          ok(lignes.map(function (l) {
            var o = {};
            Object.keys(l).forEach(function (k) { var c = champ(k); if (c) o[c] = String(l[k]).trim(); });
            return o;
          }));
        } catch (e) { ko(e); }
      };
      r.readAsArrayBuffer(fichier);
    });
  }
  function niveauNorm(v) {
    var n = norm(v);
    if (/5/.test(n)) return "5AEP";
    if (/6/.test(n)) return "6AEP";
    return "";
  }
  function heure(v) {
    var s = String(v || "").replace(/h/i, ":").replace(/\./, ":").trim();
    var m = s.match(/^(\d{1,2})(?::(\d{1,2}))?/);
    if (!m) return "";
    return (m[1].length < 2 ? "0" : "") + m[1] + ":" + ((m[2] || "0").length < 2 ? "0" : "") + (m[2] || "00");
  }
  function jourNorm(v) {
    var n = norm(v);
    var j = Store.JOURS.filter(function (x) { return norm(x).slice(0, 3) === n.slice(0, 3); })[0];
    var ar = { "الاثنين": "Lundi", "الثلاثاء": "Mardi", "الاربعاء": "Mercredi", "الأربعاء": "Mercredi", "الخميس": "Jeudi", "الجمعة": "Vendredi", "السبت": "Samedi" };
    return j || ar[String(v).trim()] || "";
  }
  function discNorm(v) {
    var n = norm(v);
    if (/^ar|arab|عرب/.test(n) || /عرب/.test(v)) return "ar";
    if (/^fr|franc|فرنس/.test(n) || /فرنس/.test(v)) return "fr";
    if (/^ma|math|رياض/.test(n) || /رياض/.test(v)) return "ma";
    return "";
  }
  /* Résout un groupe par nom ou niveau ; le crée si besoin. */
  function groupePour(nomOuNiveau, niveau, etat) {
    var n = norm(nomOuNiveau);
    var g = etat.groupes.filter(function (x) { return norm(x.nom) === n || norm(x.id) === n; })[0];
    if (!g && !nomOuNiveau && niveau) g = etat.groupes.filter(function (x) { return x.niveau === niveau; })[0];
    if (!g && nomOuNiveau) {
      g = { id: Store.id("g"), nom: nomOuNiveau, niveau: niveau || niveauNorm(nomOuNiveau) || "5AEP" };
      etat.groupes.push(g);
    }
    return g;
  }
  function analyserEleves(lignes, etat) {
    var res = [], erreurs = [];
    lignes.forEach(function (l, i) {
      if (!l.nom && !l.prenom) return;
      var niv = niveauNorm(l.niveau);
      if (!niv) { erreurs.push("Ligne " + (i + 2) + " : niveau manquant ou illisible (« " + (l.niveau || "") + " »)"); return; }
      res.push({ nom: (l.nom || "").toUpperCase(), prenom: l.prenom || "", niveau: niv, groupeNom: l.groupe || "" });
    });
    return { eleves: res, erreurs: erreurs };
  }
  function appliquerEleves(analyse, etat, remplacer) {
    if (remplacer) { etat.eleves = []; etat.suivi = {}; }
    analyse.eleves.forEach(function (e) {
      var g = groupePour(e.groupeNom, e.niveau, etat);
      etat.eleves.push({ id: Store.id("e"), nom: e.nom, prenom: e.prenom, niveau: e.niveau, groupeId: g ? g.id : "" });
    });
  }
  function enseignantPour(v, disc, etat) {
    var n = norm(v);
    var e = etat.enseignants.filter(function (x) { return norm(x.nom) === n || norm(x.id) === n; })[0];
    if (!e && disc) e = etat.enseignants.filter(function (x) { return x.disciplines.indexOf(disc) >= 0; })[0];
    return e;
  }
  function analyserCreneaux(lignes, etat) {
    var res = [], erreurs = [];
    lignes.forEach(function (l, i) {
      if (!l.jour && !l.debut) return;
      var c = { jour: jourNorm(l.jour), debut: heure(l.debut), fin: heure(l.fin), discipline: discNorm(l.discipline), groupeNom: l.groupe || "", enseignantNom: l.enseignant || "" };
      var pb = [];
      if (!c.jour) pb.push("jour");
      if (!c.debut || !c.fin || Store.minutes(c.fin) <= Store.minutes(c.debut)) pb.push("heures");
      if (!c.discipline) pb.push("discipline");
      if (pb.length) { erreurs.push("Ligne " + (i + 2) + " : " + pb.join(", ") + " à corriger"); return; }
      res.push(c);
    });
    return { creneaux: res, erreurs: erreurs };
  }
  function appliquerCreneaux(analyse, etat, remplacer) {
    if (remplacer) etat.creneaux = [];
    analyse.creneaux.forEach(function (c) {
      var g = groupePour(c.groupeNom, niveauNorm(c.groupeNom), etat);
      var e = enseignantPour(c.enseignantNom, c.discipline, etat);
      etat.creneaux.push({ id: Store.id("c"), jour: c.jour, debut: c.debut, fin: c.fin, discipline: c.discipline, groupeId: g ? g.id : "", enseignantId: e ? e.id : "" });
    });
  }
  function telechargerModele(type) {
    var lignes = type === "eleves"
      ? [["nom", "prenom", "niveau", "groupe"], ["ALAMI", "Sami", "5AEP", "Groupe 5AEP"], ["IDRISSI", "Yanis", "6AEP", "Groupe 6AEP"]]
      : [["jour", "debut", "fin", "enseignant", "groupe", "discipline"], ["Lundi", "14:30", "15:45", "Enseignant·e d'arabe (FICTIF)", "Groupe 5AEP", "arabe"], ["Mardi", "14:30", "15:30", "Enseignant·e de français et maths (FICTIF)", "Groupe 5AEP", "français"]];
    var wb = XLSX.utils.book_new();
    XLSX.utils.book_append_sheet(wb, XLSX.utils.aoa_to_sheet(lignes), type === "eleves" ? "Eleves" : "EmploiDuTemps");
    XLSX.writeFile(wb, "modele_" + type + ".xlsx");
  }
  return { lireFichier: lireFichier, analyserEleves: analyserEleves, appliquerEleves: appliquerEleves, analyserCreneaux: analyserCreneaux, appliquerCreneaux: appliquerCreneaux, telechargerModele: telechargerModele, niveauNorm: niveauNorm, heure: heure, jourNorm: jourNorm, discNorm: discNorm };
})();
