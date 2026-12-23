// Fabula · compte joueur (facultatif) et sauvegarde en ligne, avec Firebase.
// Le jeu marche entièrement sans ce fichier : il ne fait que copier les sauvegardes locales
// (localStorage) dans le cloud, et les récupérer sur un autre appareil.
// La configuration ci-dessous n'est pas secrète : elle identifie le projet, les règles
// de sécurité Firestore protègent les données (chacun ne lit et n'écrit que sa sauvegarde).
const CONFIG = {
  apiKey: "AIzaSyBiO5jMk8vIb408OFm_ZoSf_kXUrUIW_yo",
  authDomain: "fabula-f59ea.firebaseapp.com",
  projectId: "fabula-f59ea",
  storageBucket: "fabula-f59ea.firebasestorage.app",
  messagingSenderId: "126484158650",
  appId: "1:126484158650:web:20f581fc6fd82378c84a83"
};
const V = "13.4.0", CDN = `https://www.gstatic.com/firebasejs/${V}/`;
const K = { fin: "fabula-partie-fin", partie: "fabula-partie", campagne: "fabula-campagne", diff: "fabula-diff", lien: "fabula-email-lien" };

const ls = {
  get: k => { try { return localStorage.getItem(k) } catch (e) { return null } },
  set: (k, v) => { try { v == null ? localStorage.removeItem(k) : localStorage.setItem(k, v) } catch (e) {} }
};
const $ = id => document.getElementById(id);
let A = null, D = null, auth = null, db = null, user = null, etat = "chargement", msg = "", timer = null, enCours = false;
let pret; const pretP = new Promise(r => pret = r);

// ---------- interface ----------
const css = `
#cpt{position:fixed;inset:0;z-index:60;display:flex;align-items:center;justify-content:center;background:rgba(10,6,4,.72);padding:16px}
#cpt[hidden]{display:none}
#cpt .cbox{background:#2a1c14;border:2px solid #c98a3c;border-radius:10px;max-width:420px;width:100%;max-height:calc(100vh - 32px);overflow:auto;padding:18px 18px 14px;color:#f3e6cf;font-size:15px;line-height:1.45;box-shadow:0 10px 40px rgba(0,0,0,.6)}
#cpt h2{margin:0 0 8px;font-size:20px;color:#ffcf7a}
#cpt p{margin:6px 0}
#cpt .mut{opacity:.78;font-size:13px}
#cpt .err{color:#ff9d8a;font-size:14px}
#cpt .ok{color:#a8e39a;font-size:14px}
#cpt .col{display:flex;flex-direction:column;gap:8px;margin:12px 0}
#cpt input{font:inherit;padding:9px 10px;border-radius:6px;border:1px solid #8a6a48;background:#1a110c;color:#f3e6cf;width:100%;box-sizing:border-box}
#cpt .sep{display:flex;align-items:center;gap:8px;opacity:.7;font-size:13px}#cpt .sep:before,#cpt .sep:after{content:"";flex:1;border-top:1px solid #6b5038}
#cpt a{color:#ffcf7a}
#cpt .btn2{width:100%;min-width:0}
#cpt .cbas .btn2{width:auto;padding-left:22px;padding-right:22px}
#cpt .cbas{display:flex;justify-content:space-between;align-items:center;gap:8px;margin-top:10px;flex-wrap:wrap}
#cpt .lien{background:none;border:0;color:#ffcf7a;text-decoration:underline;font:inherit;font-size:14px;cursor:pointer;padding:4px 0}
#cpt .danger{color:#ff9d8a}`;
document.head.append(Object.assign(document.createElement("style"), { textContent: css }));
const box = Object.assign(document.createElement("div"), { id: "cpt", hidden: true });
box.addEventListener("click", e => { if (e.target === box) fermer() });
document.body.append(box);

