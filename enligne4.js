// Fabula · parties en ligne à 3 ou 4 joueurs, chacun pour soi ou 2 contre 2.
// Un document parties4/{CODE} par partie (le code commence par 4). L'écran qui « a la main » (acteur) écrit ses actions et
// l'état complet ; les autres rejouent puis chargent l'état. Le tour de l'ordinateur est joué par l'écran du prochain joueur.
// Un joueur absent ou parti est remplacé par l'ordinateur : la partie continue. Il peut reprendre sa place en revenant.
(() => {
"use strict";
const F = window.__fabula, U = window.FabulaEnLigne && FabulaEnLigne._, Q = window.FabulaQuatre; if (!U || !Q) return;
const { h, bouton, tete, seg, son, ls, K, DUREES, ALPHA, duree, pseudo, lien, ouvrir, fermer, pret, demander, chrono, annonce, msDe, box } = U, N = F.net, COINS = F.COINS;
const REGL = "fabula-enligne4", GRACE = 30000, BONUS = 8000, IA_MS = 25000;
let reg = { format: "solo", n: 4, diff: "normal" }; try { reg = Object.assign(reg, JSON.parse(ls.get(REGL)) || {}) } catch (e) {}
let vue = "creation", msg = "", R = null, ref = null, stop = null, moi = null, seq = 0, acteur = null, envoi = false, encore = false, dernier = "", tChange = 0, tChrono = 0, file = [], traite = false, termine = false, places = null, reveil = 0, prise = false, prochaine = 0, demande = false, cache = false;
const D = () => U.fb.D, docRef = c => D().doc(U.fb.db, "parties4", c), ts = ms => D().Timestamp.fromMillis(ms);
const estJoueur = v => !!v && v !== "ordi" && v !== "vide", humains = p => COINS.filter(t => estJoueur(p[t])), siege = (p, u) => COINS.find(t => p[t] === u) || null;
const maj = () => ({ maj: D().serverTimestamp() });
const NOM = t => F.NOMA[t][0].toUpperCase() + F.NOMA[t].slice(1), nomDe = (d, t) => estJoueur(d.places[t]) ? d.noms[d.places[t]] || "Joueur" : null;

document.head.append(Object.assign(document.createElement("style"), { textContent: `
#enl .pl{display:grid;gap:6px;margin:8px 0}#enl .pl>div{display:flex;align-items:center;gap:8px;min-height:44px;padding:3px 10px;background:var(--contour);border:2px solid var(--reflet);border-left:8px solid var(--c);text-align:left}
#enl .pl b{min-width:58px}#enl .pl span{flex:1;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}#enl .pl .libre{opacity:.65}#enl .pl .btn2{min-height:36px;padding-top:0;padding-bottom:0}#enl .eqt{margin:6px 0 0;color:var(--or);text-align:left}` }));

// ---------- écrans ----------
function montrer(v, m) { vue = v; msg = m || ""; ouvrir("m4") }
function erreur(m) { ouvrir("erreur", m) }
function dessiner() {
  const c = h("div", { cls: "panel2 vbox enl-box" }), err = msg ? h("p", { cls: /^✓/.test(msg) ? "ok" : "err" }, msg) : "";
  const regler = (k, v) => { reg[k] = v; ls.set(REGL, JSON.stringify(reg)) };
  if (vue === "creation") {
    c.classList.add("duo");
    c.append(tete("En ligne à 3 ou 4", () => ouvrir("menu"), true), h("p", {}, reg.format === "equipes" ? "Bleu et blanc contre rouge et jaune. Les alliés partagent leur vue et leur Ferveur." : "Chacun pour soi : un seul gagnant."),
      h("div", { cls: "col rg" }, h("label", { cls: "l" }, "Format", seg([["solo", "Chacun pour soi"], ["equipes", "2 contre 2"]], reg.format, v => regler("format", v))),
        reg.format === "solo" ? h("label", { cls: "l" }, "Nombre de joueurs", seg([[3, "3"], [4, "4"]], reg.n, v => regler("n", v))) : "",
        h("label", { cls: "l" }, "Temps par tour", seg(DUREES.map(d => [d, d / 60 + " min"]), duree(), v => ls.set(K.duree, String(v)))),
        h("label", { cls: "l" }, "Ordinateur (places libres)", seg(Object.entries(F.DIFFS), reg.diff, v => regler("diff", v)))),
      err, h("div", { cls: "enl-bas" }, bouton("Créer la partie", choisirPuisCreer, "btn2 t-a")));
  } else if (vue === "salon" && R) {
    const d = R, uid = U.uid, hote = d.hote === uid, n = humains(d.places).length, eq = d.format === "equipes";
    const ligne = t => { const v = d.places[t], e = h("div", {}, h("b", {}, NOM(t)), estJoueur(v) ? h("span", {}, nomDe(d, t) + (v === uid ? " (toi)" : v === d.hote ? " · hôte" : "")) : h("span", { cls: "libre" }, "Libre"),
      v == null ? bouton("Prendre", () => changerPlace(t), "btn2 t-o") : ""); e.style.setProperty("--c", F.P[t]); return e };
    const liste = L => h("div", { cls: "pl" }, ...L.filter(t => d.places[t] !== "vide").map(ligne));
    c.append(h("h2", {}, eq ? "Salon · 2 contre 2" : "Salon · chacun pour soi"), h("div", { cls: "code" }, d.code), h("div", { cls: "col" }, bouton(navigator.share ? "Partager le lien" : "Copier le lien", partager, "btn2 t-o")),
      ...(eq ? [h("p", { cls: "eqt" }, "Équipe 1"), liste(["af", "bl"]), h("p", { cls: "eqt" }, "Équipe 2"), liste(["ak", "jn"])] : [liste(COINS)]),
      h("p", { cls: "mut" }, `${n} joueur${n > 1 ? "s" : ""}. ` + (hote ? n < 2 ? "Il faut au moins 2 personnes pour lancer." : "Les places libres seront jouées par l'ordinateur." : `${d.noms[d.hote] || "L'hôte"} lance la partie quand tout le monde est là.`)),
      err, h("div", { cls: "enl-bas" }, bouton(hote ? "Annuler" : "Quitter", quitterSalon), hote ? Object.assign(bouton("Lancer la partie", lancer, "btn2 t-a"), { disabled: n < 2 }) : ""));
  }
  box.replaceChildren(c);
}
async function partager() {
  const url = lien(R.code), txt = "Viens jouer à Fabula à plusieurs ! Code de la partie : " + R.code;
  if (navigator.share) { try { await navigator.share({ title: "Fabula", text: txt, url }); return } catch (e) { if (e && e.name === "AbortError") return } }
  try { await Promise.race([navigator.clipboard.writeText(txt + "\n" + url), new Promise((_, n) => setTimeout(n, 1500))]); msg = "✓ Lien copié." } catch (e) { msg = "Copie impossible : " + url }
  dessiner();
}
const choisir = (titre, cb, retour) => { fermer(); F.choisir(titre, "Les 2 premières entrent en jeu, la troisième attend à ton Foyer : tu l'invoqueras avec des Offrandes.", pk => { F.show("titre"); cb(pk) }, { n: 3, bouton: "Continuer", retour: () => { F.show("titre"); retour() } }) };
const refus = e => e && e.code === "permission-denied";

// ---------- salon ----------
function choisirPuisCreer() { son(); choisir("En ligne : choisis tes 3 Légendes", creer, () => montrer("creation")) }
const salonNeuf = (code, o, t, pk) => { const uid = U.uid; return { code, v: 1, etat: "attente", format: o.format, diff: o.diff, duree: o.duree, hote: uid, joueurs: [uid], places: { af: null, ak: null, jn: null, bl: o.trois ? "vide" : null, [t]: uid }, noms: { [uid]: pseudo() }, pks: { [uid]: pk }, seq: 0, cree: D().serverTimestamp(), ...maj() } };
// revanche : mêmes réglages, chacun retrouve sa place ; le premier arrivé ouvre le salon
const pourRevanche = () => { const t = siege(R.titu || {}, U.uid) || moi; return { code: R.code, pk: (R.pks || {})[U.uid], camp: t, format: R.format, diff: R.diff, duree: R.duree, trois: R.places.bl === "vide" } };
async function revanche(p, code, pk) {
  if (!pk) return choisir("Revanche : choisis tes 3 Légendes", k => revanche(p, code, k), () => ouvrir("menu"));
  F.show("titre"); detacher(); ouvrir("connexion", "Préparation de la revanche"); if (!(await pret())) return;
  for (let i = 0; i < 3; i++) {
    try {
      const d = salonNeuf(code, p, p.camp, pk), la = await D().runTransaction(U.fb.db, async tx => { const s = await tx.get(docRef(code)); if (s.exists()) return s.data(); tx.set(docRef(code), d); return null });
      if (!la) return entrer(code, d); if (la.joueurs.includes(U.uid)) return rejoindre(code); return arriver(code, pk, p.camp);
    } catch (e) { console.warn("[en ligne 4] revanche", e); await new Promise(r => setTimeout(r, 500)) }
  }
  ouvrir("menu", "Impossible d'ouvrir la revanche. Crée une nouvelle partie.");
}
async function creer(pk) {
  ouvrir("connexion"); if (!(await pret())) return; const uid = U.uid, eq = reg.format === "equipes";
  let e2 = null;
  for (let i = 0; i < 4; i++) {
    let code = "4"; while (code.length < 6) code += ALPHA[Math.floor(Math.random() * ALPHA.length)];
    const d = salonNeuf(code, { format: reg.format, diff: reg.diff, duree: duree(), trois: !eq && reg.n === 3 }, "af", pk);
    try { await D().setDoc(docRef(code), d); entrer(code, d); return } catch (e) { e2 = e; console.warn("[en ligne 4] création", e) }
  }
  erreur(refus(e2) ? "Les parties à 3 ou 4 ne sont pas encore ouvertes en ligne (règles à publier)." : "Impossible de créer la partie. Réessaie dans un instant.");
}
function entrer(code, d) { detacher(); ref = docRef(code); R = d; ls.set(K.code, code); montrer("salon"); ecouter() }
async function rejoindre(code) {
  let d = null; try { const s = await D().getDoc(docRef(code)); d = s.exists() ? s.data() : null } catch (e) { console.warn("[en ligne 4] lecture", e); return ouvrir("menu", refus(e) ? "Les parties à 3 ou 4 ne sont pas encore ouvertes en ligne." : "Impossible de lire cette partie. Vérifie ta connexion.") }
  const fini = m => { if (ls.get(K.code) === code) ls.set(K.code, null); ouvrir("menu", m) };
  if (!d) return fini("Aucune partie avec ce code."); if (d.etat === "finie") return fini("Cette partie est terminée.");
  if (d.joueurs.includes(U.uid)) {
    if (d.etat === "en_cours" && !siege(d.places, U.uid)) { const t = siege(d.titu || {}, U.uid); try { await D().updateDoc(docRef(code), { ["places." + t]: U.uid, ...maj() }); d.places[t] = U.uid } catch (e) { console.warn("[en ligne 4] retour", e); return fini("Impossible de reprendre ta place dans cette partie.") } }
    return entrer(code, d);
  }
  if (d.etat !== "attente") return ouvrir("menu", "Cette partie a déjà commencé."); if (!COINS.some(t => d.places[t] === null)) return ouvrir("menu", "Cette partie est complète.");
  choisir(`Partie de ${d.noms[d.hote] || "un joueur"} : choisis tes 3 Légendes`, pk => { ouvrir("connexion", "Connexion à la partie " + code); arriver(code, pk) }, () => ouvrir("menu"));
}
async function arriver(code, pk, pref) {
  const uid = U.uid; let pb = "Impossible de rejoindre cette partie.";
  try {
    const d = await D().runTransaction(U.fb.db, async tx => {
      const s = await tx.get(docRef(code)), d = s.exists() ? s.data() : null; if (!d) { pb = "La partie a été annulée."; return null }
      if (d.etat !== "attente") { pb = "Cette partie a déjà commencé."; return null }
      // en équipes, le deuxième arrivé se met en face : les équipes se remplissent à égalité
      const t = pref && d.places[pref] === null ? pref : COINS.find(t => d.places[t] === null); if (!t) { pb = "Cette partie est complète."; return null }
      const u = { places: { ...d.places, [t]: uid }, joueurs: [...d.joueurs, uid], noms: { ...d.noms, [uid]: pseudo() }, pks: { ...d.pks, [uid]: pk } }; tx.update(docRef(code), { ...u, ...maj() }); return { ...d, ...u };
    });
    if (d) return entrer(code, d);
  } catch (e) { console.warn("[en ligne 4] rejoindre", e) }
  ouvrir("menu", pb);
}
async function changerPlace(t) {
  son(); const uid = U.uid;
  try { await D().runTransaction(U.fb.db, async tx => { const d = (await tx.get(ref)).data(), a = siege(d.places, uid); if (d.etat !== "attente" || d.places[t] !== null || !a) return; tx.update(ref, { places: { ...d.places, [a]: null, [t]: uid }, ...maj() }) }) }
  catch (e) { console.warn("[en ligne 4] place", e) }
}
async function quitterSalon() {
  son(); const d = R, r = ref, uid = U.uid; detacher(); ls.set(K.code, null); ouvrir("menu"); if (!d || !r) return;
  try {
    if (d.hote === uid) await D().deleteDoc(r);
    else await D().runTransaction(U.fb.db, async tx => { const s = await tx.get(r); if (!s.exists()) return; const x = s.data(), a = siege(x.places, uid); if (x.etat !== "attente") return;
      const noms = { ...x.noms }, pks = { ...x.pks }; delete noms[uid]; delete pks[uid]; tx.update(r, { places: a ? { ...x.places, [a]: null } : x.places, joueurs: x.joueurs.filter(u => u !== uid), noms, pks, ...maj() }) });
  } catch (e) { console.warn("[en ligne 4] quitter", e) }
}
async function lancer() {
  son(); try {
    await D().runTransaction(U.fb.db, async tx => {
      const d = (await tx.get(ref)).data(); if (d.etat !== "attente" || humains(d.places).length < 2) return;
      const pl = {}; for (const t of COINS) pl[t] = d.places[t] === null ? "ordi" : d.places[t];
      const camps = COINS.filter(t => pl[t] !== "vide"), hum = humains(pl), eq = d.format === "equipes" ? Object.fromEntries(camps.map(t => [t, Q.EQ[t]])) : null, pk = {};
      for (const t of hum) pk[t] = d.pks[pl[t]]; Q.completer(pk, camps);
      const ordre = Q.ordre(camps, eq), cur = ordre[0], ia = !hum.includes(cur);
      const noms = {}; for (const t of hum) noms[t] = d.noms[pl[t]] || "Joueur";
      tx.update(ref, { etat: "en_cours", places: pl, titu: pl, opts: { seed: Math.floor(Math.random() * 99999), camps, eq, pk, ordre, noms, diff: d.diff }, cur, acteur: pl[ia ? ordre.find(t => hum.includes(t)) : cur],
        limite: ia ? null : ts(Date.now() + d.duree * 1000 + BONUS), releve: ts(Date.now() + (ia ? IA_MS : d.duree * 1000 + BONUS + GRACE)), ...maj() });
    });
  } catch (e) { console.warn("[en ligne 4] lancement", e); msg = "Impossible de lancer la partie. Réessaie."; dessiner() }
}

// ---------- déroulement ----------
function detacher() { if (stop) { stop(); stop = null } ref = R = moi = acteur = places = null; file = []; traite = termine = envoi = encore = prise = demande = false; seq = 0; dernier = ""; clearTimeout(tChange); clearInterval(tChrono); chrono(null) }
function ecouter() {
  if (stop) stop(); const r = ref;
  stop = D().onSnapshot(r, s => {
    if (r !== ref) return;
    if (!s.exists() && s.metadata.fromCache) return;
    if (!s.exists()) { if (!moi) { detacher(); ls.set(K.code, null); ouvrir("menu", "L'hôte a annulé la partie.") } return }
    if (!s.metadata.hasPendingWrites) recu(s.data());
  }, e => console.warn("[en ligne 4] écoute", e));
}
function recu(d) {
  if (R && d.seq < seq) return; R = d;
  if (window.FabulaReactions) FabulaReactions.recu(d, u => ({ camp: siege(d.places, u) || siege(d.titu, u), nom: d.noms[u] || "Joueur" }));
  if (d.etat === "attente") { if (U.ecran === "m4" && !box.hidden) dessiner(); return }
  if (!moi) { demarrer(d); return }
  majPlaces(d);
  if (d.seq > seq) { seq = d.seq; acteur = d.acteur; if (d.par !== U.uid) { file.push({ acts: d.acts || [], snap: d.snap }); suivant(); return } }
  else acteur = d.acteur;
  if (d.etat === "finie" && !termine && !traite && F.G && !F.G.over && d.snap && d.raison) fin();
  verifier();
}
function demarrer(d) {
  const uid = U.uid; if (d.etat === "finie") { detacher(); ls.set(K.code, null); return ouvrir("menu", "Cette partie est terminée.") }
  moi = siege(d.places, uid) || siege(d.titu, uid); fermer(); termine = false; seq = d.seq; acteur = d.acteur; places = d.places; const o = d.opts;
  F.lancer([], { online: true, moi, code: d.code, seed: o.seed, noms: o.noms, diff: o.diff, multi: { camps: o.camps, hum: humains(d.places), pk: o.pk, eq: o.eq, ordre: o.ordre } });
  if (d.snap) N.charger(d.snap); appliquerHum(); dernier = d.snap ? safe() : ""; if (!d.seq) dernier = safe();
  annonce(d.seq ? "Tu es de retour dans la partie." : `La partie commence : ${o.ordre[0] === moi ? "le cauri t'a choisi, à toi de jouer" : (o.noms[o.ordre[0]] || "l'ordinateur") + " (" + F.NOMA[o.ordre[0]] + ") joue en premier"}.`);
  clearInterval(tChrono); tChrono = setInterval(tic, 500); reveil = Date.now(); tic(); verifier();
}
const safe = () => { try { return F.G ? N.etat() : "" } catch (e) { return "" } };
function appliquerHum() { if (places) N.humains(humains(places)) }
// quelqu'un est parti, ou revenu
function majPlaces(d) {
  const a = places; places = d.places; if (!a) return;
  for (const t of COINS) if (a[t] !== places[t]) {
    const n = t === moi ? null : d.opts.noms[t];
    if (places[t] === "ordi") { if (n) annonce(`${n} n'est plus là : l'ordinateur joue ${F.NOMA[t]} à sa place.`); else if (t === moi && !termine) proposerRetour() }
    else if (n) annonce(`${n} est de retour.`);
  }
  if (!traite) { appliquerHum(); if (F.G && !F.G.over) F.updatePanel() }
}
async function proposerRetour() {
  if (demande) return; demande = true; const r = ref, ok = await demander("Tu n'as pas joué à temps : l'ordinateur a pris ta place. La reprendre ?"); demande = false; if (r !== ref || termine) return;
  if (ok) try { await D().updateDoc(r, { ["places." + moi]: U.uid, ...maj() }) } catch (e) { console.warn("[en ligne 4] retour", e) }
}
async function suivant() {
  if (traite) return; traite = true; const r = ref;
  while (file.length) { const m = file.shift(); try { await N.rejouer(m.acts); if (r !== ref) return; if (m.snap) N.charger(m.snap) } catch (e) { console.warn("[en ligne 4] réception", e) } appliquerHum(); dernier = safe(); if (F.G && F.G.over) fin() }
  traite = false; if (F.G && !F.G.over) F.updatePanel(); verifier();
}
function fin() { termine = true; ls.set(K.code, null) }
// à moi de faire jouer l'ordinateur ?
function verifier() { const G = F.G; if (!G || G.over || termine || traite || !moi || acteur !== U.uid || G.hum.includes(G.cur) || N.ia) return; N.piloter() }

// ---------- envoi ----------
function change(vite) { if (!ref || !moi) return; if (vite) { envoyer(); return } clearTimeout(tChange); tChange = setTimeout(envoyer, 150) }
async function envoyer() {
  if (!ref || !moi || !F.G || termine || acteur !== U.uid) return;
  if (envoi) { encore = true; return } if (N.busy || traite) { change(); return }
  const snap = N.etat(), acts = N.file(); if (snap === dernier && !acts.length) return;
  const G = F.G, r = ref, uid = U.uid, now = Date.now(), aMoi = N.ia || G.cur === moi, suite = aMoi ? uid : estJoueur(places[G.cur]) ? places[G.cur] : places[N.conducteur(G.cur)] || uid;
  const d = { seq: seq + 1, snap, acts, cur: G.cur, acteur: suite, par: uid, tour: G.turn, ...maj() };
  if (N.ia || !estJoueur(places[G.cur])) { d.limite = null; d.releve = ts(now + IA_MS) }
  else if (G.cur !== R.cur || suite !== R.acteur || !R.limite) { d.limite = ts(now + R.duree * 1000 + BONUS); d.releve = ts(now + R.duree * 1000 + BONUS + GRACE) }
  if (G.over) { d.etat = "finie"; d.gagnant = G.over.win || "egal"; d.raison = null }
  envoi = true;
  try { await D().updateDoc(r, d); if (r === ref) { seq = Math.max(seq, d.seq); acteur = d.acteur; dernier = snap; Object.assign(R, d); if (G.over) fin() } }
  catch (e) { console.warn("[en ligne 4] envoi", e); if (r === ref) { if (refus(e)) await recaler(); else { N.remettre(acts); setTimeout(change, 1500) } } }
  envoi = false; if (encore) { encore = false; change() }
}
// un autre a pris la main entre-temps : on repart de l'état du serveur
async function recaler() {
  try { const r = ref, s = await D().getDocFromServer(r); if (r !== ref || !s.exists()) return; const d = s.data(); seq = d.seq; acteur = d.acteur; R = d; majPlaces(d);
    if (d.snap) { traite = true; N.charger(d.snap); appliquerHum(); dernier = safe(); traite = false } if (F.G && F.G.over) fin(); verifier() } catch (e) { traite = false; console.warn("[en ligne 4] recalage", e) }
}

// ---------- temps, absents ----------
function tic() {
  const G = F.G; if (!G || !N.on || !R || !moi || G.over || termine) { chrono(null); return }
  const lim = msDe(R.limite), reste = lim - Date.now(), mon = acteur === U.uid && G.cur === moi, s = Math.max(0, Math.ceil(reste / 1000));
  chrono(lim ? Math.floor(s / 60) + ":" + String(s % 60).padStart(2, "0") : null, mon && s <= 20);
  if (Date.now() - reveil < 4000) return;
  if (mon && lim && reste <= 0 && !N.busy && !traite && G.hum.includes(moi)) { if (N.finTour(true) === "absent") laisser() }
  if (acteur !== U.uid && !traite && !cache && !prise && places[moi] === U.uid && Date.now() > msDe(R.releve) + 1500 && Date.now() > prochaine) prendreMain();
}
async function prendreMain() {
  prise = true; prochaine = Date.now() + 5000 + Math.random() * 3000; const r = ref, uid = U.uid;
  try {
    const d = await D().runTransaction(U.fb.db, async tx => {
      const d = (await tx.get(r)).data(); if (d.etat !== "en_cours" || d.acteur === uid || Date.now() < msDe(d.releve) + 1000) return null;
      const u = { acteur: uid, seq: d.seq + 1, par: uid, acts: [], limite: null, releve: ts(Date.now() + IA_MS), ...maj() }; if (d.places[d.cur] === d.acteur) u.places = { ...d.places, [d.cur]: "ordi" }; tx.update(r, u); return true;
    });
    if (d && r === ref) await recaler();
  } catch (e) { console.warn("[en ligne 4] relève", e) }
  prise = false;
}
// laisser sa place à l'ordinateur ; si on a la main, on la passe au joueur suivant
async function laisser() {
  const r = ref, uid = U.uid, camp = moi; if (!r || !camp) return;
  try {
    await D().runTransaction(U.fb.db, async tx => {
      const d = (await tx.get(r)).data(); if (d.etat !== "en_cours") return; const pl = { ...d.places }; if (pl[camp] === uid) pl[camp] = "ordi"; const autres = humains(pl);
      if (!autres.length) { if (d.acteur === uid) tx.update(r, { seq: d.seq + 1, par: uid, acts: [], etat: "finie", gagnant: null, raison: "abandon", ...maj() }); return }
      if (d.acteur !== uid) { tx.update(r, { places: pl, ...maj() }); return }
      const o = d.opts.ordre, i = o.indexOf(d.cur), t = estJoueur(pl[d.cur]) ? d.cur : [...o.slice(i + 1), ...o.slice(0, i)].find(t => estJoueur(pl[t]));
      tx.update(r, { places: pl, acteur: pl[t], seq: d.seq + 1, par: uid, acts: [], limite: null, releve: ts(Date.now() + IA_MS), ...maj() });
    });
    if (r === ref) await recaler();
  } catch (e) { console.warn("[en ligne 4] laisser", e) }
}
async function abandon() {
  if (!termine && !(await demander("Quitter la partie en ligne ? L'ordinateur jouera à ta place."))) { document.getElementById("menu").hidden = false; return }
  if (!termine) { termine = true; await laisser() } ls.set(K.code, null); detacher(); N.quitter();
}
async function resynchro() { if (!ref || !moi) return; reveil = Date.now(); const r = ref; try { const s = await D().getDocFromServer(r); if (r === ref && s.exists()) recu(s.data()) } catch (e) { console.warn("[en ligne 4] resynchro", e) } reveil = Date.now() }
document.addEventListener("visibilitychange", () => { cache = document.hidden; if (!cache) resynchro() }); addEventListener("online", resynchro);

window.FabulaEnLigne4 = { get ref() { return ref }, pourRevanche, revanche, creation: () => montrer("creation"), dessiner, rejoindre, change, abandon, detacher, get main() { return acteur === U.uid && !!places && places[moi] === U.uid }, get actif() { return !!ref }, get code() { return R && R.code }, get moi() { return moi }, _: { laisser, prendreMain, get R() { return R }, get acteur() { return acteur }, get seq() { return seq } } };
})();
