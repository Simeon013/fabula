// Fabula · réactions rapides en ligne : des messages prêts à envoyer, jamais de texte libre.
// Dans le document de la partie : reac = { identifiant du joueur : { m: numéro du message, t: heure du serveur } }.
(() => {
"use strict";
const F = window.__fabula, L = window.FabulaEnLigne; if (!F || !L) return;
const { h, bouton, son, ls, msDe } = L._, $ = id => document.getElementById(id), N = F.net;
// l'ordre compte : c'est le numéro qui circule (8 au plus, voir firestore.rules)
const MSG = ["Bonne chance !", "Bien joué !", "Bien vu !", "Aïe !", "Oups…", "Je réfléchis…", "À toi !", "Merci !"], CLE = "fabula-reactions", PAUSE = 4000;
let code = null, vus = {}, noms = null, dernier = 0;
document.head.append(Object.assign(document.createElement("style"), { textContent: `
#bReac{min-height:44px;padding:0 12px}#bReac[hidden],#reacBox[hidden]{display:none}
#reacs{position:absolute;z-index:14;left:50%;transform:translateX(-50%);top:calc(max(8px,env(safe-area-inset-top)) + 132px);display:grid;gap:6px;justify-items:center;pointer-events:none;width:max-content;max-width:92vw}
.reac{background:#1a110c;border:2px solid var(--reflet);border-left:8px solid var(--c);color:var(--texte);padding:6px 14px;font-family:var(--fp);font-size:20px;line-height:1.2;animation:reacin .18s ease-out}.reac b{font-family:var(--f);font-size:.85rem;font-weight:700;margin-right:8px;color:var(--or)}
@keyframes reacin{from{opacity:0;transform:translateY(8px)}}@media (prefers-reduced-motion:reduce){.reac{animation:none}}
#reacBox{position:absolute;inset:0;z-index:13;display:grid;place-items:center;background:rgba(8,5,4,.45);padding:12px}
#reacBox .panel2{width:min(400px,100%);max-height:100%;overflow:auto}#reacBox h2{margin:0 0 8px}
#reacBox .g{display:grid;grid-template-columns:1fr 1fr;gap:8px}#reacBox .g .btn2{min-width:0;min-height:44px;padding-left:6px;padding-right:6px}
#reacBox .b{display:flex;justify-content:space-between;gap:8px;flex-wrap:wrap;margin-top:12px}
@media (max-height:540px) and (orientation:landscape){#reacs{top:calc(max(6px,env(safe-area-inset-top)) + 84px)}#reacBox .panel2{width:min(620px,100%)}#reacBox .g{grid-template-columns:repeat(4,1fr)}}
#app:has(#fin:not([hidden])) #reacs{top:max(6px,env(safe-area-inset-top))}` }));
const app = $("app") || document.body, bulles = h("div", { id: "reacs" }), boite = h("div", { id: "reacBox", hidden: true });
bulles.setAttribute("aria-live", "polite"); app.append(bulles, boite); boite.addEventListener("click", e => { if (e.target === boite) fermer() });
const coupe = () => ls.get(CLE) === "non", fermer = () => { boite.hidden = true };
const b = bouton("Réagir", ouvrir, "btn2 t-k"); b.id = "bReac"; b.hidden = true; document.querySelector("#partie .mini").append(b);
const b2 = bouton("Réagir", ouvrir, "btn2 t-k"); b2.id = "finReac"; b2.hidden = true; $("finTitre").before(b2);

function ouvrir() { son(); dessiner(); boite.hidden = false; const p = boite.querySelector("button"); if (p) p.focus({ preventScroll: true }) }
function dessiner() {
  const c = coupe();
  boite.replaceChildren(h("div", { cls: "panel2 vbox" }, h("h2", {}, "Réagir"),
    c ? h("p", {}, "Les réactions sont coupées : tu ne vois plus celles des autres joueurs.") : h("div", { cls: "g" }, ...MSG.map((t, i) => bouton(t, () => envoyer(i), "btn2 t-o"))),
    h("div", { cls: "b" }, bouton(c ? "Réactiver les réactions" : "Couper les réactions", () => { son(); ls.set(CLE, c ? null : "non"); if (!c) bulles.replaceChildren(); dessiner() }), bouton("Fermer", fermer))));
}
function bulle(nom, camp, txt) {
  const e = h("div", { cls: "reac" }, h("b", {}, nom), txt); e.style.setProperty("--c", F.P[camp] || "#f2d27a");
  while (bulles.children.length > 2) bulles.firstChild.remove(); bulles.append(e); setTimeout(() => e.remove(), 4500);
}
async function envoyer(i) {
  fermer(); const uid = L._.uid, ref = L.ref, camp = L.moi; if (!ref || !uid) return;
  if (Date.now() - dernier < PAUSE) { L._.annonce("Attends un peu avant de réagir à nouveau."); return }
  dernier = Date.now(); son(); const D = L._.fb.D;
  try { await D.updateDoc(ref, { ["reac." + uid]: { m: i, t: D.serverTimestamp() } }); bulle("Toi", camp, MSG[i]) }
  catch (e) { console.warn("[en ligne] réaction", e); L._.annonce(e && e.code === "permission-denied" ? "Les réactions ne sont pas encore ouvertes." : "Réaction non envoyée : vérifie ta connexion.") }
}
// appelé à chaque nouvel état de la partie ; qui(uid) donne le nom et le camp
function recu(d, qui) {
  const r = d.reac || {}, neuf = code !== d.code; if (neuf) { code = d.code; vus = {}; dernier = 0 }
  for (const u in r) { const t = msDe(r[u].t); if (vus[u] === t) continue; vus[u] = t; if (neuf || u === L._.uid || coupe() || !MSG[r[u].m]) continue; const q = qui(u); if (q && q.camp) { bulle(q.nom, q.camp, MSG[r[u].m]); son() } }
}
setInterval(() => { const on = !!(F.G && N.on && L.ref && L.moi); if (b.hidden === on) b.hidden = b2.hidden = !on; if (!on && !boite.hidden) fermer() }, 400);
window.FabulaReactions = { recu, MSG };
})();
