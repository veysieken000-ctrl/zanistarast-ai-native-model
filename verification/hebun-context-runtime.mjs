import assert from "node:assert/strict";
import {isHebunQuestion,buildHebunSystemPrompt,hebunContextVersion} from "../backend/hebun_context.js";
for(const q of ["Hebûn nedir?","Öz zamansız mı?","Her Tek Yek midir?","Varlıksı ve taş","Zelal ve Delal","Fıtrî ve iradî ahlak","İnsan ölçü mü?","What is essence?"]) assert(isHebunQuestion(q),q);
for(const q of ["Teknoloji politikası", "Özellikle bugünkü hava", "What is next?"]) assert(!isHebunQuestion(q),q);
const prompt=buildHebunSystemPrompt("Write fully in Turkish.","OLD: Tek=Öz=Yek");
assert(prompt.includes("zamansız ve değişmez"));assert(prompt.includes("Her Tek bir Yek olmak zorunda değildir"));assert(prompt.includes("gelişim imkânı ve yönelişidir"));assert(prompt.includes("Tümdengelim"));assert(prompt.includes("Tümevarım"));assert(prompt.includes("do not force a binary TRUTH/FALSE"));assert(prompt.includes("historical material does not override"));assert(prompt.includes("Write fully in Turkish."));assert.equal(hebunContextVersion,"h01-v14-r19-context-2026-12-12");
console.log("PASS: current context, routing, false positives, source precedence and premise/evidence distinction");
// Exercise the actual request handler without a network provider or server.
const {readFileSync}=await import("node:fs");
const vm=await import("node:vm");
const source=readFileSync(new URL("../backend/server.js",import.meta.url),"utf8");
const endpoint=source.slice(source.indexOf('app.post("/api/ask"'),source.indexOf('app.listen(PORT'));
let handler,providerCalls=0;
vm.runInNewContext(endpoint,{
  app:{post(path,fn){assert.equal(path,"/api/ask");handler=fn;}},
  normalizeText:value=>String(value||"").trim(),getLanguageCode:()=>"tr-TR",getLanguageRule:()=>"Write fully in Turkish.",
  buildRagContext:()=>({results:[],context:""}),isHebunQuestion,buildHebunSystemPrompt,hebunContextVersion,
  callOpenAI:async prompt=>{providerCalls++;assert(prompt.includes(hebunContextVersion));return {ok:true,answer:"Öz zamansız ve değişmezdir; bu Hebûn’un kurucu kabulüdür."};},
  isBadSystemAnswer:()=>{throw Error("Legacy repair must not receive Hebûn answers");},
  enforceTruthFormat:()=>{throw Error("Legacy binary formatter must not receive Hebûn answers");},
});
function response(){return {status(code){this.code=code;return this;},json(body){this.body=body;return this;}};}
let res=response();await handler({body:{question:"Öz nedir?"}},res);
assert.equal(providerCalls,1);assert.equal(res.body.meta.ontology_context,hebunContextVersion);assert(res.body.answer.includes("kurucu kabulüdür"));
res=response();await handler({body:{question:"Bugünkü hava nasıl?"}},res);assert.equal(providerCalls,1);assert.equal(res.body.meta.total,0);
res=response();await handler({body:{question:""}},res);assert.equal(res.code,400);
console.log("PASS: actual ask route, empty RAG, preserved premise answer, unrelated fallback and empty input");
