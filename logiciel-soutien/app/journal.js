/* Cahier-journal : préremplissage, impression A4 et export Word (.docx). */
var Journal = (function () {
  function cle(date, creneauId) { return date + "|" + creneauId; }

  function prevu(date, cr, seanceId) {
    var g = Store.groupe(cr.groupeId) || {}, s = seanceId ? Store.seance(seanceId) : null;
    var comp = s ? Store.competence(s.competenceId) : null;
    return {
      date: date, creneauId: cr.id, enseignantId: cr.enseignantId, groupeId: cr.groupeId,
      groupe: g.nom || "", niveau: g.niveau || "", discipline: cr.discipline,
      debut: cr.debut, fin: cr.fin, duree: Store.duree(cr),
      seanceId: s ? s.id : "", titre: s ? s.titre : "",
      competence: s ? s.competence : (comp ? comp.titre : ""),
      objectif: s ? s.objectif : "",
      etapes: s ? s.etapes.map(function (e) { return { phase: e.phase, duree: e.duree }; }) : [],
      ressources: s ? ressourcesTexte(s) : []
    };
  }
  function ressourcesTexte(s) {
    var r = ["Diaporama projetable (" + s.diapos.length + " diapositives) – ressources/pptx/" + s.id + ".pptx", "Fiche d'exercices et corrigé – ressources/fiches/" + s.id + ".docx"];
    return r.concat(s.materiel || []);
  }
  /* Renvoie l'entrée enregistrée, ou une entrée prévisionnelle préremplie. */
  function entree(date, cr) {
    var e = Store.etat.journal[cle(date, cr.id)];
    if (e) return e;
    var p = prevu(date, cr, cr.seanceId);
    p.statut = "prevu"; p.realise = ""; p.difficultes = ""; p.acquis = ""; p.suites = ""; p.observations = "";
    return p;
  }
  function enregistrer(e) {
    e.majLe = new Date().toISOString();
    Store.etat.journal[cle(e.date, e.creneauId)] = e;
    Store.sauver();
  }
  function entreesEnseignant(ensId, du, au) {
    var res = [];
    var d = new Date(du + "T12:00:00"), fin = new Date(au + "T12:00:00");
    while (d <= fin) {
      var iso = Store.iso(d), j = Store.jourDeDate(iso);
      if (j) Store.etat.creneaux.filter(function (c) { return c.enseignantId === ensId && c.jour === j; })
        .sort(function (a, b) { return Store.minutes(a.debut) - Store.minutes(b.debut); })
        .forEach(function (c) { res.push(entree(iso, c)); });
      d.setDate(d.getDate() + 1);
    }
    return res;
  }

  /* ---------------- impression A4 ---------------- */
  var esc = function (s) { return Projection.esc(s); };
  function pageHTML(e) {
    var et = Store.etat.etablissement || {}, ens = Store.enseignant(e.enseignantId) || {};
    var ar = e.discipline === "ar";
    return '<section class="page-a4">' +
      '<div class="entete"><div>' + esc(et.academie) + "<br>" + esc(et.direction) + "<br>" + esc(et.nom) + '</div><div style="text-align:right">Année scolaire ' + esc(et.annee) + "<br>Enseignant : " + esc(ens.nom) + "</div></div>" +
      "<h1>CAHIER-JOURNAL — SOUTIEN SCOLAIRE</h1>" +
      "<table>" +
      "<tr><th>Date</th><td>" + esc(Store.fmtDate(e.date)) + "</td></tr>" +
      "<tr><th>Créneau · durée</th><td>" + esc(e.debut) + " – " + esc(e.fin) + " · " + esc(Store.fmtDuree(e.duree)) + "</td></tr>" +
      "<tr><th>Groupe · niveau</th><td>" + esc(e.groupe) + " · " + esc(e.niveau) + "</td></tr>" +
      "<tr><th>Discipline</th><td>" + esc(Store.discNom(e.discipline)) + "</td></tr>" +
      "<tr><th>Séance</th><td" + (ar ? ' dir="auto"' : "") + ">" + esc(e.titre || "—") + "</td></tr>" +
      "<tr><th>Compétence</th><td dir=\"auto\">" + esc(e.competence || "—") + "</td></tr>" +
      "<tr><th>Objectif</th><td>" + esc(e.objectif || "—") + "</td></tr>" +
      "<tr><th>Étapes prévues</th><td>" + (e.etapes && e.etapes.length ? e.etapes.map(function (x, i) { return (i + 1) + ". " + esc(x.phase) + " (" + x.duree + " min)"; }).join("<br>") : "—") + "</td></tr>" +
      "<tr><th>Ressources</th><td>" + ((e.ressources || []).map(esc).join("<br>") || "—") + "</td></tr>" +
      "</table>" +
      '<div class="zone-titre">Ce qui a été réalisé</div><div class="zone">' + esc(e.realise) + "</div>" +
      '<div class="zone-titre">Difficultés observées</div><div class="zone">' + esc(e.difficultes) + "</div>" +
      '<div class="zone-titre">Acquis constatés</div><div class="zone">' + esc(e.acquis) + "</div>" +
      '<div class="zone-titre">Suites à donner (reprises, différenciation)</div><div class="zone">' + esc(e.suites) + "</div>" +
      '<div class="zone-titre">Observations de l\'inspecteur</div><div class="zone" style="min-height:22mm">' + esc(e.observations) + "</div>" +
      '<div class="signatures"><div>Signature de l\'enseignant</div><div>Visa du directeur</div><div class="cachet">Signature et cachet de l\'inspecteur</div></div>' +
      "</section>";
  }
  function imprimer(entrees) {
    var zone = document.getElementById("impression");
    zone.innerHTML = entrees.map(pageHTML).join("");
    document.body.classList.add("imprime");
    setTimeout(function () {
      window.print();
      setTimeout(function () { document.body.classList.remove("imprime"); }, 500);
    }, 50);
  }

  /* ---------------- export Word (docx) ---------------- */
  function exporterDocx(entrees, nomFichier) {
    var D = window.docx, W = 9638; /* largeur utile A4 avec marges de 2 cm (DXA) */
    var b = { style: D.BorderStyle.SINGLE, size: 6, color: "000000" };
    var bords = { top: b, bottom: b, left: b, right: b };
    function p(t, opt) { opt = opt || {}; return new D.Paragraph({ alignment: opt.align, children: [new D.TextRun({ text: t || "", bold: opt.bold, size: opt.size || 21, font: "Arial" })] }); }
    function cell(enfants, w, fond) { return new D.TableCell({ width: { size: w, type: D.WidthType.DXA }, borders: bords, shading: fond ? { type: D.ShadingType.CLEAR, color: "auto", fill: fond } : undefined, margins: { top: 60, bottom: 60, left: 100, right: 100 }, children: enfants }); }
    function ligne(lab, val) { var lignes = Array.isArray(val) ? val : [val]; return new D.TableRow({ children: [cell([p(lab, { bold: true })], 2900, "E8E8E8"), cell(lignes.map(function (x) { return p(x); }), W - 2900)] }); }
    function zone(titre, texte, h) {
      return [p(titre, { bold: true }), new D.Table({ width: { size: W, type: D.WidthType.DXA }, columnWidths: [W], rows: [new D.TableRow({ height: { value: h || 900, rule: D.HeightRule.ATLEAST }, children: [cell(String(texte || "").split("\n").map(function (x) { return p(x); }), W)] })] })];
    }
    var et = Store.etat.etablissement || {};
    var sections = entrees.map(function (e) {
      var ens = Store.enseignant(e.enseignantId) || {};
      var enfants = [
        p((et.academie || "") + " · " + (et.direction || "") + " · " + (et.nom || ""), { size: 18 }),
        p("Année scolaire " + (et.annee || "") + " · Enseignant : " + (ens.nom || ""), { size: 18 }),
        p("CAHIER-JOURNAL — SOUTIEN SCOLAIRE", { bold: true, size: 30, align: D.AlignmentType.CENTER }),
        new D.Table({ width: { size: W, type: D.WidthType.DXA }, columnWidths: [2900, W - 2900], rows: [
          ligne("Date", Store.fmtDate(e.date)),
          ligne("Créneau · durée", e.debut + " – " + e.fin + " · " + Store.fmtDuree(e.duree)),
          ligne("Groupe · niveau", e.groupe + " · " + e.niveau),
          ligne("Discipline", Store.discNom(e.discipline)),
          ligne("Séance", e.titre || "—"),
          ligne("Compétence", e.competence || "—"),
          ligne("Objectif", e.objectif || "—"),
          ligne("Étapes prévues", (e.etapes || []).length ? e.etapes.map(function (x, i) { return (i + 1) + ". " + x.phase + " (" + x.duree + " min)"; }) : "—"),
          ligne("Ressources", (e.ressources || []).length ? e.ressources : "—")
        ] })
      ]
        .concat(zone("Ce qui a été réalisé", e.realise))
        .concat(zone("Difficultés observées", e.difficultes))
        .concat(zone("Acquis constatés", e.acquis))
        .concat(zone("Suites à donner", e.suites))
        .concat(zone("Observations de l'inspecteur", e.observations, 1300))
        .concat([p(""), new D.Table({ width: { size: W, type: D.WidthType.DXA }, columnWidths: [3000, 3000, 3638], rows: [new D.TableRow({ height: { value: 1500, rule: D.HeightRule.ATLEAST }, children: [
          cell([p("Signature de l'enseignant", { bold: true })], 3000), cell([p("Visa du directeur", { bold: true })], 3000), cell([p("Signature et cachet de l'inspecteur", { bold: true })], 3638)] })] })]);
      return { properties: { page: { size: { width: 11906, height: 16838 }, margin: { top: 1000, bottom: 1000, left: 1134, right: 1134 } } }, children: enfants };
    });
    var doc = new D.Document({ creator: "Logiciel de soutien", styles: { default: { document: { run: { font: "Arial", size: 21 } } } }, sections: sections });
    return D.Packer.toBlob(doc).then(function (blob) {
      var a = document.createElement("a");
      a.href = URL.createObjectURL(blob); a.download = nomFichier || "cahier-journal.docx";
      document.body.appendChild(a); a.click(); a.remove();
      return blob;
    });
  }
  return { cle: cle, prevu: prevu, entree: entree, enregistrer: enregistrer, entreesEnseignant: entreesEnseignant, imprimer: imprimer, pageHTML: pageHTML, exporterDocx: exporterDocx };
})();
