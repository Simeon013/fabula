// Écrit dans index.html les textures dessinées par v2.js (boutons, cadres), le logo et les icônes du menu,
// pour qu'ils soient visibles dès la première image. À relancer si v2.js, le logo ou une icône change :
//   python3 -m http.server 8765 &  puis  node tools/textures.js
const { chromium } = require("playwright"), fs = require("fs"), path = require("path");
(async () => {
  const b = await chromium.launch(), p = await b.newPage();
  await p.goto("http://localhost:8765/"); await p.waitForTimeout(1500);
  const css = await p.evaluate(() => {
    const s = document.documentElement.style, v = [...s].filter(k => k.startsWith("--") && s.getPropertyValue(k).includes("data:image")).map(k => k + ":" + s.getPropertyValue(k).trim());
    const fond = (sel, c) => `${sel}{background:url(${c.toDataURL()}) center/100% 100% no-repeat;image-rendering:pixelated}`;
    return ":root{" + v.join(";") + "}\n" + [fond("#logo", document.getElementById("logo")), ...[...document.querySelectorAll("canvas[data-ic]")].map(c => fond(`canvas[data-ic="${c.dataset.ic}"]`, c))].join("\n");
  });
  await b.close();
  const f = path.join(__dirname, "..", "index.html"), bloc = `<style id="textures">\n${css}\n</style>\n`;
  let h = fs.readFileSync(f, "utf8").replace(/<style id="textures">[\s\S]*?<\/style>\n/, "");
  fs.writeFileSync(f, h.replace("</head>", () => bloc + "</head>")); console.log("textures :", bloc.length, "octets");
})();
