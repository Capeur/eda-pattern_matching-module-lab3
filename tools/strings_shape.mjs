// Same-shape check for the lab's strings module: single-layer-edge-pair-strings.js carries its English, French and
// Chinese copies in ONE file (export const STRINGS = { en: {...}, fr: {...}, zh: {...} }). This script loads the
// module and walks every pair of copies recursively: every key and sub-key present on both sides, same kinds, same
// number of arguments for the message functions (there are none here — all values are strings — but the check stays
// generic).
//   node tools/strings_shape.mjs <single-layer-edge-pair-strings.js>
// Exits 0 and prints "same shape" when STRINGS.en, STRINGS.fr and STRINGS.zh match.
import { pathToFileURL } from "node:url";
import { resolve } from "node:path";

const load = async (p) => await import(pathToFileURL(resolve(p)).href);
const M = await load(process.argv[2]);
const LANGS = ["en", "fr", "zh"];
if (!M.STRINGS || LANGS.some((l) => !M.STRINGS[l])) {
  console.error("the module must export STRINGS with en, fr and zh copies");
  process.exit(1);
}
const bad = [];
function walk(x, y, path) {
  const kx = typeof x, ky = typeof y;
  if (kx !== ky) return bad.push(`${path}: ${kx} vs ${ky}`);
  if (kx === "function") {
    if (x.length !== y.length) bad.push(`${path}: ${x.length} vs ${y.length} arguments`);
    return;
  }
  if (kx === "object" && x !== null) {
    for (const k of Object.keys(x)) k in y ? walk(x[k], y[k], `${path}.${k}`) : bad.push(`${path}.${k}: missing in the other copy`);
    for (const k of Object.keys(y)) if (!(k in x)) bad.push(`${path}.${k}: not in the other copy`);
  }
}
for (const [a, b] of [["en", "fr"], ["en", "zh"], ["fr", "zh"]]) walk(M.STRINGS[a], M.STRINGS[b], `STRINGS.${a} vs ${b}`);
console.log(bad.length ? bad.join("\n") : "same shape (en, fr, zh)");
process.exit(bad.length ? 1 : 0);
