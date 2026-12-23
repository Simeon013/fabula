// Fabula · parties en ligne entre deux joueurs (Firebase Firestore).
// Une partie = un document parties/{CODE}. Le joueur dont c'est le tour y écrit ses actions
// et l'état complet de la partie après chacune ; l'autre écran rejoue les actions puis charge l'état.
// Chaque tour a un temps limite : temps écoulé = fin du tour automatique ; deux fois de suite = défaite.
// Un joueur absent (écran fermé) perd quand son temps est dépassé de 30 secondes.
(() => {
"use strict";
const F = window.__fabula; if (!F || !F.net) return;
const N = F.net, $ = id => document.getElementById(id);
const K = { code: "fabula-enligne", nom: "fabula-pseudo", taille: "fabula-enligne-taille", duree: "fabula-enligne-duree" };
const ls = { get: k => { try { return localStorage.getItem(k) } catch (e) { return null } }, set: (k, v) => { try { v == null ? localStorage.removeItem(k) : localStorage.setItem(k, v) } catch (e) {} } };
const ALPHA = "ABCDEFGHJKMNPQRSTUVWXYZ23456789", DUREES = [60, 120, 180], TAILLES = [["petite", "Petite"], ["moyenne", "Moyenne"], ["grande", "Grande"]];
const GRACE = 30000, BONUS_TEMPS = 8000;
let fb = null, uid = null, ref = null, stop = null, R = null, moi = null, seq = 0, roomCur = null, envoi = false, encore = false, dernier = "", tChange = 0, tChrono = 0, tRecherche = 0,
  file = [], traite = false, ecran = "menu", msg = "", attente = null, termine = false;

// ---------- interface ----------
document.head.append(Object.assign(document.createElement("style"), { textContent: `
#enl .enl-box{max-width:440px}#enl h2{margin:0 0 6px}#enl p{margin:6px 0}
#enl .col{display:flex;flex-direction:column;gap:8px;margin:10px 0}
#enl label.l{display:flex;flex-direction:column;gap:4px;font-size:.85rem;text-align:left}
#enl input{font:inherit;padding:8px 10px;border-radius:6px;border:1px solid #8a6a48;background:#1a110c;color:#f3e6cf;width:100%;box-sizing:border-box}
#enl .rang{display:flex;gap:6px;align-items:stretch}#enl .rang input{flex:1;text-transform:uppercase;letter-spacing:.2em}
#enl .seg{display:flex;gap:4px;flex-wrap:wrap}#enl .seg .btn2{flex:1;min-width:0;padding-left:6px;padding-right:6px}
#enl .seg .btn2[aria-pressed=true]{filter:brightness(1.25);outline:2px solid #f2d27a;outline-offset:-2px}
#enl .opts{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin:6px 0 4px}
#enl .code{font:700 2.1rem/1.1 'Pixelify Sans',monospace;letter-spacing:.18em;color:#f2d27a;margin:8px 0;user-select:all}
#enl .mut{opacity:.8;font-size:.85rem}#enl .err{color:#ff9d8a}#enl .ok{color:#a8e39a}
#enl .enl-bas{display:flex;justify-content:flex-end;gap:8px;flex-wrap:wrap;margin-top:8px}
#enl .sep{display:flex;align-items:center;gap:8px;opacity:.7;font-size:.8rem}#enl .sep:before,#enl .sep:after{content:"";flex:1;border-top:1px solid #6b5038}
#enl .pts:after{content:"";animation:enlpts 1.4s steps(4) infinite}@keyframes enlpts{0%{content:""}25%{content:"."}50%{content:".."}75%{content:"..."}}
#enl .col .btn2{flex-direction:column}#enl .col .btn2 small{display:block!important;font-size:.68rem;font-weight:400;opacity:.8;margin-top:2px}@media (max-width:520px){#enl .opts{grid-template-columns:1fr}}
#tour[data-chrono]:after{content:attr(data-chrono);font-family:var(--fp);font-weight:400}#tour.vite:after{color:#fff;animation:enlclig .8s steps(2) infinite}@keyframes enlclig{50%{opacity:.35}}` }));
const box = Object.assign(document.createElement("div"), { id: "enl", className: "voile", hidden: true });
(document.getElementById("app") || document.body).append(box);
function h(tag, props, ...kids) { const e = document.createElement(tag); for (const [k, v] of Object.entries(props || {})) { if (k === "on") for (const [ev, f] of Object.entries(v)) e.addEventListener(ev, f); else if (k === "cls") e.className = v; else e[k] = v } for (const c of kids) if (c != null && c !== false) e.append(c); return e }
const bouton = (txt, f, cls = "btn2 t-k", sous) => h("button", { type: "button", cls, on: { click: f } }, txt, sous ? h("small", {}, sous) : null);
const son = () => { try { window.SFX && SFX.select() } catch (e) {} };
function seg(liste, val, choisir) { return h("div", { cls: "seg" }, ...liste.map(([v, t]) => { const b = bouton(t, () => { choisir(v); son(); dessiner() }, "btn2 t-k"); b.setAttribute("aria-pressed", String(v === val)); return b })) }
const taille = () => ls.get(K.taille) || "petite", duree = () => +ls.get(K.duree) || 120;
const pseudo = () => (ls.get(K.nom) || (window.FabulaCompte && FabulaCompte.nom && FabulaCompte.nom()) || "").trim().slice(0, 16) || "Joueur";
const lien = code => location.origin + location.pathname + "?partie=" + code;

function ouvrir(e2, m) { ecran = e2 || "menu"; msg = m || ""; box.hidden = false; dessiner() }
function fermer() { box.hidden = true; msg = "" }
function dessiner() {
  if (box.hidden) return;
  if (ecran === "m4") { M4.dessiner(); return }
  const c = h("div", { cls: "panel2 vbox enl-box" }), add0 = c.append.bind(c); c.append = (...k) => add0(...k.filter(x => x != null && x !== false)); const err = msg ? h("p", { cls: /^✓/.test(msg) ? "ok" : "err" }, msg) : null;
  if (ecran === "menu") {
    const nom = h("input", { type: "text", maxLength: 16, value: ls.get(K.nom) || pseudo(), autocomplete: "nickname" }); nom.addEventListener("change", () => ls.set(K.nom, nom.value.trim() || null));
    const code = h("input", { type: "text", maxLength: 6, placeholder: "CODE", autocapitalize: "characters", spellcheck: false });
    code.addEventListener("keydown", e => { if (e.key === "Enter") rejoindreCode(code.value) });
    const enCours = ls.get(K.code);
    c.append(h("h2", {}, "Jouer en ligne"), h("p", {}, "Affronte d'autres joueurs sur leur téléphone ou leur ordinateur. Pas besoin de compte."),
      enCours ? h("div", { cls: "col" }, bouton("Reprendre la partie en ligne", () => reprendre(enCours), "btn2 t-a big", "Partie " + enCours)) : null,
      h("label", { cls: "l" }, "Ton nom", nom),
      h("div", { cls: "opts" }, h("label", { cls: "l" }, "Carte", seg(TAILLES, taille(), v => ls.set(K.taille, v))),
        h("label", { cls: "l" }, "Temps par tour", seg(DUREES.map(d => [d, d / 60 + " min"]), duree(), v => ls.set(K.duree, String(v))))),
      h("div", { cls: "col" },
        bouton("Inviter un ami", () => choisirEquipe(false), "btn2 t-a", "Un code et un lien à lui envoyer"),
        bouton("Trouver un adversaire", () => choisirEquipe(true), "btn2 t-o", "Avec un joueur qui attend"),
        window.FabulaEnLigne4 ? bouton("À 3 ou 4 joueurs", () => { son(); M4.creation() }, "btn2 t-o", "Chacun pour soi ou 2 contre 2") : null,
        h("div", { cls: "sep" }, "ou rejoindre avec un code"),
        h("div", { cls: "rang" }, code, bouton("Rejoindre", () => rejoindreCode(code.value), "btn2 t-o"))),
      err, h("div", { cls: "enl-bas" }, bouton("Retour", fermer)));
  } else if (ecran === "attente") {
    const code = R && R.code;
    c.append(h("h2", {}, "Partie créée"), h("p", {}, "Envoie ce code ou ce lien à ton adversaire. La partie commence dès qu'il arrive."),
      h("div", { cls: "code" }, code),
      h("div", { cls: "col" }, bouton(navigator.share ? "Partager le lien" : "Copier le lien", partager, "btn2 t-a")),
      h("p", { cls: "mut pts" }, "En attente de l'adversaire"), err,
      h("div", { cls: "enl-bas" }, bouton("Annuler", annulerAttente)));
  } else if (ecran === "recherche") {
    c.append(h("h2", {}, "Trouver un adversaire"), h("p", { cls: "pts" }, "Recherche d'un joueur"),
      h("p", { cls: "mut" }, "Si personne n'attend, ta partie est proposée aux prochains joueurs qui cherchent. Tu peux aussi inviter un ami avec le code " + (R ? R.code : "…") + "."), err,
      h("div", { cls: "enl-bas" }, bouton("Annuler", annulerAttente)));
  } else if (ecran === "connexion") {
    c.append(h("h2", {}, "Jouer en ligne"), h("p", { cls: "pts" }, msg || "Connexion"));
  } else if (ecran === "erreur") {
    c.append(h("h2", {}, "Jouer en ligne"), h("p", { cls: "err" }, msg), h("div", { cls: "enl-bas" }, bouton("Retour", () => ouvrir("menu"))));
  }
  box.replaceChildren(c);
}
async function partager() {
  const url = lien(R.code), txt = "Viens jouer à Fabula contre moi ! Code de la partie : " + R.code;
  if (navigator.share) { try { await navigator.share({ title: "Fabula", text: txt, url }); return } catch (e) { if (e && e.name === "AbortError") return } }
  try { await Promise.race([navigator.clipboard.writeText(txt + "\n" + url), new Promise((_, n) => setTimeout(n, 1500))]); msg = "✓ Lien copié."; }
  catch (e) { msg = "Copie impossible : " + url }
  dessiner();
}

// ---------- Firebase ----------
async function pret() {
  if (fb && uid) return true;
  if (!window.FabulaCompte || !FabulaCompte.firebase) { ouvrir("erreur", "Le service en ligne ne s'est pas chargé. Vérifie ta connexion Internet puis recharge la page."); return false }
  try { fb = await FabulaCompte.firebase(); uid = await FabulaCompte.uid(); return true }
  catch (e) { console.warn("[en ligne]", e); fb = null; ouvrir("erreur", e && e.code === "auth/operation-not-allowed" || e && e.code === "auth/admin-restricted-operation" ? "Le jeu en ligne n'est pas encore ouvert (connexion invité désactivée)." : "Impossible de se connecter au service en ligne. Vérifie ta connexion Internet."); return false }
}
const D = () => fb.D, docRef = code => D().doc(fb.db, "parties", code);
// un code qui commence par 4 est une partie à 3 ou 4 joueurs (enligne4.js)
const nouveauCode = () => { let c; do c = [...Array(6)].map(() => ALPHA[Math.floor(Math.random() * ALPHA.length)]).join(""); while (c[0] === "4"); return c };
const msDe = t => t && t.toMillis ? t.toMillis() : 0;

function choisirEquipe(public_) { son(); fermer(); N.equipe(pk => creer(pk, public_)) }

let monPk = null;
async function creer(pk, public_) {
  monPk = pk; F.show("titre"); ouvrir("connexion"); if (!(await pret())) return;
  if (public_) { msg = "Recherche d'un joueur"; dessiner(); if (await chercher()) return }
  const opts = { pk, seed: Math.floor(Math.random() * 99999), first: Math.random() < .5 ? "af" : "ak", taille: taille(), duree: duree() };
  for (let i = 0; i < 4; i++) {
    const code = nouveauCode(), d = { code, v: 1, etat: "attente", pub: public_ ? "attente" : null, hote: uid, invite: null, noms: { af: pseudo() }, opts, seq: 0, cur: opts.first, snap: null, acts: [], par: null, limite: null, gagnant: null, raison: null, cree: D().serverTimestamp(), maj: D().serverTimestamp() };
    try { await D().setDoc(docRef(code), d); R = Object.assign({}, d); ref = docRef(code); ls.set(K.code, code); ecouter(); ouvrir(public_ ? "recherche" : "attente"); if (public_) tRecherche = setInterval(rechercheCroisee, 5000); return }
    catch (e) { console.warn("[en ligne] création", e) }
  }
  ouvrir("erreur", "Impossible de créer la partie. Réessaie dans un instant.");
}
// adversaire au hasard : on rejoint la plus ancienne partie publique en attente
async function chercher(avant) {
  try {
    const q = D().query(D().collection(fb.db, "parties"), D().where("pub", "==", "attente"), D().limit(20));
    const snap = await D().getDocs(q), now = Date.now();
    const liste = snap.docs.map(d => d.data()).filter(d => d.hote !== uid && !d.invite && now - msDe(d.cree) < 15 * 60000 && (!avant || msDe(d.cree) < avant)).sort((a, b) => msDe(a.cree) - msDe(b.cree));
    for (const d of liste) if (await rejoindre(d.code, true, monPk)) return true;
  } catch (e) { console.warn("[en ligne] recherche", e) }
  return false;
}
// deux joueurs qui cherchent en même temps : le plus récent rejoint la partie du plus ancien
async function rechercheCroisee() {
  if (!R || R.etat !== "attente" || ecran !== "recherche") { clearInterval(tRecherche); return }
  const mienne = msDe(R.cree) || Date.now(), code = R.code;
  if (await chercher(mienne)) { try { await D().deleteDoc(docRef(code)) } catch (e) {} }
}
async function annulerAttente() {
  clearInterval(tRecherche); const code = R && R.code; detacher();
  if (code) { try { await D().deleteDoc(docRef(code)) } catch (e) {} if (ls.get(K.code) === code) ls.set(K.code, null) }
  ouvrir("menu");
}
async function rejoindreCode(v) {
  const code = String(v || "").toUpperCase().replace(/[^A-Z0-9]/g, "");
  if (code.length !== 6) { msg = "Le code a 6 caractères."; return dessiner() }
  ouvrir("connexion", "Connexion à la partie " + code); if (!(await pret())) return;
  if (code[0] === "4" && window.FabulaEnLigne4) return M4.rejoindre(code);
  // partie d'un autre joueur, encore libre : on choisit d'abord ses Légendes
  try {
    const s = await D().getDoc(docRef(code)), d = s.exists() ? s.data() : null;
    if (!d) return ouvrir("menu", "Aucune partie avec ce code.");
    if (d.hote !== uid && d.invite !== uid) {
      if (d.etat !== "attente" || d.invite) return ouvrir("menu", d.etat === "finie" ? "Cette partie est terminée." : "Cette partie a déjà commencé.");
      fermer(); N.equipe(pk => { F.show("titre"); ouvrir("connexion", "Connexion à la partie " + code); rejoindre(code, false, pk).then(ok => { if (!ok && ecran === "connexion") ouvrir("menu", msg || "Impossible de rejoindre cette partie.") }) }, { hote: (d.noms || {}).af || "un joueur" });
      return;
    }
  } catch (e) { console.warn("[en ligne] lecture", e) }
  if (!(await rejoindre(code, false))) { if (ecran === "connexion") ouvrir("menu", msg || "Partie introuvable.") }
}
async function rejoindre(code, silencieux, pk) {
  const ref2 = docRef(code);
  try {
    let d0 = null;
    const ok = await D().runTransaction(fb.db, async tx => {
      const s = await tx.get(ref2); if (!s.exists()) { msg = "Aucune partie avec ce code."; return false }
      const d = s.data(); d0 = d;
      if (d.hote === uid || d.invite === uid) return d.etat !== "finie" ? "moi" : (msg = "Cette partie est terminée.", false);
      if (d.etat !== "attente" || d.invite) { msg = "Cette partie a déjà commencé."; return false }
      if (!pk) { msg = "Choisis d'abord tes Légendes."; return false }
      tx.update(ref2, { invite: uid, pk2: pk, etat: "en_cours", pub: null, "noms.ak": pseudo(), limite: D().Timestamp.fromMillis(Date.now() + d.opts.duree * 1000 + BONUS_TEMPS), maj: D().serverTimestamp() });
      return "nouveau";
    });
    if (!ok) { if (!silencieux) dessiner(); return false }
    if (ok === "moi" && d0.etat === "attente") { R = d0; ref = ref2; ls.set(K.code, code); ecouter(); ouvrir(d0.pub ? "recherche" : "attente"); return true }
    clearInterval(tRecherche); detacher(); ref = ref2; ls.set(K.code, code);
    const s = await D().getDoc(ref2); R = s.data(); ecouter(); return true;
  } catch (e) { console.warn("[en ligne] rejoindre", e); if (!silencieux) msg = "Impossible de rejoindre cette partie."; return false }
}
async function reprendre(code) { ouvrir("connexion", "Retour dans la partie " + code); if (!(await pret())) return; if (code[0] === "4" && window.FabulaEnLigne4) return M4.rejoindre(code); if (!(await rejoindre(code, false))) { ls.set(K.code, null); ouvrir("menu", msg || "Cette partie n'existe plus.") } }

// ---------- déroulement ----------
function detacher() { if (stop) { stop(); stop = null } ref = null; R = null; file = []; traite = false; termine = false; moi = null; seq = 0; roomCur = null; dernier = ""; clearInterval(tChrono); chrono(null) }
function ecouter() {
  if (stop) stop();
  stop = D().onSnapshot(ref, s => {
    if (!s.exists()) { if (ecran === "attente" || ecran === "recherche") { detacher(); ouvrir("menu", "La partie a été annulée.") } return }
    // une écriture pas encore acceptée par le serveur ne compte pas (elle peut être refusée)
    if (s.metadata.hasPendingWrites) return;
    recu(s.data());
  }, e => console.warn("[en ligne] écoute", e));
}
function recu(d) {
  {
    const avant = R; R = d;
    if (d.etat === "attente") return;
    if (!moi) { demarrer(d); return }
    if (d.seq > seq && d.par !== uid) { file.push({ seq: d.seq, acts: d.acts || [], snap: d.snap }); seq = d.seq; roomCur = d.cur; suivant() }
    else if (d.seq >= seq) { seq = d.seq; roomCur = d.cur }
    if (d.etat === "finie" && d.raison && (!avant || avant.etat !== "finie")) finExterne(d);
  }
}
// retour sur la page (téléphone sorti de veille, onglet revenu) : on relit la partie sur le serveur avant de juger le temps
let reveil = 0;
async function resynchro() {
  if (!ref) return; reveil = Date.now();
  try { const s = await D().getDocFromServer(ref); if (s.exists()) recu(s.data()) } catch (e) { console.warn("[en ligne] resynchro", e) }
  reveil = Date.now();
}
let cache = false;
document.addEventListener("visibilitychange", () => { cache = document.hidden; if (!cache) resynchro() });
addEventListener("online", resynchro);
function demarrer(d) {
  clearInterval(tRecherche); fermer(); termine = false;
  moi = d.hote === uid ? "af" : "ak"; seq = d.seq; roomCur = d.cur; dernier = "";
  const o = d.opts, bonus = F.bonusSecond(o.first);
  N.demarrer(o.pk, Object.assign({ moi, seed: o.seed, first: o.first, taille: o.taille, code: d.code }, d.pk2 ? { ai: d.pk2.slice() } : {}, bonus));
  if (d.snap) N.charger(d.snap); else dernier = N.etat();
  const adv = (d.noms || {})[moi === "af" ? "ak" : "af"] || "ton adversaire";
  annonce(`Partie contre ${adv}. ` + (d.seq ? "" : d.opts.first === moi ? "Le cauri t'a choisi : tu commences." : `Le cauri a choisi ${adv} : tu reçois ${F.TXT_SECOND}.`));
  clearInterval(tChrono); tChrono = setInterval(tic, 500); tic();
  if (d.etat === "finie") finExterne(d);
}
function annonce(t) { const j = $("journal"); if (!j) return; const s = document.createElement("span"); s.className = "ok"; s.textContent = t; j.appendChild(s); setTimeout(() => s.remove(), 9000) }
async function suivant() {
  if (traite) return; traite = true;
  while (file.length) { const m = file.shift(); try { await N.rejouer(m.acts); if (m.snap) N.charger(m.snap) } catch (e) { console.warn("[en ligne] réception", e) } dernier = safeEtat(); if (F.G && F.G.over) { termine = true; ls.set(K.code, null) } }
  traite = false;
}
const safeEtat = () => { try { return F.G ? N.etat() : "" } catch (e) { return "" } };
function finExterne(d) {
  if (termine) return; termine = true; ls.set(K.code, null);
  if (!F.G || F.G.over) return;
  const adv = (d.noms || {})[moi === "af" ? "ak" : "af"] || "L'adversaire";
  const why = d.raison === "abandon" ? (d.gagnant === moi ? `${adv} a abandonné la partie.` : "Tu as abandonné la partie.") : d.raison === "absent" ? (d.gagnant === moi ? `${adv} n'a pas joué à temps : la partie est à toi.` : "Tu n'as pas joué à temps : la partie est perdue.") : "";
  if (why) N.fin(d.gagnant === "egal" ? null : d.gagnant, why);
}

// ---------- envoi de mes actions ----------
function change() { if (!ref || !moi) return; clearTimeout(tChange); tChange = setTimeout(envoyer, 150) }
async function envoyer() {
  if (!ref || !moi || !F.G || roomCur !== moi || termine) return;
  if (envoi) { encore = true; return }
  if (N.busy || traite) { change(); return }
  const snap = N.etat(), acts = N.file();
  if (snap === dernier && !acts.length) return;
  const G = F.G, d = { seq: seq + 1, snap, acts, cur: G.cur, par: uid, tour: G.turn, maj: D().serverTimestamp() };
  if (G.cur !== roomCur) d.limite = D().Timestamp.fromMillis(Date.now() + R.opts.duree * 1000 + BONUS_TEMPS);
  if (G.over) { d.etat = "finie"; d.gagnant = G.over.win || "egal"; d.raison = null }
  envoi = true;
  try { await D().updateDoc(ref, d); seq = d.seq; roomCur = d.cur; dernier = snap; if (d.limite) R.limite = d.limite; if (G.over) { termine = true; ls.set(K.code, null) } }
  catch (e) { console.warn("[en ligne] envoi", e); N.remettre(acts); setTimeout(change, 1500) }
  envoi = false; if (encore) { encore = false; change() }
}

// ---------- chrono ----------
// le temps restant s'affiche dans la bannière du tour (« Tour 3/15 · À toi · 1:34 »)
function chrono(txt, vite) {
  const t = $("tour"); if (!t) return;
  if (txt) t.dataset.chrono = " · " + txt; else delete t.dataset.chrono;
  t.classList.toggle("vite", !!vite);
}
function tic() {
  const G = F.G; if (en4()) return;
  if (!G || !N.on || !R || !moi) { chrono(null); return }
  if (G.over || termine) { chrono(null); return }
  const lim = msDe(R.limite), reste = lim - Date.now(), monTour = roomCur === moi;
  const s = Math.max(0, Math.ceil(reste / 1000)), txt = Math.floor(s / 60) + ":" + String(s % 60).padStart(2, "0");
  const adv = (R.noms || {})[moi === "af" ? "ak" : "af"] || "Adversaire";
  chrono(lim ? txt : null, monTour && s <= 20);
  if (!lim || Date.now() - reveil < 4000) return;
  if (monTour && G.cur === moi && reste <= 0 && !N.busy && !traite) N.finTour(true);
  if (!monTour && reste < -GRACE && !traite && !cache) gagnerAbsent();
}
let reclame = false;
async function gagnerAbsent() {
  if (reclame || !ref) return; reclame = true;
  try {
    // vérifier sur le serveur que l'adversaire n'a vraiment pas joué
    const s = await D().getDocFromServer(ref), d = s.data();
    if (!d || d.etat !== "en_cours" || d.cur === moi || Date.now() - msDe(d.limite) < GRACE) { if (d) recu(d); reclame = false; return }
    await D().updateDoc(ref, { etat: "finie", gagnant: moi, raison: "absent", maj: D().serverTimestamp() });
    recu(Object.assign({}, d, { etat: "finie", gagnant: moi, raison: "absent" }));
  } catch (e) { console.warn("[en ligne] absent", e); setTimeout(() => reclame = false, 10000) }
}
async function abandon() {
  const ok = await demander("Abandonner la partie en ligne ? Ton adversaire gagne.");
  if (!ok) { $("menu").hidden = false; return }
  const adv = moi === "af" ? "ak" : "af"; termine = true;
  if (ref) { try { await D().updateDoc(ref, { etat: "finie", gagnant: adv, raison: "abandon", maj: D().serverTimestamp() }) } catch (e) { console.warn("[en ligne] abandon", e) } }
  ls.set(K.code, null); detacher(); N.quitter();
}
function demander(txt) {
  const d = $("demande"); if (!d) return Promise.resolve(confirm(txt));
  return new Promise(res => { $("demT").textContent = txt; d.hidden = false; const fin = v => { d.hidden = true; $("demOui").onclick = $("demNon").onclick = null; res(v) }; $("demOui").onclick = () => fin(true); $("demNon").onclick = () => fin(false) });
}

// ---------- branchements ----------
const M4 = new Proxy({}, { get: (_, k) => (window.FabulaEnLigne4 || {})[k] }), en4 = () => !!(window.FabulaEnLigne4 && M4.actif);
window.FabulaEnLigne = { change: f => en4() ? M4.change(f) : change(), main: () => !en4() || M4.main, _: { h, bouton, seg, son, ls, K, DUREES, ALPHA, duree, pseudo, lien, box, ouvrir, fermer, pret, demander, chrono, annonce, msDe, get fb() { return fb }, get uid() { return uid }, get ecran() { return ecran } }, reprendre: c => reprendre(c), get enCours() { return ls.get(K.code) }, ouvrir: () => { if (termine || !F.G || !N.on) detacher(); if (en4() && (!F.G || !N.on)) M4.detacher(); ouvrir("menu") }, abandon: () => en4() ? M4.abandon() : abandon(), get code() { return en4() ? M4.code : R && R.code }, get moi() { return en4() ? M4.moi : moi } };
{ const grp = $("gJouer"), retour = $("bJRetour");
  if (grp && retour) { const b = h("button", { type: "button", id: "bEnLigne", cls: "btn2 t-o" }, "En ligne", h("small", {}, "À 2, 3 ou 4 joueurs")); b.addEventListener("click", () => { son(); ouvrir("menu") }); grp.insertBefore(b, retour) } }
// lien d'invitation : ?partie=CODE
{ const q = new URLSearchParams(location.search), c = q.get("partie");
  if (c) { history.replaceState(null, "", location.pathname + location.search.replace(/[?&]partie=[^&]*/, "").replace(/^&/, "?")); setTimeout(() => rejoindreCode(c), 300) } }
})();