function h(tag, props, ...kids) {
  const e = document.createElement(tag);
  for (const [k, v] of Object.entries(props || {})) { if (k === "on") for (const [ev, f] of Object.entries(v)) e.addEventListener(ev, f); else if (k === "cls") e.className = v; else e[k] = v }
  for (const c of kids) if (c != null) e.append(c);
  return e;
}
const bouton = (txt, f, cls = "btn2 t-k") => h("button", { type: "button", cls, on: { click: f } }, txt);
const nomDe = u => (u.displayName || u.email || "joueur").split(/[ @]/)[0];

function majBouton() {
  const txt = etat === "indispo" ? "Compte : hors ligne" : user ? "Compte : " + nomDe(user) + " ✓" : "Compte : se connecter";
  const b = $("bCompte"); if (b) b.textContent = txt;
  const ic = $("bCompteIco"); if (ic) { ic.classList.toggle("on", !!user); ic.title = ic.ariaLabel = txt; ic.setAttribute("aria-label", txt); const t = ic.querySelector(".cpt-txt"); if (t) t.textContent = user ? "Connecté" : "Compte" }
  window.dispatchEvent(new Event("fabula-compte"));
}
function ouvrir() { box.hidden = false; dessiner() }
function fermer() { box.hidden = true; msg = "" }

function dessiner() {
  if (box.hidden) return;
  const c = h("div", { cls: "cbox" }); const add = c.append.bind(c); c.append = (...k) => add(...k.filter(x => x != null));
  const message = msg ? h("p", { cls: /^✓/.test(msg) ? "ok" : "err" }, msg) : null;
  if (etat === "indispo") {
    c.append(h("h2", {}, "Compte"), h("p", {}, "Le service de compte ne répond pas (pas de connexion Internet ?). Tu peux jouer normalement : ta progression reste sur cet appareil."));
  } else if (etat === "chargement") {
    c.append(h("h2", {}, "Compte"), h("p", {}, "Chargement…"));
  } else if (!user) {
    const mail = h("input", { type: "email", placeholder: "ton@email.fr", autocomplete: "email", value: ls.get(K.lien) || "" });
    c.append(h("h2", {}, "Compte (facultatif)"),
      h("p", {}, "Un compte garde ta progression en ligne : tes sagas et ta partie en cours te suivent sur ton téléphone et ton ordinateur. Sans compte, tout reste sur cet appareil."),
      h("div", { cls: "col" },
        bouton("Continuer avec Google", connexionGoogle, "btn2 t-a"),
        h("div", { cls: "sep" }, "ou par e-mail, sans mot de passe"),
        mail,
        bouton("Recevoir un lien de connexion", () => envoyerLien(mail.value.trim()), "btn2 t-o")),
      message,
      h("p", { cls: "mut" }, "On ne garde que ton e-mail (et ton nom si tu passes par Google) et ta sauvegarde. Pas de pub, pas de suivi. ", h("a", { href: "confidentialite.html", target: "_blank", rel: "noopener" }, "Confidentialité")));
  } else {
    c.append(h("h2", {}, "Compte"),
      h("p", {}, "Connecté : ", h("b", {}, user.email || nomDe(user))),
      h("p", { cls: "mut" }, "Ta progression est enregistrée en ligne automatiquement."),
      message,
      h("div", { cls: "col" },
        bouton("Synchroniser maintenant", async () => { await synchro(true); dessiner() }, "btn2 t-o"),
        bouton("Se déconnecter", async () => { await A.signOut(auth); msg = "" }, "btn2 t-k")),
      h("div", { cls: "cbas" },
        h("a", { href: "confidentialite.html", target: "_blank", rel: "noopener" }, "Confidentialité"),
        h("button", { type: "button", cls: "lien danger", on: { click: supprimer } }, "Supprimer mon compte")));
  }
  { const t = c.querySelector("h2"), x = h("div", { cls: "tete" }); t.replaceWith(x); x.append(t, Object.assign(bouton("×", fermer, "ret fx"), { ariaLabel: "Fermer" })) }
  box.replaceChildren(c);
}

