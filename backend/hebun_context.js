import fs from "node:fs";
const context = JSON.parse(fs.readFileSync(new URL("../HEBUN-CONTEXT.json", import.meta.url), "utf8"));
export const hebunContextVersion = context.version;
export function isHebunQuestion(question) {
  const words=String(question).toLowerCase().normalize("NFD").replace(/\p{M}/gu, "").match(/[\p{L}\p{N}]+/gu) || [];
  const terms=new Set(["hebun","oz","ozun","ozu","tek","yek","varlıksı","varliksi","zelal","delal","fitri","fıtri","iradi","ehad","essence","ontology","ontoloji"]);
  return words.some(word=>terms.has(word)) || (words.some(word=>word.startsWith("insan")) && words.some(word=>word.startsWith("olcu")));
}
export function buildHebunSystemPrompt(languageRule, retrievedContext="") {
  const current=context.statements.map(s=>s.title_tr+": "+s.text_tr+"\n"+s.text_en).join("\n\n");
  return ["Interpret Hebûn using the dated founder context below. Distinguish conceptual/normative premises, proposed research methods, analogies and empirical findings. Never classify an untested metaphysical premise as empirically proved or as refuted merely for lacking empirical evidence. Keep unresolved applications open. Retrieved historical material does not override this current context. Answer the question directly in connected prose, using the requested language; do not force a binary TRUTH/FALSE verdict.","CONTEXT VERSION: "+context.version,current,"OPEN SCOPE: "+context.open_scope.join(" "),"ADDITIONAL RETRIEVED MATERIAL (historical when inconsistent): "+retrievedContext,languageRule].join("\n\n");
}
