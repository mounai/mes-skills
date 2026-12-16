/* Mode projection plein écran : n'affiche que les contenus destinés aux élèves.
 * Touches : → / Espace = suivant, ← = précédent, A = aide, C = correction, Échap = quitter. */
var Projection = (function () {
  function esc(s) { return String(s == null ? "" : s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }

  function coul(c, k) { if (c) return c.charAt(0) === "#" ? c : "#" + c; return ["#3b82f6", "#ef6a43", "#18905a", "#a855f7"][k % 4]; }
  function svgBandes(bandes) {
    var W = 720, H = 56, gap = 22, out = "";
    bandes.forEach(function (b, k) {
      var y = k * (H + gap) + 4, w = W / b.d;
      for (var i = 0; i < b.d; i++) out += '<rect x="' + (i * w + 2) + '" y="' + y + '" width="' + (w - 0) + '" height="' + H + '" fill="' + (i < b.n ? coul(b.couleur, k) : "#fff") + '" stroke="#15232a" stroke-width="2.5" rx="3"/>';
      out += '<text x="' + (W + 18) + '" y="' + (y + H / 2 + 10) + '" font-size="30" font-weight="800" font-family="Nunito, Arial" fill="#15232a">' + (b.label || (b.n + "/" + b.d)) + "</text>";
    });
    var h = bandes.length * (H + gap);
    return '<div class="svg-centre"><svg viewBox="0 0 ' + (W + 130) + " " + h + '" style="width:min(90vw,100%);max-height:40vh">' + out + "</svg></div>";
  }
  function svgDroite(v) {
    var W = 760, x0 = 30, L = W - 60, y = 60, d = v.d, max = v.max || 1, n = d * max, out = "";
    out += '<line x1="' + x0 + '" y1="' + y + '" x2="' + (x0 + L) + '" y2="' + y + '" stroke="#1d2733" stroke-width="3"/>';
    for (var i = 0; i <= n; i++) {
      var x = x0 + (L * i) / n, gros = i % d === 0;
      out += '<line x1="' + x + '" y1="' + (y - (gros ? 16 : 9)) + '" x2="' + x + '" y2="' + (y + (gros ? 16 : 9)) + '" stroke="#1d2733" stroke-width="' + (gros ? 3 : 2) + '"/>';
      if (gros) out += '<text x="' + x + '" y="' + (y + 46) + '" text-anchor="middle" font-size="26" font-family="Arial">' + i / d + "</text>";
    }
    (v.points || []).forEach(function (p) {
      var x = x0 + (L * (p.n / p.d)) / max;
      out += '<circle cx="' + x + '" cy="' + y + '" r="8" fill="#c0392b"/><text x="' + x + '" y="' + (y - 24) + '" text-anchor="middle" font-size="24" fill="#c0392b" font-family="Arial">' + (p.label || p.n + "/" + p.d) + "</text>";
    });
    return '<div class="svg-centre"><svg viewBox="0 0 ' + W + ' 120" style="width:min(90vw,100%);max-height:26vh">' + out + "</svg></div>";
  }
  function svgGrille(v) {
    var c = 26, out = "";
    for (var i = 0; i < 100; i++) {
      var col = i % 10, lig = Math.floor(i / 10);
      out += '<rect x="' + (col * c + 2) + '" y="' + (lig * c + 2) + '" width="' + c + '" height="' + c + '" fill="' + (i < v.cases ? "#e67e22" : "#fff") + '" stroke="#1d2733" stroke-width="1.5"/>';
    }
    return '<div class="svg-centre"><svg viewBox="0 0 ' + (c * 10 + 4) + " " + (c * 10 + 4) + '" style="height:min(38vh,300px)">' + out + "</svg></div>";
  }
  function texteLecture(t) {
    return esc(t).replace(/\s*(\/\/|\/)\s*/g, function (m, g) { return ' <span class="gs">' + g + "</span> "; }).replace(/\n/g, "<br>");
  }
  function bloc(b) {
    switch (b.t) {
      case "p": return '<div class="p-bloc">' + esc(b.v) + "</div>";
      case "liste": return '<div class="p-bloc"><ul>' + b.v.map(function (x) { return "<li>" + esc(x) + "</li>"; }).join("") + "</ul></div>";
      case "cartes": return '<div class="p-bloc cartes-mots">' + b.v.map(function (x) { return "<span>" + esc(x) + "</span>"; }).join("") + "</div>";
      case "texte": return '<div class="p-texte">' + texteLecture(b.v) + "</div>";
      case "bandes": return bloc_svg(svgBandes(b.v));
      case "droite": return bloc_svg(svgDroite(b.v));
      case "grille": return bloc_svg(svgGrille(b.v));
      case "tableau": return '<div class="p-bloc"><table><tr>' + b.v.entetes.map(function (h) { return "<th>" + esc(h) + "</th>"; }).join("") + "</tr>" + b.v.lignes.map(function (l) { return "<tr>" + l.map(function (x) { return "<td>" + esc(x) + "</td>"; }).join("") + "</tr>"; }).join("") + "</table></div>";
      default: return "";
    }
  }
  function bloc_svg(s) { return '<div class="p-bloc">' + s + "</div>"; }

  var etat = { seance: null, i: 0, aide: false, corr: false };
  function icone(n) { return typeof ico === "function" ? ico(n) : ""; }
  function rendre(sens) {
    var s = etat.seance, d = s.diapos[etat.i], el = document.getElementById("projection");
    el.setAttribute("dir", s.dir || "ltr");
    el.setAttribute("lang", s.langue || "fr");
    el.className = "d-" + (s.discipline || "fr");
    var ar = s.dir === "rtl";
    var L = ar ? { aide: "مساعدة", corr: "التصحيح", prec: "السابق", suiv: "التالي", quit: "خروج" } : { aide: "Aide", corr: "Correction", prec: "Précédent", suiv: "Suivant", quit: "Quitter" };
    var n = s.diapos.length;
    el.innerHTML =
      '<div class="p-prog"><i style="width:' + ((etat.i + 1) / n * 100) + '%"></i></div>' +
      '<div class="p-corps' + (sens > 0 ? " va" : sens < 0 ? " vient" : " fixe") + '">' +
      '<div class="p-tete"><div class="p-num">' + (etat.i + 1) + "</div><h1>" + esc(d.titre) + "</h1></div>" +
      (d.consigne ? '<div class="p-consigne">' + icone("cible") + "<span>" + esc(d.consigne) + "</span></div>" : "") +
      (d.video ? '<div class="p-video"><video src="' + esc(d.video) + '" poster="' + esc(d.video.replace(/\.mp4$/, ".jpg")) + '" controls preload="none" playsinline></video></div>' : "") +
      (d.blocs || []).map(bloc).join("") +
      (d.aide && etat.aide ? '<div class="p-reveal p-aide">' + icone("ampoule") + "<span>" + esc(d.aide) + "</span></div>" : "") +
      (d.correction && etat.corr ? '<div class="p-reveal p-corr">' + icone("ok") + "<span>" + esc(d.correction) + "</span></div>" : "") +
      "</div>" +
      '<div class="p-barre" dir="ltr">' +
      '<span><button class="btn sec" data-p="prec">' + icone("gauche") + L.prec + '</button><button class="btn sec" data-p="suiv">' + L.suiv + icone("droite") + "</button></span>" +
      "<span>" + (etat.i + 1) + " / " + n + "</span>" +
      "<span>" + (d.aide ? '<button class="btn sec" data-p="aide">' + icone("ampoule") + (etat.aide ? "Masquer l'aide" : L.aide + " (A)") + "</button>" : "") +
      (d.correction ? '<button class="btn sec" data-p="corr">' + icone("ok") + (etat.corr ? "Masquer la correction" : L.corr + " (C)") + "</button>" : "") +
      '<button class="btn" data-p="quit">' + icone("quitter") + L.quit + " (Échap)</button></span></div>";
  }
  function aller(k) {
    var n = etat.i + k;
    if (n < 0 || n >= etat.seance.diapos.length) return;
    etat.i = n; etat.aide = false; etat.corr = false; rendre(k);
  }
  function action(a) {
    if (a === "prec") aller(-1);
    else if (a === "suiv") aller(1);
    else if (a === "aide") { etat.aide = !etat.aide; rendre(0); }
    else if (a === "corr") { etat.corr = !etat.corr; rendre(0); }
    else if (a === "quit") fermer();
  }
  function clavier(e) {
    if (document.getElementById("projection").hidden) return;
    var k = e.key;
    if (k === "ArrowRight" || k === " " || k === "PageDown") { e.preventDefault(); aller(etat.seance.dir === "rtl" && k === "ArrowRight" ? 1 : 1); }
    else if (k === "ArrowLeft" || k === "PageUp") { e.preventDefault(); aller(-1); }
    else if (k === "a" || k === "A") action("aide");
    else if (k === "c" || k === "C") action("corr");
    else if (k === "Escape") fermer();
  }
  function ouvrir(seance, depuis) {
    etat = { seance: seance, i: depuis || 0, aide: false, corr: false, retour: location.hash };
    var el = document.getElementById("projection");
    el.hidden = false; rendre(1);
    if (el.requestFullscreen) el.requestFullscreen().catch(function () {});
  }
  function fermer() {
    var el = document.getElementById("projection");
    el.hidden = true; el.innerHTML = "";
    if (document.fullscreenElement && document.exitFullscreen) document.exitFullscreen().catch(function () {});
  }
  document.addEventListener("keydown", clavier);
  document.addEventListener("click", function (e) {
    var b = e.target.closest && e.target.closest("[data-p]");
    if (b && document.getElementById("projection").contains(b)) action(b.getAttribute("data-p"));
  });
  return { ouvrir: ouvrir, fermer: fermer, bloc: bloc, texteLecture: texteLecture, esc: esc, get etat() { return etat; } };
})();