const ERR = {
  "auth/popup-closed-by-user": "Connexion annulée.",
  "auth/cancelled-popup-request": "Connexion annulée.",
  "auth/popup-blocked": "La fenêtre de connexion a été bloquée par le navigateur. Autorise les fenêtres pour ce site, puis réessaie.",
  "auth/invalid-email": "Cette adresse e-mail n'est pas valide.",
  "auth/network-request-failed": "Pas de connexion Internet.",
  "auth/too-many-requests": "Trop d'essais. Attends un peu avant de recommencer.",
  "auth/invalid-action-code": "Ce lien n'est plus valable (déjà utilisé ou trop ancien). Demande un nouveau lien.",
  "auth/expired-action-code": "Ce lien a expiré. Demande un nouveau lien.",
  "auth/unauthorized-domain": "Ce site n'est pas autorisé dans Firebase (domaines autorisés).",
  "auth/operation-not-allowed": "Ce mode de connexion n'est pas activé dans Firebase.",
  "auth/configuration-not-found": "Les comptes ne sont pas encore ouverts. Réessaie un peu plus tard.",
  "auth/requires-recent-login": "Par sécurité, reconnecte-toi puis recommence la suppression."
};
const erreur = e => { console.warn("[compte]", e); msg = ERR[e && e.code] || "Une erreur est survenue (" + ((e && e.code) || "inconnue") + ")."; dessiner() };

async function connexionGoogle() {
  msg = ""; try { await A.signInWithPopup(auth, new A.GoogleAuthProvider()) } catch (e) { erreur(e) }
}
async function envoyerLien(email) {
  if (!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(email)) { msg = "Entre une adresse e-mail valide."; return dessiner() }
  try {
    await A.sendSignInLinkToEmail(auth, email, { url: location.origin + location.pathname, handleCodeInApp: true });
    ls.set(K.lien, email);
    msg = "✓ Lien envoyé à " + email + ". Ouvre l'e-mail sur cet appareil et touche le lien (pense à regarder dans les indésirables).";
    dessiner();
  } catch (e) { erreur(e) }
}
async function supprimer() {
  if (!confirm("Supprimer ton compte et ta sauvegarde en ligne ? Ta progression reste sur cet appareil.")) return;
  try {
    await D.deleteDoc(D.doc(db, "joueurs", user.uid));
    await A.deleteUser(user);
    msg = "✓ Compte et données en ligne supprimés.";
  } catch (e) { erreur(e) }
  dessiner();
}

// ---------- synchronisation ----------
function local() {
  // Une partie terminée laisse une marque datée, pour qu'un autre appareil sache qu'elle est finie.
  const fin = +ls.get(K.fin) || 0;
  return { partie: ls.get(K.partie) || (fin ? JSON.stringify({ fin, date: fin }) : null), campagne: ls.get(K.campagne), diff: ls.get(K.diff) };
}
const parse = s => { try { return JSON.parse(s) } catch (e) { return null } };
const dateDe = s => { const d = parse(s); return d && d.date || 0 };

function fusion(L, C) {
  // Sagas : on garde le meilleur nombre d'étoiles de chaque mission.
  const a = parse(L.campagne) || {}, b = parse(C.campagne) || {}, m = Object.assign({}, b, a);
  for (const k in b) if (typeof b[k] === "number" && typeof a[k] === "number") m[k] = Math.max(a[k], b[k]);
  // Partie en cours : la plus récente gagne (une partie terminée efface la sauvegarde).
  let partie = L.partie;
  if (C.majPartie != null && (C.majPartie > dateDe(L.partie) + 1000)) partie = C.partie || null;
  if (!L.partie && C.partie) partie = C.partie;
  return { campagne: Object.keys(m).length ? JSON.stringify(m) : null, partie, diff: L.diff || C.diff || null };
}

