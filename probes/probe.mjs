import fs from "node:fs"; import qs from "node:querystring";
const cases = JSON.parse(fs.readFileSync(process.argv[2], "utf8")); const K = "SAMLResponse";
const run = fn => Object.fromEntries(cases.map(c => { let v; try { v = fn(c.q); } catch (e) { v = "ERROR: " + e.name; } return [c.id, v ?? null]; }));
const j = v => Array.isArray(v) ? v.join(",") : v;
console.log(JSON.stringify({
  "node URLSearchParams.get": run(q => new URLSearchParams(q).get(K)),
  "node Object.fromEntries(URLSearchParams)": run(q => Object.fromEntries(new URLSearchParams(q))[K]),
  "node querystring.parse": run(q => j(qs.parse(q)[K])),
}));
