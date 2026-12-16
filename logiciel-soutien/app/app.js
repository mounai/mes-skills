/* Application : navigation et écrans. */
(function () {
  var S = Store, R = SOUTIEN_REFERENTIEL, esc = Projection.esc;
  var vue = document.getElementById("vue");
  S.charger();
  Programme.demarrer();

  /* ------------------------------------------------------------ utilitaires */
  function $(sel, ctx) { return (ctx || document).querySelector(sel); }
  function $$(sel, ctx) { return Array.prototype.slice.call((ctx || document).querySelectorAll(sel)); }
  function toast(t) { var el = $("#toast"); el.textContent = t; el.hidden = false; clearTimeout(toast._t); toast._t = setTimeout(function () { el.hidden = true; }, 2600); }
  function badgeDisc(d) { return '<span class="badge ' + d + '">' + esc(S.discNom(d)) + "</span>"; }
  function opts(liste, val, vide) { return (vide !== undefined ? '<option value="">' + esc(vide) + "</option>" : "") + liste.map(function (o) { return '<option value="' + esc(o.v) + '"' + (String(o.v) === String(val) ? " selected" : "") + ">" + esc(o.t) + "</option>"; }).join(""); }
  function ensActif() { return S.etat.ui.enseignantId; }
  function lignes(t) { return String(t || "").split("\n").map(function (x) { return x.trim(); }).filter(Boolean); }
  function parseHash() {
    var h = location.hash.replace(/^#\/?/, ""), q = {}, parts = h.split("?");
    (parts[1] || "").split("&").forEach(function (kv) { if (!kv) return; var p = kv.split("="); q[decodeURIComponent(p[0])] = decodeURIComponent(p[1] || ""); });
    var seg = parts[0].split("/");
    return { r: seg[0] || "tableau", a: seg.slice(1), q: q };
  }
  function lienSeance(sid, date, crId) { return "#/seance/" + sid + (date ? "?date=" + date + "&cr=" + crId : ""); }
  function lienJournal(date, crId) { return "#/journal/saisie?date=" + date + "&cr=" + crId; }
  function statutBadge(st) { return st ? '<span class="badge ' + (st === "A" ? "ok" : st === "EC" ? "att" : "alerte") + '">' + st + "</span>" : '<span class="muted">—</span>'; }
  function ecartHTML(total) {
    var q = S.quota(), e = total - q;
    if (e === 0) return '<span class="badge ok">' + S.fmtDuree(total) + " ✔ conforme</span>";
    return '<span class="badge alerte">' + S.fmtDuree(total) + " · écart " + (e > 0 ? "+" : "−") + S.fmtDuree(Math.abs(e)) + "</span>";
  }
  function telecharger(nom, contenu, type) {
    var a = document.createElement("a");
    a.href = URL.createObjectURL(new Blob([contenu], { type: type || "application/json" }));
    a.download = nom; document.body.appendChild(a); a.click(); a.remove();
  }
  function creneauxEnseignant(ensId) { return S.etat.creneaux.filter(function (c) { return !ensId || c.enseignantId === ensId; }).sort(function (a, b) { return S.JOURS.indexOf(a.jour) - S.JOURS.indexOf(b.jour) || S.minutes(a.debut) - S.minutes(b.debut); }); }
  function semaineDepuis(q) { var l = S.lundiDe(new Date()), L0 = Programme.lundis()[0]; if (L0 && S.iso(l) < L0) { var p0 = L0.split("-"); l = new Date(+p0[0], +p0[1] - 1, +p0[2]); } if (q.semaine) { var p = q.semaine.split("-"); l = S.lundiDe(new Date(+p[0], +p[1] - 1, +p[2])); } return l; }
  function decalerSemaine(lundi, k) { var d = new Date(lundi); d.setDate(d.getDate() + 7 * k); return S.iso(d); }

  /* ------------------------------------------------------------ en-tête */
  function entete() {
    var nomEns = S.enseignant(ensActif()); $("#ens-nom").textContent = nomEns ? nomEns.nom : "";
    $("#ens-actif").innerHTML = opts(S.etat.enseignants.map(function (e) { return { v: e.id, t: e.nom }; }), ensActif());
    var en = S.enseignant(ensActif()); $("#ens-avatar").textContent = en ? (en.nom.replace(/\(.*?\)/g, "").match(/[A-Za-zÀ-ÿ\u0600-\u06ff]+/g) || ["?"]).slice(-2).map(function (m) { return m[0]; }).join("").toUpperCase() : "?";
    $("#bandeau-fictif").hidden = !(S.etat.fictif || S.etat.eleves.some(function (e) { return /fictif/i.test(e.prenom + e.nom); }));
  }
  $("#ens-sortir").addEventListener("click", function () { Programme.deconnecter(); });
  $("#ens-actif").addEventListener("change", function (e) { S.etat.ui.enseignantId = e.target.value; S.sauver(); router(); });

  /* ============================================================ TABLEAU DE BORD */
  var ICO_DISC = { fr: "livre", ar: "langue", ma: "calcul" };
  function anneau(total) {
    var q = S.quota(), r = 26, c = 2 * Math.PI * r, f = Math.min(total / q, 1);
    return '<svg class="anneau' + (total !== q ? " ecart" : "") + '" viewBox="0 0 64 64"><circle class="fond" cx="32" cy="32" r="' + r + '"/><circle class="barre-a" cx="32" cy="32" r="' + r + '" stroke-dasharray="' + c.toFixed(1) + '" stroke-dashoffset="' + c.toFixed(1) + '" data-cible="' + (c * (1 - f)).toFixed(1) + '"/><text x="32" y="37" text-anchor="middle">' + Math.round(f * 100) + "%</text></svg>";
  }
  function vTableau(h) {
    var ens = S.enseignant(ensActif()), lundi = semaineDepuis(h.q), crs = creneauxEnseignant(ensActif());
    var total = S.totalEnseignant(ensActif()), auj = S.iso(new Date());
    var disc = ens ? ens.disciplines : [], rep = {}, nbRep = 0;
    S.etat.eleves.forEach(function (el) {
      disc.forEach(function (d) {
        var p = S.progression(el.niveau, d); if (!p) return;
        p.competences.forEach(function (c) { if (S.reprise(el.id, c.id)) { rep[c.id] = rep[c.id] || []; rep[c.id].push(el); nbRep++; } });
      });
    });
    var aff = S.etat.affectations.filter(function (a) { return disc.indexOf(a.discipline) >= 0 && !a.fait; });
    var semaine = crs.map(function (c) { var date = S.dateDuJour(lundi, c.jour); return { c: c, date: date, e: Journal.entree(date, c) }; });
    var faits = semaine.filter(function (x) { return x.e.statut === "realise"; }).length;
    /* prochaine séance : la première non passée de la semaine affichée, sinon la première de la semaine suivante */
    var proch = semaine.filter(function (x) { return x.date >= auj; })[0];
    if (!proch && crs.length) { var l2 = new Date(S.lundiDe(new Date())); l2.setDate(l2.getDate() + 7); proch = { c: crs[0], date: S.dateDuJour(l2, crs[0].jour) }; }
    var nom = ens ? ens.nom.replace(/\s*\(FICTIF\)/i, "") : "";
    var html = '<section class="accueil-hero"><div style="position:relative;z-index:1"><div class="date">' + esc(new Date().toLocaleDateString("fr-FR", { weekday: "long", day: "numeric", month: "long", year: "numeric" })) + "</div><h1>Bonjour, " + esc(nom) + "</h1>" +
      '<p style="margin:0;color:#cfe7e5;font-weight:600">' + crs.length + " créneaux par semaine · " + faits + " séance(s) renseignée(s) cette semaine · " + nbRep + " reprise(s) à programmer</p></div>";
    if (proch) {
      var sidP = (proch.e && proch.e.seanceId) || proch.c.seanceId, sP = sidP ? S.seance(sidP) : null, gP = S.groupe(proch.c.groupeId) || {};
      html += '<div class="prochaine"><div class="pt">' + ico("horloge") + " Prochaine séance · " + esc(proch.c.jour) + " " + esc(proch.date.slice(8) + "/" + proch.date.slice(5, 7)) + " · " + esc(proch.c.debut + "–" + proch.c.fin) + '</div><h3 dir="auto">' + esc(sP ? sP.titre : S.discNom(proch.c.discipline) + " · séance à choisir") + '</h3><div class="muted">' + esc(gP.nom || "") + " · " + esc(S.discNom(proch.c.discipline)) + '</div><p style="margin:12px 0 0;display:flex;gap:8px;flex-wrap:wrap">' +
        (sP ? '<a class="btn acc" href="' + lienSeance(sidP, proch.date, proch.c.id) + '">' + ico("livre") + " Préparer</a>" + '<button class="btn sec" data-proj="' + sidP + '">' + ico("projeter") + " Projeter</button>" : "") +
        '<a class="btn sec" href="' + lienJournal(proch.date, proch.c.id) + '">' + ico("journal") + " Cahier-journal</a></p></div>";
    }
    html += "</section>";
    html += '<div class="kpis">' +
      '<a class="kpi" href="#/emploi">' + anneau(total) + '<div><div class="val">' + S.fmtDuree(total) + '</div><div class="lib">Volume hebdomadaire · ' + (total === S.quota() ? "conforme à " : "écart avec ") + S.fmtDuree(S.quota()) + "</div></div></a>" +
      '<a class="kpi" href="#/journal"><span class="ico ok">' + ico("journal") + '</span><div><div class="val" data-compte="' + faits + '">' + faits + "/" + semaine.length + '</div><div class="lib">Séances renseignées cette semaine</div></div></a>' +
      '<a class="kpi" href="#/groupes"><span class="ico acc">' + ico("reprise") + '</span><div><div class="val" data-compte="' + nbRep + '">' + nbRep + '</div><div class="lib">Reprises à programmer</div></div></a>' +
      '<a class="kpi" href="#/competences"><span class="ico att">' + ico("tache") + '</span><div><div class="val" data-compte="' + aff.length + '">' + aff.length + '</div><div class="lib">Activités affectées en cours</div></div></a></div>';

    html += '<div class="grille2" style="grid-template-columns:minmax(0,2fr) minmax(0,1fr)"><div class="carte"><div class="barre-semaine"><h2>Semaine du ' + esc(S.fmtDate(S.iso(lundi))) + "</h2>" +
      '<a class="btn sec petit" href="#/tableau?semaine=' + decalerSemaine(lundi, -1) + '" title="Semaine précédente">' + ico("gauche") + '</a><a class="btn sec petit" href="#/tableau">Aujourd\'hui</a><a class="btn sec petit" href="#/tableau?semaine=' + decalerSemaine(lundi, 1) + '" title="Semaine suivante">' + ico("droite") + "</a></div>";
    if (!crs.length) html += '<p class="vide">Aucun créneau pour cet enseignant.</p>';
    else html += '<div class="seances-liste">' + semaine.map(function (x) {
      var c = x.c, g = S.groupe(c.groupeId) || {}, sid = x.e.seanceId || c.seanceId, se = sid ? S.seance(sid) : null;
      return '<div class="s-ligne' + (x.date < auj ? " passee" : "") + '"><div class="jr"><span>' + esc(c.jour.slice(0, 3)) + "</span><b>" + esc(x.date.slice(8)) + '</b></div><div class="trait ' + c.discipline + '"></div><div><div class="ttl" dir="auto">' + (se ? esc(se.titre) : '<span class="muted">Séance à choisir</span>') + '</div><div class="muted">' + esc(c.debut + "–" + c.fin) + " · " + esc(g.nom || "") + " · " + esc(S.discNom(c.discipline)) + " " + (x.e.statut === "realise" ? '<span class="badge ok">' + ico("ok") + " renseigné</span>" : "") + '</div></div><div class="act">' +
        (sid ? '<a class="btn petit" href="' + lienSeance(sid, x.date, c.id) + '">Ouvrir la séance</a>' : "") + '<a class="btn sec petit" href="' + lienJournal(x.date, c.id) + '">Cahier-journal</a></div></div>';
    }).join("") + "</div>";
    html += "</div><div>";
    var repIds = Object.keys(rep).sort(function (a, b) { return rep[b].length - rep[a].length; });
    html += '<div class="carte"><h3>' + ico("reprise") + ' Reprises à programmer</h3>' + (repIds.length ? '<div class="seances-liste">' + repIds.slice(0, 5).map(function (cid) { var c = S.competence(cid); return '<div><div dir="auto" style="font-weight:700">' + esc(c.titre) + '</div><div class="muted">' + rep[cid].length + " élève(s) · " + esc(rep[cid].map(function (e) { return e.prenom; }).slice(0, 4).join(", ")) + "</div></div>"; }).join("") + "</div>" : '<p class="vide">Aucune reprise en attente.</p>') + '<p style="margin-bottom:0"><a href="#/groupes">Voir le suivi</a></p></div>';
    html += '<div class="carte"><h3>' + ico("tache") + ' Activités affectées</h3>' + (aff.length ? "<ul>" + aff.slice(0, 5).map(function (a) { return "<li>" + esc(a.activite) + " → <b>" + esc(a.cibleNom) + "</b>" + (a.date ? " · " + esc(a.date) : "") + "</li>"; }).join("") + "</ul>" : '<p class="vide">Aucune activité affectée.</p>') + '<p style="margin-bottom:0"><a href="#/competences">Ouvrir le programme</a></p></div>';
    html += "</div></div>";
    vue.innerHTML = html;
    $$("[data-proj]").forEach(function (b) { b.onclick = function () { Projection.ouvrir(S.seance(b.getAttribute("data-proj"))); }; });
    setTimeout(function () { $$(".anneau .barre-a").forEach(function (c) { c.style.strokeDashoffset = c.getAttribute("data-cible"); }); }, 120);
    $$("[data-compte]").forEach(function (el) { var fin = el.textContent, n = +el.getAttribute("data-compte"), suf = fin.replace(/^\d+/, ""), t0 = null;
      if (!n) return; function pas(t) { if (!t0) t0 = t; var k = Math.min((t - t0) / 700, 1); el.textContent = Math.round(n * (1 - Math.pow(1 - k, 3))) + suf; if (k < 1) requestAnimationFrame(pas); } requestAnimationFrame(pas); });
  }

  /* ============================================================ EMPLOI DU TEMPS */
  function vEmploi(h) {
    var fEns = h.q.ens !== undefined ? h.q.ens : ensActif(), fGr = h.q.gr || "";
    var crs = S.etat.creneaux.filter(function (c) { return (!fEns || c.enseignantId === fEns) && (!fGr || c.groupeId === fGr); });
    var html = "<h1>Emploi du temps hebdomadaire</h1>";
    html += '<div class="carte"><div class="form-ligne"><label>Enseignant<select id="f-ens">' + opts(S.etat.enseignants.map(function (e) { return { v: e.id, t: e.nom }; }), fEns, "Tous") + '</select></label><label>Groupe<select id="f-gr">' + opts(S.etat.groupes.map(function (g) { return { v: g.id, t: g.nom }; }), fGr, "Tous") + "</select></label></div>";
    html += '<div class="edt">' + S.JOURS.map(function (j) {
      return '<div class="jour"><h3>' + j + "</h3>" + crs.filter(function (c) { return c.jour === j; }).sort(function (a, b) { return S.minutes(a.debut) - S.minutes(b.debut); }).map(function (c) {
        var g = S.groupe(c.groupeId) || {}, e = S.enseignant(c.enseignantId) || {};
        return '<div class="cr ' + c.discipline + '" data-edit="' + c.id + '"><div class="cr-h">' + esc(c.debut + "–" + c.fin) + '</div><div class="cr-d">' + esc(S.discNom(c.discipline)) + '</div><div class="cr-m">' + esc(g.nom || "?") + '</div><div class="cr-m"><span class="badge">' + S.fmtDuree(S.duree(c)) + "</span>" + (c.slot ? '<span class="badge ok">' + ico("livre") + " " + esc(c.slot) + "</span>" : "") + "</div></div>";
      }).join("") + "</div>";
    }).join("") + "</div></div>";

    /* totaux */
    html += '<div class="grille2"><div class="carte"><h3>Durées cumulées par enseignant</h3><table><tr><th>Enseignant</th><th>Total</th><th>Contrôle 7 h 30</th></tr>' +
      S.etat.enseignants.map(function (e) { var t = S.totalEnseignant(e.id); return "<tr><td>" + esc(e.nom) + "</td><td>" + S.fmtDuree(t) + "</td><td>" + ecartHTML(t) + "</td></tr>"; }).join("") + "</table></div>";
    html += '<div class="carte"><h3>Durées cumulées par groupe</h3><table><tr><th>Groupe</th><th>Arabe</th><th>Français</th><th>Maths</th><th>Total</th></tr>' +
      S.etat.groupes.map(function (g) { return "<tr><td>" + esc(g.nom) + "</td><td>" + S.fmtDuree(S.totalGroupe(g.id, "ar")) + "</td><td>" + S.fmtDuree(S.totalGroupe(g.id, "fr")) + "</td><td>" + S.fmtDuree(S.totalGroupe(g.id, "ma")) + "</td><td><b>" + S.fmtDuree(S.totalGroupe(g.id)) + "</b></td></tr>"; }).join("") + "</table></div></div>";
    var ch = S.chevauchements();
    if (ch.length) html += '<div class="alerte">Chevauchements : ' + ch.map(function (p) { return esc(p[0].jour + " " + p[0].debut + "–" + p[0].fin + " / " + p[1].debut + "–" + p[1].fin); }).join(" ; ") + "</div>";

    /* formulaire */
    var ed = h.q.edit ? S.creneau(h.q.edit) : null, c = ed || { jour: "Lundi", debut: "14:30", fin: "15:30", enseignantId: ensActif(), groupeId: (S.etat.groupes[0] || {}).id, discipline: "fr", slot: "A" };
    html += '<div class="carte" id="form-cr"><h3>' + (ed ? "Modifier le créneau" : "Ajouter un créneau") + '</h3><div class="form-ligne">' +
      '<label>Jour<select id="c-jour">' + opts(S.JOURS.map(function (j) { return { v: j, t: j }; }), c.jour) + "</select></label>" +
      '<label>Début<input id="c-debut" type="time" value="' + esc(c.debut) + '"></label>' +
      '<label>Fin<input id="c-fin" type="time" value="' + esc(c.fin) + '"></label>' +
      '<label>Enseignant<select id="c-ens">' + opts(S.etat.enseignants.map(function (e) { return { v: e.id, t: e.nom }; }), c.enseignantId) + "</select></label>" +
      '<label>Groupe<select id="c-gr">' + opts(S.etat.groupes.map(function (g) { return { v: g.id, t: g.nom }; }), c.groupeId) + "</select></label>" +
      '<label>Discipline<select id="c-disc">' + opts(Object.keys(R.disciplines).map(function (d) { return { v: d, t: R.disciplines[d].nom }; }), c.discipline) + "</select></label>" +
      '<label>Séance du programme<select id="c-seance">' + opts([{ v: "A", t: "Séance A de la semaine" }, { v: "B", t: "Séance B de la semaine" }, { v: "C", t: "Séance C (arabe)" }], c.slot || "", "(aucune)") + "</select></label>" +
      '</div><button class="btn" id="c-ok">' + (ed ? "Enregistrer" : "Ajouter") + "</button>" + (ed ? '<button class="btn danger" id="c-suppr">Supprimer</button><a class="btn sec" href="#/emploi">Annuler</a>' : "") + "</div>";

    html += importBloc("creneaux", "Importer l'emploi du temps (CSV ou Excel)", "Colonnes attendues : jour, debut, fin, enseignant, groupe, discipline. Les enseignants sont reconnus par leur nom, sinon par la discipline.");
    vue.innerHTML = html;

    $("#f-ens").onchange = $("#f-gr").onchange = function () { location.hash = "#/emploi?ens=" + $("#f-ens").value + "&gr=" + $("#f-gr").value; };
    $$("[data-edit]").forEach(function (el) { el.onclick = function () { location.hash = "#/emploi?edit=" + el.getAttribute("data-edit"); setTimeout(function () { $("#form-cr").scrollIntoView(); }, 50); }; });
    $("#c-ok").onclick = function () {
      var n = { jour: $("#c-jour").value, debut: $("#c-debut").value, fin: $("#c-fin").value, enseignantId: $("#c-ens").value, groupeId: $("#c-gr").value, discipline: $("#c-disc").value, slot: $("#c-seance").value };
      if (S.minutes(n.fin) <= S.minutes(n.debut)) { toast("L'heure de fin doit être après l'heure de début."); return; }
      if (ed) Object.assign(ed, n); else { n.id = S.id("c"); S.etat.creneaux.push(n); }
      S.sauver(); toast("Créneau enregistré"); location.hash = "#/emploi";
      router();
    };
    if (ed) $("#c-suppr").onclick = function () { S.etat.creneaux = S.etat.creneaux.filter(function (x) { return x.id !== ed.id; }); S.sauver(); toast("Créneau supprimé"); location.hash = "#/emploi"; };
    brancherImport("creneaux");
  }

  /* ------------------------------------------------------------ import commun */
  function importBloc(type, titre, aide) {
    return '<div class="carte"><h3>' + titre + '</h3><p class="muted">' + aide + '</p><div class="form-ligne"><input type="file" id="imp-' + type + '" accept=".csv,.xlsx,.xls,.ods"><label style="flex-direction:row;align-items:center;gap:4px"><input type="checkbox" id="imp-rempl-' + type + '"> Remplacer les données actuelles</label><button class="btn sec" id="imp-modele-' + type + '">Télécharger le modèle Excel</button></div><div id="imp-res-' + type + '"></div></div>';
  }
  function brancherImport(type) {
    $("#imp-modele-" + type).onclick = function () { Import.telechargerModele(type); };
    $("#imp-" + type).onchange = function (ev) {
      var f = ev.target.files[0]; if (!f) return;
      Import.lireFichier(f).then(function (l) {
        var an = type === "eleves" ? Import.analyserEleves(l, S.etat) : Import.analyserCreneaux(l, S.etat);
        var liste = an.eleves || an.creneaux;
        var zone = $("#imp-res-" + type);
        zone.innerHTML = '<div class="' + (an.erreurs.length ? "att" : "ok") + '">' + liste.length + " ligne(s) lisible(s)" + (an.erreurs.length ? "<br>" + an.erreurs.map(esc).join("<br>") : "") + "</div>" +
          (liste.length ? '<button class="btn" id="imp-ok-' + type + '">Importer ' + liste.length + " ligne(s)</button>" : "");
        if (liste.length) $("#imp-ok-" + type).onclick = function () {
          var rempl = $("#imp-rempl-" + type).checked;
          if (type === "eleves") Import.appliquerEleves(an, S.etat, rempl); else Import.appliquerCreneaux(an, S.etat, rempl);
          if (rempl) S.etat.fictif = false;
          S.sauver(); toast("Import terminé"); router();
        };
      }).catch(function (e) { $("#imp-res-" + type).innerHTML = '<div class="alerte">Fichier illisible : ' + esc(e.message) + "</div>"; });
    };
  }

  /* ============================================================ GROUPES ET SUIVI */
  function vGroupes(h) {
    var html = "<h1>Groupes d'élèves et suivi</h1>";
    html += '<div class="grille2">' + S.etat.groupes.map(function (g) {
      var el = S.etat.eleves.filter(function (e) { return e.groupeId === g.id; });
      return '<div class="carte"><h3>' + esc(g.nom) + ' <span class="badge">' + esc(g.niveau) + "</span> " + el.length + " élève(s)</h3><table><tr><th>Élève</th><th>Niveau</th><th>Groupe</th><th></th></tr>" +
        el.map(function (e) { return '<tr><td><a href="#/eleve/' + e.id + '">' + esc(e.nom + " " + e.prenom) + "</a></td><td>" + esc(e.niveau) + '</td><td><select data-move="' + e.id + '">' + opts(S.etat.groupes.map(function (x) { return { v: x.id, t: x.nom }; }), e.groupeId) + '</select></td><td><button class="btn danger petit" data-suppr="' + e.id + '">Retirer</button></td></tr>'; }).join("") +
        "</table></div>";
    }).join("") + "</div>";
    var sans = S.etat.eleves.filter(function (e) { return !S.groupe(e.groupeId); });
    if (sans.length) html += '<div class="att">Élèves sans groupe : ' + sans.map(function (e) { return '<a href="#/eleve/' + e.id + '">' + esc(e.nom + " " + e.prenom) + "</a>"; }).join(", ") + "</div>";

    html += '<div class="carte"><h3>Ajouter un élève</h3><div class="form-ligne"><label>Nom<input id="n-nom"></label><label>Prénom<input id="n-prenom"></label><label>Niveau<select id="n-niv">' + opts(R.niveaux.map(function (n) { return { v: n, t: n }; }), "5AEP") + '</select></label><label>Groupe<select id="n-gr">' + opts(S.etat.groupes.map(function (g) { return { v: g.id, t: g.nom }; }), "") + '</select></label><button class="btn" id="n-ok">Ajouter</button></div>' +
      '<h3>Créer un groupe</h3><div class="form-ligne"><label>Nom du groupe<input id="g-nom"></label><label>Niveau<select id="g-niv">' + opts(R.niveaux.map(function (n) { return { v: n, t: n }; }), "5AEP") + '</select></label><button class="btn sec" id="g-ok">Créer</button></div></div>';

    /* matrice de suivi */
    var gid = h.q.g || (S.etat.groupes[0] || {}).id, disc = h.q.d || "fr", g = S.groupe(gid) || {}, prog = S.progression(g.niveau, disc);
    html += '<div class="carte"><h2 style="margin-top:0">Fiche de suivi du groupe</h2><div class="form-ligne"><label>Groupe<select id="m-g">' + opts(S.etat.groupes.map(function (x) { return { v: x.id, t: x.nom }; }), gid) + '</select></label><label>Discipline<select id="m-d">' + opts(Object.keys(R.disciplines).map(function (d) { return { v: d, t: R.disciplines[d].nom }; }), disc) + "</select></label></div>";
    if (prog) {
      var els = S.etat.eleves.filter(function (e) { return e.groupeId === gid; });
      html += '<p class="muted">Diag = diagnostic initial · Éval = dernière évaluation courte. Une case orange ou rouge signale une reprise à programmer.</p><div style="overflow:auto"><table><tr><th>Élève</th>' + prog.competences.map(function (c) { return '<th title="' + esc(c.titre) + '" dir="auto">' + esc(c.id.split("-")[1].toUpperCase()) + '<br><span class="muted" style="font-weight:normal">' + esc((c.titreFr || c.titre).slice(0, 38)) + "…</span></th>"; }).join("") + "</tr>" +
        els.map(function (e) {
          return '<tr><td><a href="#/eleve/' + e.id + '">' + esc(e.nom + " " + e.prenom) + "</a></td>" + prog.competences.map(function (c) {
            var st = S.statut(e.id, c.id), cur = S.statutCourant(e.id, c.id);
            return '<td class="statut-' + cur + '">' + ["diag", "eval"].map(function (k) { return '<label class="statut">' + (k === "diag" ? "Diag" : "Éval") + ' <select data-st="' + e.id + "|" + c.id + "|" + k + '">' + opts(R.echelle.map(function (x) { return { v: x.code, t: x.code }; }), st[k] || "", "–") + "</select></label>"; }).join("<br>") + "</td>";
          }).join("") + "</tr>";
        }).join("") + "</table></div>";
      /* reprises du groupe */
      var rep = prog.competences.map(function (c) { return { c: c, els: els.filter(function (e) { return S.reprise(e.id, c.id); }) }; }).filter(function (x) { return x.els.length; });
      html += "<h3>Reprises à programmer pour ce groupe</h3>" + (rep.length ? "<ul>" + rep.map(function (x) { return '<li><span dir="auto">' + esc(x.c.titre) + "</span> : " + x.els.map(function (e) { return esc(e.prenom.replace(/ \(fictif\)/, "")) + " " + statutBadge(S.statutCourant(e.id, x.c.id)); }).join(", ") + ' · <a href="#/competences/' + g.niveau + "/" + disc + "#" + x.c.id + '">activités</a></li>'; }).join("") + "</ul>" : '<p class="vide">Aucune.</p>');
    } else html += '<p class="vide">Pas de progression pour ce niveau.</p>';
    html += "</div>";
    html += importBloc("eleves", "Importer une liste d'élèves (CSV ou Excel)", "Colonnes attendues : nom, prenom, niveau (5AEP / 6AEP), groupe. Un groupe inconnu est créé.");
    vue.innerHTML = html;

    $$("[data-move]").forEach(function (s) { s.onchange = function () { S.eleve(s.getAttribute("data-move")).groupeId = s.value; S.sauver(); toast("Élève déplacé"); router(); }; });
    $$("[data-suppr]").forEach(function (b) { b.onclick = function () { var id = b.getAttribute("data-suppr"); S.etat.eleves = S.etat.eleves.filter(function (e) { return e.id !== id; }); delete S.etat.suivi[id]; S.sauver(); router(); }; });
    $("#n-ok").onclick = function () {
      var nom = $("#n-nom").value.trim(); if (!nom) { toast("Indiquez un nom."); return; }
      var niv = $("#n-niv").value, gr = $("#n-gr").value || ((S.etat.groupes.filter(function (g) { return g.niveau === niv; })[0]) || {}).id || "";
      S.etat.eleves.push({ id: S.id("e"), nom: nom.toUpperCase(), prenom: $("#n-prenom").value.trim(), niveau: niv, groupeId: gr });
      S.sauver(); toast("Élève ajouté"); router();
    };
    $("#g-ok").onclick = function () { var n = $("#g-nom").value.trim(); if (!n) return; S.etat.groupes.push({ id: S.id("g"), nom: n, niveau: $("#g-niv").value }); S.sauver(); router(); };
    $("#m-g").onchange = $("#m-d").onchange = function () { location.hash = "#/groupes?g=" + $("#m-g").value + "&d=" + $("#m-d").value; };
    $$("[data-st]").forEach(function (s) { s.onchange = function () { var p = s.getAttribute("data-st").split("|"); S.setStatut(p[0], p[1], p[2], s.value); router(); }; });
    brancherImport("eleves");
  }

  /* ============================================================ FICHE ÉLÈVE */
  function vEleve(h) {
    var e = S.eleve(h.a[0]); if (!e) { vue.innerHTML = '<p class="vide">Élève introuvable.</p>'; return; }
    var g = S.groupe(e.groupeId) || {};
    var html = '<p><a href="#/groupes">← Groupes</a></p><h1>Fiche de suivi · ' + esc(e.nom + " " + e.prenom) + "</h1>";
    html += '<div class="carte"><div class="form-ligne"><label>Nom<input id="e-nom" value="' + esc(e.nom) + '"></label><label>Prénom<input id="e-prenom" value="' + esc(e.prenom) + '"></label><label>Niveau<select id="e-niv">' + opts(R.niveaux.map(function (n) { return { v: n, t: n }; }), e.niveau) + '</select></label><label>Groupe<select id="e-gr">' + opts(S.etat.groupes.map(function (x) { return { v: x.id, t: x.nom }; }), e.groupeId, "(aucun)") + '</select></label><button class="btn" id="e-ok">Enregistrer</button></div>' +
      '<label class="muted">Remarques<textarea id="e-rem">' + esc(e.remarques || "") + "</textarea></label></div>";
    Object.keys(R.disciplines).forEach(function (d) {
      var p = S.progression(e.niveau, d); if (!p) return;
      html += '<div class="carte"><h3>' + badgeDisc(d) + esc(p.titre) + "</h3><table><tr><th>Compétence</th><th>Diagnostic</th><th>Évaluation</th><th>Situation</th><th>Note</th></tr>" +
        p.competences.map(function (c) {
          var st = S.statut(e.id, c.id), cur = S.statutCourant(e.id, c.id);
          var sit = !cur ? '<span class="muted">Non évalué</span>' : cur === "A" ? '<span class="badge ok">Travaillée · acquise</span>' : '<span class="badge ' + (cur === "NA" ? "alerte" : "att") + '">Difficulté persistante · reprise à programmer</span>';
          return '<tr><td dir="auto">' + esc(c.titre) + "</td><td>" + statutBadge(st.diag) + "</td><td>" + statutBadge(st.eval) + "</td><td>" + sit + '</td><td><input data-note="' + c.id + '" value="' + esc(st.note || "") + '" placeholder="observation"></td></tr>';
        }).join("") + "</table></div>";
    });
    var aff = S.etat.affectations.filter(function (a) { return a.cibleId === e.id || a.cibleId === e.groupeId; });
    html += '<div class="carte"><h3>Activités affectées</h3>' + (aff.length ? "<ul>" + aff.map(function (a) { return "<li>" + badgeDisc(a.discipline) + esc(a.activite) + " (" + esc(a.cibleNom) + ")" + (a.date ? " · " + esc(a.date) : "") + (a.fait ? ' <span class="badge ok">faite</span>' : "") + "</li>"; }).join("") + "</ul>" : '<p class="vide">Aucune.</p>') + "</div>";
    vue.innerHTML = html;
    $("#e-ok").onclick = function () { e.nom = $("#e-nom").value.trim().toUpperCase(); e.prenom = $("#e-prenom").value.trim(); e.niveau = $("#e-niv").value; e.groupeId = $("#e-gr").value; e.remarques = $("#e-rem").value; S.sauver(); toast("Fiche enregistrée"); router(); };
    $$("[data-note]").forEach(function (i) { i.onchange = function () { S.setStatut(e.id, i.getAttribute("data-note"), "note", i.value); toast("Note enregistrée"); }; });
  }

  /* ============================================================ PROGRAMME */
  function vProgramme(h) {
    var niv = h.a[0] || "5AEP", disc = h.a[1] || "fr", p = S.progression(niv, disc), D = R.disciplines[disc];
    var html = "<h1>Compétences et remédiation</h1><p class=\"fil\"><a href=\"#/programme\">" + ico("gauche") + " Programme annuel</a></p><div class=\"onglets\">";
    R.niveaux.forEach(function (n) { Object.keys(R.disciplines).forEach(function (d) { html += '<a href="#/competences/' + n + "/" + d + '" class="' + (n === niv && d === disc ? "actif" : "") + '">' + n + " · " + R.disciplines[d].nom + "</a>"; }); });
    html += "</div>";
    if (!p) { vue.innerHTML = html + '<p class="vide">Progression absente.</p>'; return; }
    var dirAttr = D.dir === "rtl" ? ' dir="rtl" class="ar"' : "";
    html += '<div class="carte"><h2 style="margin-top:0"' + dirAttr + ">" + esc(p.titre) + '</h2><p class="muted">S1 : diagnostic initial · S2 à S11 : remédiation (une compétence par module, avec évaluation courte) · S12 : bilan et décision des reprises. Niveaux d\'aide des activités : 1 = aide forte, 2 = aide partielle, 3 = autonome.</p>' + (p.vocalisation ? '<p class="att">Vocalisation : ' + esc(p.vocalisation) + "</p>" : "") +
      '<button class="btn sec" id="p-diag">Imprimer le diagnostic initial</button></div>';
    if (p.unites) html += '<div class="carte"><h2 style="margin-top:0">Organisation de l\'unité (4 semaines + 1 semaine de révision)</h2>' + p.unites.map(function (u) {
      return "<h3>" + esc(u.titre) + "</h3>" +
        (u.seances ? "<table><tr><th>Séance</th><th>Durée</th><th></th></tr>" + u.seances.map(function (sid) {
          var s = S.seance(sid); if (!s) return "";
          return "<tr><td>" + esc(s.titre) + (s.pilote ? ' <span class="badge ok">pilote</span>' : "") + "</td><td>" + esc(s.duree) + ' min</td><td><a class="btn petit" href="#/seance/' + s.id + '">Fiche</a> <button class="btn sec petit" data-proj="' + s.id + '">Projeter</button></td></tr>';
        }).join("") + "</table>" : "") +
        (u.plan ? "<ul>" + u.plan.map(function (x) { return "<li>" + esc(x) + "</li>"; }).join("") + "</ul>" : "");
    }).join("") + "</div>";
    var cibles = S.etat.groupes.filter(function (g) { return g.niveau === niv; }).map(function (g) { return { v: "g:" + g.id, t: "Groupe : " + g.nom }; })
      .concat(S.etat.eleves.filter(function (e) { return e.niveau === niv; }).map(function (e) { return { v: "e:" + e.id, t: "Élève : " + e.nom + " " + e.prenom }; }));
    p.competences.forEach(function (c) {
      var nbRep = S.etat.eleves.filter(function (e) { return e.niveau === niv && S.reprise(e.id, c.id); }).length;
      html += '<div class="carte" id="' + c.id + '"><h3' + dirAttr + "><span class=\"badge\">" + esc(c.semaines) + "</span> " + esc(c.titre) + "</h3>" + (c.titreFr ? '<p class="muted">' + esc(c.titreFr) + "</p>" : "") +
        (nbRep ? '<div class="att">' + nbRep + " élève(s) en difficulté sur cette compétence (diagnostic ou évaluation).</div>" : "") +
        '<div class="grille2"><div><div class="lab"><b>Diagnostic</b></div><div' + dirAttr + ">" + esc(c.diag.consigne) + '</div><div class="muted">Attendu : <span dir="auto">' + esc(c.diag.attendu) + "</span> · " + esc(c.diag.critere) + "</div>" +
        '<div class="lab" style="margin-top:8px"><b>Évaluation courte</b></div><ul>' + c.eval.items.map(function (x) { return '<li dir="auto">' + esc(x) + "</li>"; }).join("") + '</ul><div class="muted">Seuil de réussite : <span dir="auto">' + esc(c.eval.seuil) + "</span></div>" +
        (c.seance ? '<p><a class="btn petit" href="#/seance/' + c.seance + '">Séance pilote</a></p>' : "") + "</div>" +
        "<div><div class=\"lab\"><b>Activités de remédiation</b></div><table>" + c.activites.map(function (a, i) {
          return '<tr><td><span class="badge">Aide ' + a.niveau + '</span></td><td><b dir="auto">' + esc(a.titre) + "</b><br>" + esc(a.description) + '</td><td style="white-space:nowrap"><select data-cible="' + c.id + "|" + i + '">' + opts(cibles, "", "Affecter à…") + '</select><br><input type="date" data-date="' + c.id + "|" + i + '"></td></tr>';
        }).join("") + "</table></div></div></div>";
    });
    var aff = S.etat.affectations.filter(function (a) { return a.niveau === niv && a.discipline === disc; });
    html += '<div class="carte"><h3>Affectations en cours</h3>' + (aff.length ? "<table><tr><th>Activité</th><th>Cible</th><th>Date</th><th></th></tr>" + aff.map(function (a) { return '<tr><td dir="auto">' + esc(a.activite) + "</td><td>" + esc(a.cibleNom) + "</td><td>" + esc(a.date || "") + '</td><td><label><input type="checkbox" data-fait="' + a.id + '"' + (a.fait ? " checked" : "") + '> faite</label> <button class="btn danger petit" data-aff-suppr="' + a.id + '">×</button></td></tr>'; }).join("") + "</table>" : '<p class="vide">Aucune.</p>') + "</div>";
    vue.innerHTML = html;
    $$("[data-cible]").forEach(function (s) {
      s.onchange = function () {
        if (!s.value) return;
        var k = s.getAttribute("data-cible").split("|"), c = S.competence(k[0]), a = c.activites[+k[1]], t = s.value.split(":");
        var nom = t[0] === "g" ? S.groupe(t[1]).nom : (function (e) { return e.nom + " " + e.prenom; })(S.eleve(t[1]));
        S.etat.affectations.push({ id: S.id("a"), competenceId: c.id, activite: a.titre, niveauAide: a.niveau, cibleType: t[0], cibleId: t[1], cibleNom: nom, niveau: niv, discipline: disc, date: $('[data-date="' + k.join("|") + '"]').value || "", fait: false });
        S.sauver(); toast("Activité affectée à " + nom); router();
      };
    });
    $$("[data-fait]").forEach(function (cb) { cb.onchange = function () { S.etat.affectations.filter(function (a) { return a.id === cb.getAttribute("data-fait"); })[0].fait = cb.checked; S.sauver(); }; });
    $$("[data-aff-suppr]").forEach(function (b) { b.onclick = function () { S.etat.affectations = S.etat.affectations.filter(function (a) { return a.id !== b.getAttribute("data-aff-suppr"); }); S.sauver(); router(); }; });
    $("#p-diag").onclick = function () { imprimerDiagnostic(niv, disc); };
    $$("[data-proj]").forEach(function (b) { b.onclick = function () { Projection.ouvrir(S.seance(b.getAttribute("data-proj"))); }; });
    if (location.hash.indexOf("#", 1) > 0) { var ancre = location.hash.split("#")[2]; var el = document.getElementById(ancre); if (el) el.scrollIntoView(); }
  }
  function imprimerDiagnostic(niv, disc) {
    var p = S.progression(niv, disc), D = R.disciplines[disc], et = S.etat.etablissement || {};
    var html = '<section class="page-a4"' + (D.dir === "rtl" ? ' dir="rtl"' : "") + '><div class="entete"><div>' + esc(et.nom) + "</div><div>Nom : ____________________ Date : ________</div></div><h1>Diagnostic initial · " + esc(niv) + " · " + esc(D.nom) + "</h1>" +
      p.competences.map(function (c, i) { return '<div class="zone-titre">' + (i + 1) + ". " + esc(c.titre) + '</div><div class="zone">' + esc(c.diag.consigne) + "</div>"; }).join("") +
      '<table><tr><th>Compétence</th><th>Critère</th><th style="width:16%">A / EC / NA</th></tr>' + p.competences.map(function (c) { return "<tr><td>" + esc(c.titre) + "</td><td>" + esc(c.diag.attendu) + " · " + esc(c.diag.critere) + "</td><td></td></tr>"; }).join("") + "</table></section>";
    imprimerHTML(html);
  }
  function imprimerHTML(html) {
    $("#impression").innerHTML = html; document.body.classList.add("imprime");
    setTimeout(function () { window.print(); setTimeout(function () { document.body.classList.remove("imprime"); }, 500); }, 50);
  }

  /* ============================================================ SÉANCES */
  /* ============================================================ PROGRAMME ANNUEL (24 semaines) */
  var EVAL_NOM = { diagnostic: "Diagnostic", controle: "Test de vérification", bilan: "Bilan final" };
  function dateCourte(iso) { return iso ? iso.slice(8) + "/" + iso.slice(5, 7) : ""; }
  function vAnnuel(h) {
    var ens = S.enseignant(ensActif()) || { disciplines: [] }, PR = Programme.P, L = Programme.lundis(), cour = Programme.semaineCourante();
    var cols = []; ens.disciplines.forEach(function (d) { ["5AEP", "6AEP"].forEach(function (n) { cols.push({ d: d, n: n }); }); });
    var html = "<h1>Programme annuel · " + esc(ens.nom || "") + '</h1><p class="muted" style="margin-top:-8px">24 semaines de soutien jusqu\'à fin juin, d\'après le guide « الدعم الممتد » 2025-2026 (phase 1 : p. 20-26) puis adaptation locale. Dates calculées depuis Paramètres › Calendrier.</p>';
    html += '<div class="barre-outils"><a class="btn sec petit" href="#/competences/5AEP/' + (ens.disciplines[0] || "fr") + '">Compétences et remédiation</a><a class="btn sec petit" href="#/seances?semaine=' + cour + '">Séances de la semaine ' + cour + '</a><a class="btn sec petit" href="ressources/Cahier des charges - soutien prolongé 5AEP-6AEP.docx">Cahier des charges (Word)</a><a class="btn sec petit" href="ressources/Grille de programmation 5AEP-6AEP.xlsx">Grille de programmation (Excel)</a></div>';
    PR.phases.forEach(function (ph) {
      html += '<div class="carte"><h2 style="margin-top:0">' + esc(ph.titre) + ' <span class="badge">semaines ' + ph.semaines[0] + "–" + ph.semaines[1] + '</span></h2><p class="muted">Guide : ' + esc(ph.guide) + "</p><table><tr><th>Sem.</th><th>Lundi</th>" + cols.map(function (x) { return "<th>" + esc(S.discNom(x.d)) + " " + x.n + "</th>"; }).join("") + "<th>Évaluation</th></tr>";
      for (var w = ph.semaines[0]; w <= ph.semaines[1]; w++) {
        html += '<tr class="' + (w === cour ? "sem-courante" : "") + '"><td><b>' + w + "</b></td><td>" + dateCourte(L[w - 1]) + "</td>" + cols.map(function (x) {
          var t = Programme.titreSemaine(x.d, x.n, w), slots = x.d === "ar" ? ["A", "B", "C"] : ["A", "B"];
          return '<td><div dir="auto" class="' + (x.d === "ar" ? "ar" : "") + '">' + esc(t) + '</div><div class="liens-slots">' + slots.map(function (sl) { var id = Programme.idSeance(x.d, x.n, w, sl); return '<a href="#/seance/' + id + '" title="Fiche de la séance ' + sl + '">' + sl + "</a>"; }).join("") + "</div></td>";
        }).join("") + "<td>" + (PR.evaluations[w] ? '<span class="badge att">' + EVAL_NOM[PR.evaluations[w]] + "</span>" : "") + "</td></tr>";
      }
      html += "</table></div>";
    });
    vue.innerHTML = html;
  }

  /* ============================================================ SÉANCES (par semaine, filtrées par enseignant) */
  function vSeances(h) {
    var ens = S.enseignant(ensActif()) || { disciplines: [] }, w = +(h.q.semaine || Programme.semaineCourante()), niv = h.q.niveau || "", L = Programme.lundis();
    var liste = Programme.seancesSemaine(w, ens.disciplines, niv);
    var html = "<h1>Séances et ressources</h1><p class=\"muted\" style=\"margin-top:-8px\">Chaque séance réunit la fiche enseignant, la projection (aide et corrigé au clic), le PowerPoint modifiable et la fiche Word (exercices + corrigé).</p>";
    html += '<div class="carte"><div class="barre-semaine"><a class="btn sec petit" href="#/seances?semaine=' + Math.max(1, w - 1) + "&niveau=" + niv + '" title="Semaine précédente">' + ico("gauche") + '</a><h2 style="margin:0">Semaine ' + w + " · " + esc(S.fmtDate(L[w - 1] || "")) + '</h2><a class="btn sec petit" href="#/seances?semaine=' + Math.min(24, w + 1) + "&niveau=" + niv + '" title="Semaine suivante">' + ico("droite") + '</a></div><div class="form-ligne"><label>Semaine<select id="sq-w">' + opts(L.map(function (l, k) { return { v: k + 1, t: "Semaine " + (k + 1) + " · " + dateCourte(l) }; }), w) + '</select></label><label>Groupe<select id="sq-n">' + opts([{ v: "5AEP", t: "Groupe 5AEP" }, { v: "6AEP", t: "Groupe 6AEP" }], niv, "Les deux groupes") + "</select></label>" + (Programme.P.evaluations[w] ? '<span class="badge att">' + EVAL_NOM[Programme.P.evaluations[w]] + " cette semaine</span>" : "") + "</div></div>";
    ["5AEP", "6AEP"].forEach(function (n) {
      var l = liste.filter(function (s) { return s.niveau === n; }); if (!l.length) return;
      html += "<h2>Groupe " + n + '</h2><div class="grille3">';
      l.forEach(function (s) {
        html += '<div class="carte seance-carte"><div class="couv ' + s.discipline + '">' + ico(ICO_DISC[s.discipline] || "livre") + '<span class="niv">' + esc(s.niveau) + " · " + esc(s.slot) + "</span></div><div>" + badgeDisc(s.discipline) + '<span class="badge">' + s.duree + " min</span>" + (s.evaluation ? '<span class="badge att">' + EVAL_NOM[s.evaluation] + "</span>" : "") + (s.animation ? '<span class="badge ok">animation</span>' : "") + '</div><h3 dir="auto">' + esc(s.titre) + '</h3><p class="muted">' + esc(s.typeSeance || "") + "</p>" +
          '<div class="actions"><a class="btn petit" href="#/seance/' + s.id + '">Fiche</a><button class="btn sec petit" data-proj="' + s.id + '">Projeter</button><a class="btn sec petit" href="ressources/pptx/' + s.id + '.pptx" download>PowerPoint</a><a class="btn sec petit" href="ressources/fiches/' + s.id + '.docx" download>Word</a></div></div>';
      });
      html += "</div>";
    });
    var autres = S.seances().filter(function (s) { return !s.programme && ens.disciplines.indexOf(s.discipline) >= 0; });
    if (autres.length) html += '<details class="carte"><summary><b>Séances pilotes de la première version (' + autres.length + ")</b></summary><ul>" + autres.map(function (s) { return '<li><a href="#/seance/' + s.id + '" dir="auto">' + esc(s.niveau + " · " + s.titre) + "</a></li>"; }).join("") + "</ul></details>";
    vue.innerHTML = html;
    $("#sq-w").onchange = $("#sq-n").onchange = function () { location.hash = "#/seances?semaine=" + $("#sq-w").value + "&niveau=" + $("#sq-n").value; };
    $$("[data-proj]").forEach(function (b) { b.onclick = function () { Projection.ouvrir(S.seance(b.getAttribute("data-proj"))); }; });
  }

  function listeHTML(t) { return t && t.length ? "<ul>" + t.map(function (x) { return "<li>" + esc(x) + "</li>"; }).join("") + "</ul>" : '<p class="vide">—</p>'; }
  function vSeance(h) {
    var s = S.seance(h.a[0]); if (!s) { vue.innerHTML = '<p class="vide">Séance introuvable.</p>'; return; }
    var date = h.q.date, cr = h.q.cr ? S.creneau(h.q.cr) : null, ar = s.dir === "rtl", dA = ar ? ' dir="rtl" class="ar"' : "";
    var html = '<p class="fil"><a href="#/seances">' + ico("gauche") + ' Séances</a><a href="#/tableau">Tableau de bord</a></p>';
    if (cr && date) {
      var g = S.groupe(cr.groupeId) || {}, e = Journal.entree(date, cr);
      html += '<div class="ok"><b>Séance du ' + esc(S.fmtDate(date)) + "</b>, " + esc(cr.debut + "–" + cr.fin) + " · " + esc(g.nom || "") + " · statut cahier-journal : " + (e.statut === "realise" ? "renseigné" : "prévu") + "</div>";
    }
    html += '<section class="fiche-hero ' + s.discipline + '"><div class="fh-ico">' + ico(ICO_DISC[s.discipline] || "livre") + '</div><div class="fh-txt"><div>' + '<span class="badge clair">' + esc(S.discNom(s.discipline)) + '</span><span class="badge clair">' + esc(s.niveau) + '</span><span class="badge clair">' + ico("horloge") + " " + s.duree + " min</span>" + alignBadge(s) + "</div><h1" + dA + ">" + esc(s.titre) + "</h1>" + (s.titreFr ? '<div class="fh-sous">' + esc(s.titreFr) + "</div>" : "") +
      '<div class="fh-act"><button class="btn acc" id="s-proj">' + ico("projeter") + ' Lancer la projection</button>' + (cr && date ? '<a class="btn blanc" href="' + lienJournal(date, cr.id) + '">Renseigner le cahier-journal</a>' : "") +
      '<a class="btn blanc" href="ressources/pptx/' + s.id + '.pptx" download>PowerPoint</a><a class="btn blanc" href="ressources/fiches/' + s.id + '.docx" download>Word</a></div></div></section>' +
      '<div class="barre-outils"><button class="btn sec petit" id="s-imp-fiche">Imprimer la fiche enseignant</button><button class="btn sec petit" id="s-imp-ex">Imprimer la fiche d\'exercices</button><button class="btn sec petit" id="s-imp-corr">Imprimer le corrigé</button><a class="btn sec petit" href="#/editer/' + s.id + '">Modifier la fiche</a></div>';
    if (s.programme) html += '<div class="carte"><div class="grille2"><div><h3>Place dans le programme</h3><p>Semaine ' + s.semaine + " · " + esc((Programme.phaseDe(s.semaine) || {}).titre || "") + " · séance " + esc(s.slot) + " (" + esc(s.typeSeance) + ")" + (s.evaluation ? ' <span class="badge att">' + EVAL_NOM[s.evaluation] + "</span>" : "") + '</p><h3>Difficulté ciblée</h3><p dir="auto">' + esc(s.difficulte || "") + "</p></div>" +
      (s.animation ? '<div><h3>Animation à projeter</h3><div class="anim-vignette" data-video="' + esc(s.animation.fichier) + '"><img src="' + esc(s.animation.fichier.replace(/\.mp4$/, ".jpg")) + '" alt="' + esc(s.animation.titre) + '" loading="lazy"><span class="btn acc petit">Lire l\'animation</span></div><p><b>À observer :</b> ' + esc(s.animation.observer) + "<br><b>Question :</b> " + esc(s.animation.question) + '<br><span class="muted">Réponse : ' + esc(s.animation.reponse) + "</span></p></div>" : "<div></div>") + "</div></div>";
    html += ficheHTML(s);
    vue.innerHTML = html;
    $$(".anim-vignette").forEach(function (v) { v.onclick = function () { v.innerHTML = '<video src="' + v.getAttribute("data-video") + '" controls autoplay playsinline></video>'; v.onclick = null; }; });

    $("#s-proj").onclick = function () { Projection.ouvrir(s); };
    $("#s-imp-fiche").onclick = function () { imprimerHTML('<section class="page-a4"' + (ar ? ' dir="rtl"' : "") + "><h1>" + esc(s.titre) + "</h1>" + ficheHTML(s) + "</section>"); };
    $("#s-imp-ex").onclick = function () { imprimerHTML(exercicesHTML(s, false)); };
    $("#s-imp-corr").onclick = function () { imprimerHTML(exercicesHTML(s, true)); };
  }
  function alignBadge(s) {
    if (!s.alignement) return "";
    var a = s.alignement.statut;
    return a === "verifie" ? '<span class="badge ok">Alignement vérifié (références consultées)</span>' : '<span class="badge att">Alignement à vérifier</span>';
  }
  function ficheHTML(s) {
    var ar = s.dir === "rtl", dA = ar ? ' dir="rtl" class="ar"' : "";
    var h = '<div class="carte"><div class="grille2"><div><h3>Compétence ciblée</h3><p' + dA + ">" + esc(s.competence) + "</p><h3>Objectif observable</h3><p>" + esc(s.objectif) + "</p></div><div><h3>Prérequis</h3>" + listeHTML(s.prerequis) + "<h3>Matériel</h3>" + listeHTML(s.materiel) + "</div></div></div>";
    if (s.alignement) h += '<div class="carte"><h3>Alignement sur les documents officiels</h3>' + alignBadge(s) + "<p>" + esc(s.alignement.note) + "</p><ul>" + (s.alignement.refs || []).map(function (rid) { var r = R.references.filter(function (x) { return x.id === rid; })[0]; return r ? '<li dir="auto"><b>' + esc(r.titre) + "</b> — " + esc(r.emetteur) + (r.url ? ' · <a href="' + esc(r.url) + '" target="_blank" rel="noopener">source</a>' : "") + "</li>" : ""; }).join("") + "</ul></div>";
    if (s.notion) {
      var n = s.notion;
      h += '<div class="carte"><h3>La notion</h3><p>' + esc(n.definition) + '</p><div class="grille2"><div><h3>Vocabulaire</h3><table><tr><th>Français</th><th>العربية</th></tr>' + (n.vocabulaire || []).map(function (v) { return "<tr><td>" + esc(v.fr) + '</td><td dir="rtl" class="ar">' + esc(v.ar) + "</td></tr>"; }).join("") + "</table><h3>Représentations</h3>" + listeHTML(n.representations) + "</div><div><h3>Procédure</h3><ol>" + n.procedure.map(function (x) { return "<li>" + esc(x) + "</li>"; }).join("") + "</ol><h3>Conditions d'application</h3>" + listeHTML(n.conditions) + "</div></div></div>";
    }
    if (s.texte) {
      h += '<div class="carte"' + (ar ? ' dir="rtl"' : "") + '><h3>Texte de lecture : <span' + dA + ">" + esc(s.texte.titre) + '</span></h3><div class="texte-lecture' + (ar ? " ar" : "") + '">' + Projection.texteLecture(s.texte.groupesSens) + "</div>" +
        (s.texte.versionVocalisee ? '<h3>Version entièrement vocalisée (aide, retirée au fil des lectures)</h3><div class="texte-lecture ar">' + esc(s.texte.versionVocalisee) + "</div>" : "") +
        (s.texte.versionAutonome ? '<h3>Version à lire en autonomie</h3><div class="texte-lecture' + (ar ? " ar" : "") + '">' + esc(s.texte.versionAutonome) + "</div>" : "") +
        (s.texte.motsCles ? "<h3>Cartes de mots</h3><div class=\"cartes-mots\">" + s.texte.motsCles.map(function (m) { return "<span>" + esc(m) + "</span>"; }).join("") + "</div>" : "") +
        (s.texte.questions ? '<h3>Questions de compréhension</h3><table dir="' + (ar ? "rtl" : "ltr") + '"><tr><th>Type</th><th>Question</th><th>Réponse attendue</th><th>Justification dans le texte</th></tr>' + s.texte.questions.map(function (q) { return "<tr><td>" + esc(q.type) + "</td><td>" + esc(q.q) + "</td><td>" + esc(q.r) + "</td><td>" + esc(q.preuve || "") + "</td></tr>"; }).join("") + "</table>" : "") + "</div>";
    }
    if (s.regles) h += '<div class="carte"><h3>Règles et stratégies (langage élève)</h3>' + listeHTML(s.regles).replace(/<ul>/, "<ul" + dA + ">") + "</div>";
    if (s.exempleResolu) h += '<div class="carte"' + (ar ? ' dir="rtl"' : "") + '><h3>Exemple résolu et commenté</h3><p><b>' + esc(s.exempleResolu.enonce) + "</b></p><ol>" + s.exempleResolu.etapes.map(function (x) { return "<li>" + esc(x) + "</li>"; }).join("") + "</ol>" + (s.exempleResolu.commentaire ? '<div class="aide-ens">' + esc(s.exempleResolu.commentaire) + "</div>" : "") + "</div>";
    h += "<h2>Déroulement (démarche explicite)</h2>";
    s.etapes.forEach(function (e, i) {
      h += '<div class="phase"><h3><span>' + (i + 1) + ". " + esc(e.phase) + '</span><span class="badge">' + e.duree + " min</span></h3>" +
        '<div class="lab">Ce que fait l\'enseignant</div>' + listeHTML(e.enseignant) +
        '<div class="lab">Consignes exactes</div><div' + dA + ">" + listeHTML(e.consignes) + "</div>" +
        '<div class="lab">Réponses attendues</div><div' + dA + ">" + listeHTML(e.reponses) + "</div>" +
        (e.aides && e.aides.length ? '<div class="lab">Aides prévues (au moment du besoin)</div>' + e.aides.map(function (a) { return '<div class="aide-ens"><b>' + esc(a.moment) + " :</b> <span dir=\"auto\">" + esc(a.aide) + "</span></div>"; }).join("") : "") +
        (e.retrait ? '<div class="lab">Retrait progressif de l\'aide</div><p>' + esc(e.retrait) + "</p>" : "") + "</div>";
    });
    h += '<div class="carte"><h3>Erreurs fréquentes et aides ciblées</h3><table><tr><th>Erreur</th><th>Cause probable</th><th>Aide</th></tr>' + s.erreurs.map(function (x) { return '<tr><td dir="auto">' + esc(x.erreur) + "</td><td>" + esc(x.cause) + '</td><td dir="auto">' + esc(x.aide) + "</td></tr>"; }).join("") + "</table></div>";
    h += '<div class="carte"><h3>Différenciation</h3><table><tr><th>Profil</th><th>Propositions</th></tr>' + s.differenciation.map(function (x) { return "<tr><td>" + esc(x.profil) + "</td><td>" + esc(x.propositions) + "</td></tr>"; }).join("") + "</table></div>";
    h += exercicesBloc(s);
    h += '<div class="carte"' + (ar ? ' dir="rtl"' : "") + '><h3>Vérification rapide des acquis</h3><table><tr><th>Question</th><th>Réponse</th></tr>' + s.verification.items.map(function (x) { return "<tr><td>" + esc(x.q) + "</td><td>" + esc(x.r) + "</td></tr>"; }).join("") + '</table><p class="muted">' + esc(s.verification.critere) + "</p></div>";
    return h;
  }
  function exercicesBloc(s) {
    var ar = s.dir === "rtl";
    return '<div class="carte"' + (ar ? ' dir="rtl"' : "") + '><h3>Activités et corrigés</h3><table><tr><th>Type</th><th>Consigne</th><th>Réponse</th><th>Correction expliquée</th></tr>' + s.exercices.map(function (x) { return "<tr><td>" + esc(x.type) + "</td><td>" + esc(x.consigne) + "</td><td><b>" + esc(x.r) + "</b></td><td>" + esc(x.explication) + "</td></tr>"; }).join("") + "</table></div>";
  }
  function exercicesHTML(s, corrige) {
    var ar = s.dir === "rtl";
    return '<section class="page-a4"' + (ar ? ' dir="rtl"' : "") + '><div class="entete"><div>' + esc(s.niveau) + " · " + esc(S.discNom(s.discipline)) + "</div><div>" + (ar ? "الاسم: ______________ التاريخ: ________" : "Nom : ______________ Date : ________") + "</div></div><h1>" + esc(s.titre) + (corrige ? (ar ? " — التصحيح" : " — Corrigé") : "") + "</h1>" +
      (s.texte ? '<div class="zone" style="font-size:13pt;line-height:1.8">' + esc(s.texte.versionAutonome || s.texte.groupesSens.replace(/\s*\/+\s*/g, " ")) + "</div>" : "") +
      s.exercices.map(function (x, i) { return '<div class="zone-titre">' + (i + 1) + ". " + esc(x.consigne) + '</div><div class="zone" style="min-height:' + (corrige ? 10 : 16) + 'mm">' + (corrige ? "<b>" + esc(x.r) + "</b><br>" + esc(x.explication) : "") + "</div>"; }).join("") + "</section>";
  }

  /* ------------------------------------------------------------ édition d'une fiche */
  function vEditer(h) {
    var s = S.seance(h.a[0]); if (!s) { vue.innerHTML = '<p class="vide">Séance introuvable.</p>'; return; }
    var dA = s.dir === "rtl" ? ' dir="rtl"' : "";
    function ta(idx, val, lab) { return '<label class="muted">' + lab + "<textarea" + dA + ' data-ed="' + idx + '">' + esc(Array.isArray(val) ? val.join("\n") : val || "") + "</textarea></label>"; }
    var html = '<p><a href="#/seance/' + s.id + '">← Retour à la fiche</a></p><h1>Modifier la fiche : ' + esc(s.titre) + '</h1><p class="muted">Une ligne par élément de liste. Les modifications sont enregistrées sur cet ordinateur et utilisées pour la projection et le cahier-journal. Pour mettre à jour le fichier PowerPoint, relancez « outils/generer.sh » ou modifiez-le directement dans PowerPoint.</p><div class="carte">' +
      ta("titre", s.titre, "Titre") + ta("competence", s.competence, "Compétence ciblée") + ta("objectif", s.objectif, "Objectif observable") + ta("prerequis", s.prerequis, "Prérequis") + ta("materiel", s.materiel, "Matériel") + "</div>";
    s.etapes.forEach(function (e, i) {
      html += '<div class="carte"><h3>' + (i + 1) + ". " + esc(e.phase) + '</h3><label class="muted">Durée (min) <input type="number" data-ed="etapes.' + i + '.duree" value="' + e.duree + '"></label>' + ta("etapes." + i + ".enseignant", e.enseignant, "Ce que fait l'enseignant") + ta("etapes." + i + ".consignes", e.consignes, "Consignes exactes") + ta("etapes." + i + ".reponses", e.reponses, "Réponses attendues") + "</div>";
    });
    s.diapos.forEach(function (d, i) {
      html += '<div class="carte"><h3>Diapositive ' + (i + 1) + "</h3>" + ta("diapos." + i + ".titre", d.titre, "Titre") + ta("diapos." + i + ".consigne", d.consigne, "Consigne") + ta("diapos." + i + ".aide", d.aide, "Aide (révélée à la demande)") + ta("diapos." + i + ".correction", d.correction, "Correction (révélée à la demande)") + "</div>";
    });
    html += '<button class="btn" id="ed-ok">Enregistrer la fiche</button>' + (s._modifiee ? '<button class="btn danger" id="ed-reset">Revenir à la version d\'origine</button>' : "");
    vue.innerHTML = html;
    $("#ed-ok").onclick = function () {
      var n = S.copie(s); delete n._modifiee;
      $$("[data-ed]").forEach(function (el) {
        var path = el.getAttribute("data-ed").split("."), cible = n;
        for (var i = 0; i < path.length - 1; i++) cible = cible[path[i]];
        var k = path[path.length - 1], v = el.value;
        if (k === "duree") v = +v || 0;
        else if (Array.isArray(cible[k])) v = lignes(v);
        cible[k] = v;
      });
      n.duree = n.etapes.reduce(function (t, e) { return t + (+e.duree || 0); }, 0);
      S.etat.seancesModifiees[s.id] = n; S.sauver(); toast("Fiche enregistrée"); location.hash = "#/seance/" + s.id;
    };
    if (s._modifiee) $("#ed-reset").onclick = function () { delete S.etat.seancesModifiees[s.id]; S.sauver(); toast("Version d'origine rétablie"); location.hash = "#/seance/" + s.id; };
  }

  /* ============================================================ CAHIER-JOURNAL */
  function vJournal(h) {
    if (h.a[0] === "saisie") return vSaisie(h);
    var lundi = semaineDepuis(h.q), du = h.q.du || S.iso(lundi), au = h.q.au || decalerSemaine(lundi, 0).replace(/.*/, function () { var d = new Date(lundi); d.setDate(d.getDate() + 5); return S.iso(d); });
    var ens = S.enseignant(ensActif()), entrees = Journal.entreesEnseignant(ensActif(), du, au);
    var html = "<h1>Cahier-journal · " + esc(ens ? ens.nom : "") + "</h1>" +
      '<div class="carte"><div class="form-ligne"><label>Du<input type="date" id="j-du" value="' + du + '"></label><label>Au<input type="date" id="j-au" value="' + au + '"></label><button class="btn sec" id="j-voir">Afficher</button>' +
      '<a class="btn sec" href="#/journal?semaine=' + decalerSemaine(lundi, -1) + '">◀ Semaine précédente</a><a class="btn sec" href="#/journal?semaine=' + decalerSemaine(lundi, 1) + '">Semaine suivante ▶</a></div>' +
      '<p><button class="btn" id="j-imp">Imprimer la période (A4)</button><button class="btn sec" id="j-docx">Exporter en Word (.docx)</button></p></div>';
    html += "<table><tr><th>Date</th><th>Créneau</th><th>Groupe</th><th>Discipline</th><th>Séance / objectif</th><th>Statut</th><th></th></tr>" +
      (entrees.length ? entrees.map(function (e) {
        return "<tr><td>" + esc(Store.fmtDate(e.date)) + "</td><td>" + esc(e.debut + "–" + e.fin) + "</td><td>" + esc(e.groupe) + "</td><td>" + badgeDisc(e.discipline) + '</td><td dir="auto">' + esc(e.titre || e.competence || "À préparer") + "</td><td>" + (e.statut === "realise" ? '<span class="badge ok">Renseigné</span>' : '<span class="badge">Prévu</span>') + '</td><td><a class="btn petit" href="' + lienJournal(e.date, e.creneauId) + '">Ouvrir</a></td></tr>';
      }).join("") : '<tr><td colspan="7" class="vide">Aucun créneau sur la période.</td></tr>') + "</table>";
    vue.innerHTML = html;
    $("#j-voir").onclick = function () { location.hash = "#/journal?du=" + $("#j-du").value + "&au=" + $("#j-au").value + "&semaine=" + $("#j-du").value; };
    $("#j-imp").onclick = function () { Journal.imprimer(entrees); };
    $("#j-docx").onclick = function () { Journal.exporterDocx(entrees, "cahier-journal_" + du + "_" + au + ".docx").then(function () { toast("Fichier Word généré"); }); };
  }
  function vSaisie(h) {
    var cr = S.creneau(h.q.cr), date = h.q.date;
    if (!cr || !date) { vue.innerHTML = '<p class="vide">Créneau introuvable.</p>'; return; }
    var e = Journal.entree(date, cr), g = S.groupe(cr.groupeId) || {};
    var choix = S.seances().filter(function (s) { return s.discipline === cr.discipline && s.niveau === g.niveau; });
    var html = '<p><a href="#/journal?semaine=' + date + '">← Cahier-journal</a></p><h1>Cahier-journal · ' + esc(S.fmtDate(date)) + "</h1>" +
      '<div class="carte"><table><tr><th>Créneau · durée</th><td>' + esc(e.debut + "–" + e.fin) + " · " + S.fmtDuree(e.duree) + "</td><th>Groupe · niveau</th><td>" + esc(e.groupe + " · " + e.niveau) + "</td></tr><tr><th>Discipline</th><td>" + badgeDisc(e.discipline) + '</td><th>Séance</th><td><select id="j-seance">' + opts(choix.map(function (s) { return { v: s.id, t: s.titre }; }), e.seanceId, "(séance libre)") + "</select> " + (e.seanceId ? '<a href="' + lienSeance(e.seanceId, date, cr.id) + '">ouvrir la fiche</a>' : "") + "</td></tr></table>" +
      '<h3>Avant la séance : ce qui est prévu</h3><label class="muted">Compétence<textarea id="j-comp" dir="auto">' + esc(e.competence) + '</textarea></label><label class="muted">Objectif<textarea id="j-obj">' + esc(e.objectif) + '</textarea></label><label class="muted">Étapes prévues (une par ligne, « phase (durée min) »)<textarea id="j-etapes">' + esc((e.etapes || []).map(function (x) { return x.phase + " (" + x.duree + " min)"; }).join("\n")) + '</textarea></label><label class="muted">Ressources<textarea id="j-res">' + esc((e.ressources || []).join("\n")) + "</textarea></label></div>" +
      '<div class="carte"><h3>Après la séance</h3><label class="muted">Ce qui a été réalisé<textarea id="j-real">' + esc(e.realise) + '</textarea></label><label class="muted">Difficultés observées<textarea id="j-diff">' + esc(e.difficultes) + '</textarea></label><label class="muted">Acquis constatés<textarea id="j-acq">' + esc(e.acquis) + '</textarea></label><label class="muted">Reprises prévues / suites à donner<textarea id="j-suite">' + esc(e.suites) + '</textarea></label><div class="form-ligne"><label>Taux de réussite (%)<input type="number" min="0" max="100" id="j-taux" value="' + esc(e.taux || "") + '"></label></div><label class="muted">Observations<textarea id="j-obs">' + esc(e.observations || "") + "</textarea></label></div>";
    /* mise à jour rapide du suivi */
    var s = e.seanceId ? S.seance(e.seanceId) : null, comp = s ? s.competenceId : null, els = S.etat.eleves.filter(function (x) { return x.groupeId === cr.groupeId; });
    if (comp) html += '<div class="carte"><h3>Résultat de la vérification (évaluation courte) · <span dir="auto">' + esc(S.competence(comp).titre) + "</span></h3><table><tr><th>Élève</th><th>Diagnostic</th><th>Résultat du jour</th></tr>" + els.map(function (x) { var st = S.statut(x.id, comp); return "<tr><td>" + esc(x.nom + " " + x.prenom) + "</td><td>" + statutBadge(st.diag) + '</td><td><select data-ev="' + x.id + '">' + opts(R.echelle.map(function (k) { return { v: k.code, t: k.code + " · " + k.nom }; }), st.eval || "", "–") + "</select></td></tr>"; }).join("") + "</table></div>";
    html += '<button class="btn" id="j-ok">Enregistrer dans le cahier-journal</button><button class="btn sec" id="j-imp1">Imprimer cette page</button>' + (e.seanceId ? '<button class="btn sec" id="j-proj">Projeter la séance</button>' : "");
    vue.innerHTML = html;
    function lire() {
      e.competence = $("#j-comp").value; e.objectif = $("#j-obj").value;
      e.etapes = lignes($("#j-etapes").value).map(function (l) { var m = l.match(/^(.*?)\s*\((\d+)\s*min\)\s*$/); return m ? { phase: m[1], duree: +m[2] } : { phase: l, duree: "" }; });
      e.ressources = lignes($("#j-res").value);
      e.realise = $("#j-real").value; e.difficultes = $("#j-diff").value; e.acquis = $("#j-acq").value; e.suites = $("#j-suite").value; e.taux = $("#j-taux").value; e.observations = $("#j-obs").value;
      if (e.realise || e.difficultes || e.acquis || e.suites) e.statut = "realise";
      $$("[data-ev]").forEach(function (sel) { if (sel.value) S.setStatut(sel.getAttribute("data-ev"), comp, "eval", sel.value); });
      return e;
    }
    $("#j-seance").onchange = function () {
      var p = Journal.prevu(date, cr, this.value);
      ["seanceId", "titre", "competence", "objectif", "etapes", "ressources"].forEach(function (k) { e[k] = p[k]; });
      Journal.enregistrer(e); router();
    };
    $("#j-ok").onclick = function () { Journal.enregistrer(lire()); toast("Cahier-journal enregistré"); router(); };
    $("#j-imp1").onclick = function () { Journal.imprimer([lire()]); };
    if ($("#j-proj")) $("#j-proj").onclick = function () { Projection.ouvrir(S.seance(e.seanceId)); };
  }

  /* ============================================================ PARAMÈTRES */
  function vParametres() {
    var et = S.etat.etablissement || {};
    var html = "<h1>Paramètres et sauvegarde</h1><div class=\"carte\"><h3>Établissement (en-tête du cahier-journal)</h3><div class=\"form-ligne\">" +
      ["nom", "direction", "academie", "annee"].map(function (k) { return '<label>' + { nom: "Établissement", direction: "Direction provinciale", academie: "Académie (AREF)", annee: "Année scolaire" }[k] + '<input data-et="' + k + '" value="' + esc(et[k] || "") + '" size="28"></label>'; }).join("") +
      '<label>Quota hebdomadaire (minutes)<input type="number" data-et="quotaHebdoMinutes" value="' + S.quota() + '"></label></div></div>' +
      '<div class="carte"><h3>Enseignants</h3><table><tr><th>Nom</th><th>Disciplines</th></tr>' + S.etat.enseignants.map(function (e) { return '<tr><td><input data-ens="' + e.id + '" value="' + esc(e.nom) + '" size="40"></td><td>' + Object.keys(R.disciplines).map(function (d) { return '<label><input type="checkbox" data-ensd="' + e.id + "|" + d + '"' + (e.disciplines.indexOf(d) >= 0 ? " checked" : "") + "> " + R.disciplines[d].nom + "</label> "; }).join("") + "</td></tr>"; }).join("") + "</table>" +
      '<p><button class="btn" id="par-ok">Enregistrer</button></p></div>' +
      '<div class="carte"><h3>Calendrier du programme (24 semaines jusqu\'à fin juin)</h3><p class="muted">Indiquez le lundi de la première semaine d\'intervention et les lundis des semaines de vacances : les semaines du programme, l\'emploi du temps et le cahier-journal se recalent automatiquement.</p><div class="form-ligne"><label>Premier lundi<input type="date" id="cal-debut" value="' + esc((S.etat.calendrier || Programme.P.calendrier).debut) + '"></label><label>Semaines de vacances (lundis, séparés par des virgules)<input id="cal-vac" size="40" value="' + esc(((S.etat.calendrier || Programme.P.calendrier).vacances || []).join(", ")) + '"></label><button class="btn" id="cal-ok">Enregistrer le calendrier</button></div><p class="muted">Semaine 1 : ' + esc(S.fmtDate(Programme.lundis()[0])) + " · semaine 24 : " + esc(S.fmtDate(Programme.lundis()[23])) + "</p></div>" +
      '<div class="carte"><h3>Comptes</h3><table><tr><th>Enseignant</th><th>Disciplines</th><th>Code</th><th></th></tr>' + S.etat.enseignants.filter(function (e) { return e.role; }).map(function (e) { return "<tr><td>" + esc(e.nom) + "</td><td>" + esc(e.disciplines.map(S.discNom).join(", ")) + "</td><td>" + ((S.etat.comptes || {})[e.id] ? "défini" : "à choisir à la prochaine connexion") + '</td><td><button class="btn sec petit" data-rz="' + e.id + '">Réinitialiser le code</button></td></tr>'; }).join("") + "</table></div>" +
      '<div class="carte"><h3>Sauvegarde</h3><p class="muted">Les données sont enregistrées automatiquement dans ce navigateur, sur cet ordinateur. Exportez régulièrement une sauvegarde pour la conserver ou la transférer sur un autre poste.</p><button class="btn" id="sv-exp">Exporter une sauvegarde (.json)</button> <label class="btn sec">Restaurer une sauvegarde<input type="file" id="sv-imp" accept=".json" hidden></label> <button class="btn danger" id="sv-reset">Revenir aux données fictives</button><p class="muted">Dernière modification : ' + esc(S.etat.majLe ? new Date(S.etat.majLe).toLocaleString("fr-FR") : "—") + "</p></div>" +
      '<div class="carte"><h3>Références consultées</h3><ul>' + R.references.map(function (r) { return '<li dir="auto"><b>' + esc(r.titre) + "</b> — " + esc(r.emetteur) + "<br><span class=\"muted\">" + esc(r.note) + "</span>" + (r.url ? ' <a href="' + esc(r.url) + '" target="_blank" rel="noopener">source</a>' : "") + "</li>"; }).join("") + "</ul></div>";
    vue.innerHTML = html;
    $("#par-ok").onclick = function () {
      $$("[data-et]").forEach(function (i) { var k = i.getAttribute("data-et"); et[k] = k === "quotaHebdoMinutes" ? (+i.value || 450) : i.value; });
      S.etat.etablissement = et;
      $$("[data-ens]").forEach(function (i) { S.enseignant(i.getAttribute("data-ens")).nom = i.value; });
      S.etat.enseignants.forEach(function (e) { e.disciplines = Object.keys(R.disciplines).filter(function (d) { return $('[data-ensd="' + e.id + "|" + d + '"]').checked; }); });
      S.sauver(); entete(); toast("Paramètres enregistrés");
    };
    $("#cal-ok").onclick = function () {
      var vac = $("#cal-vac").value.split(/[,;\s]+/).filter(function (x) { return /^\d{4}-\d{2}-\d{2}$/.test(x); });
      if (!$("#cal-debut").value) return toast("Date de début manquante");
      S.etat.calendrier = { debut: $("#cal-debut").value, vacances: vac }; S.sauver(); toast("Calendrier enregistré"); router();
    };
    $$("[data-rz]").forEach(function (b) { b.onclick = function () { if (confirm("Effacer le code de cet enseignant ? Il en choisira un nouveau à la prochaine connexion.")) { Programme.reinitialiserCode(b.getAttribute("data-rz")); toast("Code effacé"); router(); } }; });
    $("#sv-exp").onclick = function () { telecharger("sauvegarde-soutien_" + S.iso(new Date()) + ".json", JSON.stringify(S.etat, null, 1)); };
    $("#sv-imp").onchange = function (ev) {
      var f = ev.target.files[0]; if (!f) return;
      f.text().then(function (t) { var o = JSON.parse(t); if (!o.creneaux || !o.eleves) throw new Error("Ce fichier n'est pas une sauvegarde du logiciel."); S.remplacer(o); Programme.migrer(); toast("Sauvegarde restaurée"); router(); }).catch(function (e) { toast("Restauration impossible : " + e.message); });
    };
    $("#sv-reset").onclick = function () { if (confirm("Effacer toutes les données saisies et revenir aux données fictives ?")) { S.reinitialiser(); Programme.migrer(); toast("Données fictives rechargées"); router(); } };
  }

  /* ============================================================ ROUTEUR */
  var VUES = { tableau: vTableau, emploi: vEmploi, groupes: vGroupes, eleve: vEleve, programme: vAnnuel, competences: vProgramme, seances: vSeances, seance: vSeance, editer: vEditer, journal: vJournal, parametres: vParametres };
  var MENU = { eleve: "groupes", seance: "seances", editer: "seances", competences: "programme" };
  function router() {
    var h = parseHash();
    entete();
    $$("#menu a").forEach(function (a) { a.classList.toggle("actif", a.getAttribute("data-r") === (MENU[h.r] || h.r)); });
    (VUES[h.r] || vTableau)(h);
    decorer();
    vue.classList.remove("entre"); void vue.offsetWidth; vue.classList.add("entre");
    window.scrollTo(0, 0);
  }
  /* Icônes sur les boutons et tableaux défilants, appliqués à chaque écran */
  var ICO_BTN = [[/^Projeter/, "projeter"], [/^Imprimer/, "imprimer"], [/^PowerPoint/, "pptx"], [/^Word|^Exporter en Word/, "word"], [/^Modifier/, "modifier"], [/^Ajouter|^Créer/, "ajouter"], [/^Importer|^Restaurer/, "import"], [/^Exporter|^Télécharger/, "export"], [/^Enregistrer/, "sauver"], [/^Supprimer/, "suppr"], [/^Cahier-journal|^Renseigner/, "journal"], [/^Fiche|^Séance pilote/, "livre"], [/^Ouvrir/, "fleche"]];
  function decorer() {
    $$("main .btn").forEach(function (b) {
      if (b.querySelector("svg")) return;
      var t = b.textContent.trim();
      for (var i = 0; i < ICO_BTN.length; i++) if (ICO_BTN[i][0].test(t)) { b.insertAdjacentHTML("afterbegin", ico(ICO_BTN[i][1])); break; }
    });
    $$("main table").forEach(function (t) { if (!t.parentNode.classList.contains("tab-wrap")) { var w = document.createElement("div"); w.className = "tab-wrap"; t.parentNode.insertBefore(w, t); w.appendChild(t); } });
  }
  $$("#menu a").forEach(function (a) { a.insertAdjacentHTML("afterbegin", ico(a.getAttribute("data-i"))); });
  /* Dans l'application de bureau : PowerPoint, Word et modèles s'ouvrent directement dans le bon logiciel. */
  if (window.bureau) document.addEventListener("click", function (ev) {
    var a = ev.target.closest && ev.target.closest('a[href^="ressources/"]');
    if (!a) return;
    ev.preventDefault();
    window.bureau.ouvrir(decodeURI(a.getAttribute("href"))).then(function (r) { toast(/Soutien scolaire/.test(r) ? "Ouverture du fichier (copie dans Documents › Soutien scolaire)" : "Ouverture impossible : " + r); });
  });
  (function () {
    var ea = document.getElementById("ecran-accueil");
    if (!ea) return;
    if (sessionStorage.getItem("soutien-accueil-vu")) { ea.remove(); return; }
    sessionStorage.setItem("soutien-accueil-vu", "1");
    setTimeout(function () { ea.remove(); }, 2300);
  })();
  window.addEventListener("hashchange", router);
  window.SoutienApp = { router: router };
  router();
})();