async function synchro(manuel) {
  if (!user || enCours) return; enCours = true;
  try {
    const ref = D.doc(db, "joueurs", user.uid), snap = await D.getDoc(ref), C = snap.exists() ? snap.data() : {};
    const cloud = { partie: C.partie || null, campagne: C.campagne || null, diff: C.diff || null, majPartie: C.partie ? dateDe(C.partie) : null };
    const f = fusion(local(), cloud);
    const pf = parse(f.partie); if (pf && pf.fin) { ls.set(K.partie, null); ls.set(K.fin, String(pf.fin)) } else ls.set(K.partie, f.partie); ls.set(K.campagne, f.campagne); if (f.diff) ls.set(K.diff, f.diff);
    await D.setDoc(ref, { partie: f.partie, campagne: f.campagne, diff: f.diff, maj: Date.now() });
    window.dispatchEvent(new Event("fabula-synchro"));
    if (manuel) msg = "✓ Progression synchronisée.";
  } catch (e) { if (manuel) erreur(e); else console.warn("[compte] synchro", e) }
  enCours = false;
}
async function envoyer() {
  clearTimeout(timer); timer = null;
  if (!user) return;
  const L = local();
  try { await D.setDoc(D.doc(db, "joueurs", user.uid), { partie: L.partie, campagne: L.campagne, diff: L.diff, maj: Date.now() }) }
  catch (e) { console.warn("[compte] envoi", e) }
}
// Appelé par le jeu après chaque sauvegarde locale.
function change() { if (!user) return; clearTimeout(timer); timer = setTimeout(envoyer, 2500) }
document.addEventListener("visibilitychange", () => { if (document.hidden && timer) envoyer() });

// Pour le jeu en ligne (enligne.js) : Firebase prêt, et un identifiant même sans compte (connexion invité).
async function firebase() { await pretP; if (etat === "indispo") throw new Error("indispo"); return { A, D, auth, db } }
async function uid() { await firebase(); await auth.authStateReady(); if (!auth.currentUser) await A.signInAnonymously(auth); return auth.currentUser.uid }
window.FabulaCompte = { change, ouvrir, get user() { return user }, firebase, uid, nom: () => user ? nomDe(user) : null };
for (const id of ["bCompte", "bCompteIco"]) { const b0 = $(id); if (b0) b0.addEventListener("click", ouvrir) }
majBouton();

// ---------- démarrage ----------
(async () => {
  try {
    const [F, AA, DD] = await Promise.all([import(CDN + "firebase-app.js"), import(CDN + "firebase-auth.js"), import(CDN + "firebase-firestore.js")]);
    A = AA; D = DD;
    const app = F.initializeApp(CONFIG);
    auth = A.getAuth(app); auth.languageCode = "fr";
    db = D.getFirestore(app);
    // tests en local avec les émulateurs Firebase
    if (location.hostname === "localhost" && ls.get("fabula-emu") === "1") { A.connectAuthEmulator(auth, "http://localhost:9099", { disableWarnings: true }); D.connectFirestoreEmulator(db, "localhost", 8085) }
  } catch (e) { console.warn("[compte] indisponible", e); etat = "indispo"; majBouton(); dessiner(); pret(); return }
  pret();

  // Retour depuis le lien reçu par e-mail.
  if (A.isSignInWithEmailLink(auth, location.href)) {
    let email = ls.get(K.lien);
    if (!email) email = prompt("Pour finir la connexion, entre l'adresse e-mail qui a reçu le lien :");
    history.replaceState(null, "", location.pathname);
    if (email) {
      try { await A.signInWithEmailLink(auth, email, location.href); ls.set(K.lien, null); msg = "✓ Connecté !"; box.hidden = false }
      catch (e) { box.hidden = false; erreur(e) }
    }
  }
  A.onAuthStateChanged(auth, async u => {
    user = u && !u.isAnonymous ? u : null; etat = "pret"; majBouton(); dessiner();
    if (user) { await synchro(false); dessiner() }
  });
})();
