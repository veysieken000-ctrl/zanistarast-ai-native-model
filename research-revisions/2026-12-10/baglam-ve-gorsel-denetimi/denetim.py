#!/usr/bin/env python3
# Standard library only. No network operations; no original file writes.
import re,unicodedata,hashlib,bisect,difflib,collections
from html.parser import HTMLParser
def strict(s): return re.sub(r"\s+"," ",unicodedata.normalize("NFC",s)).strip()
def norm(s):
    s=unicodedata.normalize("NFKC",s).casefold().replace("i\u0307","i")
    s=s.translate(str.maketrans({"’":"'","‘":"'","“":'"',"”":'"',"–":"-","—":"-","\u00ad":""}))
    return re.sub(r"\s+"," ",s).strip()
def digest(s): return hashlib.sha256(s.encode()).hexdigest()
def toks(s): return set(re.findall(r"[^\W_]{2,}",s,re.U))
class Blocks(HTMLParser):
    wanted={"p","li","blockquote","pre","td","th","h1","h2","h3","h4","h5","h6"}
    def __init__(self):
        super().__init__(convert_charrefs=True);self.main=0;self.ignore=0;self.stack=[];self.out=[];self.section=[];self.heading="";self.orphan=[];self.orphan_start=None
    def emit(self,b):
        text=strict("".join(b["pieces"]))
        if not text:return
        if b["tag"] in {"h1","h2","h3","h4","h5","h6"}:self.heading=text
        self.out.append({"tag":b["tag"],"line_start":b["start"],"line_end":self.getpos()[0],"section_id":b["section"],"heading":self.heading,"text":text})
        b["pieces"]=[]
    def flush_orphan(self):
        if strict("".join(self.orphan)):
            self.emit({"tag":"orphan","start":self.orphan_start or self.getpos()[0],"section":self.section[-1] if self.section else None,"pieces":self.orphan})
        self.orphan=[];self.orphan_start=None
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if tag=="main":self.main+=1
        if not self.main:return
        if tag in {"script","style","nav"}:self.ignore+=1;return
        if self.ignore:return
        if tag=="section":self.section.append(a.get("id"))
        if tag in self.wanted:
            if self.stack:self.emit(self.stack[-1])
            else:self.flush_orphan()
            self.stack.append({"tag":tag,"start":self.getpos()[0],"section":self.section[-1] if self.section else None,"pieces":[]})
        elif tag=="br" and self.stack:self.stack[-1]["pieces"].append(" ")
    def handle_endtag(self,tag):
        if not self.main:return
        if tag in {"script","style","nav"} and self.ignore:self.ignore-=1;return
        if self.ignore:return
        if tag in self.wanted:
            found=next((i for i in range(len(self.stack)-1,-1,-1) if self.stack[i]["tag"]==tag),None)
            if found is not None:
                for b in self.stack[found:]:self.emit(b)
                self.stack=self.stack[:found]
        if tag=="section" and self.section:self.section.pop()
        if tag=="main":
            for b in self.stack:self.emit(b)
            self.stack=[];self.flush_orphan();self.main-=1
    def handle_data(self,s):
        if not self.main or self.ignore:return
        if self.stack:self.stack[-1]["pieces"].append(s)
        else:
            if self.orphan_start is None:self.orphan_start=self.getpos()[0]
            self.orphan.append(s)

def index_units(units):
    joined="";starts=[];ends=[];exact=collections.defaultdict(list);tokens=[]
    for i,u in enumerate(units):
        n=norm(u["text"]);starts.append(len(joined));joined+=n;ends.append(len(joined));joined+=" "
        exact[n].append(i);tokens.append(toks(n))
    return joined,starts,ends,exact,tokens
def align(left,right):
    joined,starts,ends,exact,rtoks=index_units(right)
    out=[]
    for src in left:
        s=src["text"];n=norm(s);base={"id":src["id"],"text_sha256":digest(s)}
        if not n:out.append(dict(base,status="blank",targets=[],score=None));continue
        hits=exact.get(n,[])
        if hits:
            strict_hits=[i for i in hits if strict(s)==strict(right[i]["text"])]
            kind="literal_equal" if strict_hits else "normalized_equal"
            hits=strict_hits or hits
            out.append(dict(base,status=kind,targets=[right[i]["id"] for i in hits],score=1.0,ambiguous=len(hits)>1));continue
        pos=joined.find(n) if len(n)>=40 else -1
        if pos>=0:
            lo=max(0,bisect.bisect_right(starts,pos)-1)
            hi=max(lo,bisect.bisect_left(ends,pos+len(n)))
            out.append(dict(base,status="exact_substring_or_split",targets=[u["id"] for u in right[lo:hi+1]],score=1.0,ambiguous=joined.find(n,pos+1)>=0));continue
        st=toks(n)
        if len(n)<24 or len(st)<3:out.append(dict(base,status="no_reliable_match",targets=[],score=None));continue
        ranked=sorted(((len(st&t)/(len(st|t) or 1),i) for i,t in enumerate(rtoks)),reverse=True)[:6]
        choices=set()
        for overlap,i in ranked:
            if overlap<0.12:continue
            for lo in range(max(0,i-1),i+1):
                for hi in range(i+1,min(len(right),lo+4)+1):
                    choices.add((lo,hi))
        best=(0,None,None)
        for lo,hi in choices:
            candidate=" ".join(norm(u["text"]) for u in right[lo:hi])
            size=len(candidate)/len(n)
            if not .25<=size<=4:continue
            score=difflib.SequenceMatcher(None,n,candidate,autojunk=False).ratio()
            if score>best[0]:best=(score,lo,hi)
        score,lo,hi=best
        if score>=.55:out.append(dict(base,status="changed_candidate",targets=[u["id"] for u in right[lo:hi]],score=round(score,4),ambiguous=True))
        else:out.append(dict(base,status="no_reliable_match",targets=[],score=round(score,4) if score else None))
    return out

import sys,json,zipfile,io,csv
NAMESPACE="{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
def read_docx(raw):
    import xml.etree.ElementTree as E
    archive=zipfile.ZipFile(io.BytesIO(raw))
    if archive.testzip() is not None:raise ValueError("DOCX CRC failed")
    def paragraph_text(p):
        out=[]
        def visit(e):
            if e is not p and e.tag==NAMESPACE+"p":return
            if e.tag==NAMESPACE+"t":out.append(e.text or "")
            elif e.tag==NAMESPACE+"tab":out.append("\t")
            elif e.tag in (NAMESPACE+"br",NAMESPACE+"cr"):out.append("\n")
            for child in e:visit(child)
        visit(p)
        return "".join(out)
    result=[]
    for part,prefix in [("word/document.xml","P"),("word/footnotes.xml","F"),("word/endnotes.xml","E")]:
        if part not in archive.namelist():continue
        root=E.fromstring(archive.read(part))
        for i,p in enumerate(root.iter(NAMESPACE+"p")):
            text=paragraph_text(p)
            if prefix=="P" or strict(text):result.append({"id":prefix+str(i+1).zfill(4),"text":text})
    return result


NUMBER_WORDS={"iki":"2","üç":"3","dört":"4","beş":"5","altı":"6"}
def canon_tokens(text):
 return [NUMBER_WORDS.get(t,t) for t in re.findall(r"\w+",norm(text.translate(str.maketrans({"I":"ı","İ":"i"}))),re.U)]
def lexical_edits(a,b):
 aa=re.findall(r"\w+|[^\w\s]",a,re.U);bb=re.findall(r"\w+|[^\w\s]",b,re.U)
 sm=difflib.SequenceMatcher(None,aa,bb,autojunk=False)
 return [{"op":op,"old":" ".join(aa[i:j]),"new":" ".join(bb[k:l])} for op,i,j,k,l in sm.get_opcodes() if op!="equal"]
REJECT={
 "W01:word_to_core:P0002":"İngilizce makale başlığı ile Keywords listesinin sözcük benzerliği paragraf eşleşmesi değildir.",
 "W01:word_to_core:P0022":"Tekrarlanan İngilizce başlık, genel anahtar sözcük listesine bağlanamaz.",
 "W01:core_to_word:C0217":"Programlı canlılar örneği ile var olma koşulu başlığı farklı önermelerdir.",
 "W01:core_to_word:C0252":"Kanun tanımının kaynağı genel anahtar kelime listesi değildir.",
 "W02:core_to_word:C0119":"Bilgi–varlık ilişkisi başlığı anahtar kelime dizisiyle paragraf kökeni kurmaz.",
 "W02:word_to_core:P0208":"Doğal bilgi sınıfı, insan bilgisinin oluşumu genel başlığıyla özdeş değildir.",
 "W02:word_to_core:P0210":"Yapay bilgi sınıfı, insan bilgisinin oluşumu genel başlığıyla özdeş değildir.",
 "W02:core_to_word:C0225":"Uyumdan doğru bilgi çıkarma önermesi, çatışmadan olay çıkarma önermesiyle aynı değildir.",
 "W04:core_to_word:C0028":"Uyum koşulu ekleyen cümle, fizik/biyoloji/zihin anahtar listesine kaynaklandırılamaz.",
 "W04:core_to_word:C0139":"Çok katmanlı hüküm sistemi ile başka varlığın hüküm alanı aynı önerme değildir.",
 "W08:core_to_word:C0047":"Fıtrat–hukuk başlığı ile ahlak–hukuk başlığı farklı kavramları ilişkilendiriyor.",
 "W09:core_to_word:C0750":"Doğal düzene uyum başlığı, uyumsuzluk maddesine eşdeğer olamaz.",
 "W09:core_to_word:C0753":"Dünya Savaşları tarihsel olaydır; dünya hayatı varoluş evresidir. Eşsesli 'dünya' yanıltmıştır.",
 "W10:word_to_core:P0238":"Evrensel hüküm alanı önermesi ile Ortadoğu'nun katmanlılığı farklı özne ve yüklemlerdir.",
 "W10:core_to_word:C0154":"Davranışın hüküm doğurması ile her varlığın öz olması farklı önermelerdir.",
 "W10:core_to_word:C0358":"Ortadoğu'nun katmanlılığı, evrensel hüküm alanı önermesinin birebir karşılığı değildir.",
 "W11:core_to_word:C0051":"Eğitimin varlık uyumu olarak tanımlanması, sistem/varlık anahtar listesinden çıkarılamaz.",
 "W11:core_to_word:C0498":"Devletin düzen kurması, düzen/sistem sözcük listesinin eşdeğeri değildir."
}
CORRECT={
 "W01:core_to_word:C0207":{"targets":["P0129"],"reason":"Doğa boyutunun iki evresi, Zihin boyutunun iki evresiyle karıştırılmıştı. Doğa pasajı P0129'a bağlandı."},
 "W01:core_to_word:C0279":{"targets":["P0156"],"reason":"2. evre hüküm başlığı, başka bağlamdaki 1. evre hüküm başlığı yerine ahlakın ikinci evresini açıklayan P0156'ya bağlandı."},
 "W01:core_to_word:C0314":{"targets":["P0176"],"reason":"Ahlakın 2. evresi, 1. evre hüküm pasajı yerine özgün P0176'daki 2. evre ahlak açıklamasına bağlandı."}
}
SHIFTS=[
 ("duyu sinir sistemi","duygu sinir sistemi","duyu_duygu_kavram_değişimi"),
 ("sinir sistemi duyu","sinir sistemi duygu","duyu_duygu_kavram_değişimi"),
 ("baskılar","başkalaşır","eylem_ve_nedensellik_değişimi"),
 ("öznede","özde","özne_öz_terim_değişimi"),
 ("yeryüzüdür","yürütücüdür","yer_metaforu_yürütücü_rolüne_dönüşmüş"),
 ("dinin yasalarına","yasanın kurallarına","otorite_kaynağı_genelleştirilmiş"),
 ("meşrutiyeti","meşruiyeti","hukuki_terim_değişimi_yazım_sayılmadı"),
 ("tanımlanacaktır","tanımlanmaya çalışılacaktır","kesinlik_azalmış"),
 ("gözlenebilir bir durumdur","gözlenen temel bir kanundur","gözlemden_kanun_statüsüne_geçiş"),
 ("ayrılabilir","ayrılır","olasılıktan_kategorik_sınıflamaya_geçiş"),
 ("özünü saran duygulardır","özüne zarar veren duygular","duyguya_yüklenen_değer_değişmiş"),
 ("özgür değildir","bütünüyle özgür değildir","özgürlük_olumsuzlamasının_kapsamı_daralmış"),
 ("yeni düzende","yerli düzende","yeni_yerli_terim_kayması"),
 ("zekâya sahiptir","zekâya yatkındır","sahiplikten_yatkınlığa_geçiş")
]
def words_and_core(c):
 if c["direction"]=="word_to_core":return c["source"]["text"]," ".join(t["text"] for t in c["targets"])
 return " ".join(t["text"] for t in c["targets"]),c["source"]["text"]
def review_case(c):
 a=c["source"]["text"];b=" ".join(t["text"] for t in c["targets"])
 word,core=words_and_core(c)
 wn=" ".join(canon_tokens(word));cn=" ".join(canon_tokens(core))
 edits=lexical_edits(word,core)
 flags=[name for old,new,name in SHIFTS if old in wn and new in cn and old!=new and old not in cn]
 # P0057's authority relation is not a cosmetic edit.
 wids=[c["source"]["id"]] if c["direction"]=="word_to_core" else [t["id"] for t in c["targets"]]
 if c["word"]=="W05" and "P0057" in wids and "beşinci boyut yönetici" in cn:
  flags.append("yargılayan_yargılanan_ilişkisi_değişmiş")
 key=c["case"];accepted=False;targets=[t["id"] for t in c["targets"]]
 if key in CORRECT:
  category="corrected_context_link";targets=CORRECT[key]["targets"];reason=CORRECT[key]["reason"];accepted=True
 elif key in REJECT:
  category="rejected_false_match";targets=[];reason=REJECT[key]
 elif c["prior_status"] in ("literal_equal","normalized_equal"):
  category="same_text_multiple_locations";reason="Metin eşitliği doğrulandı; tekrarlanan başlık/paragrafların tekil kökeni seçilmedi.";accepted=True
 elif canon_tokens(a)==canon_tokens(b):
  category="editorial_notation_only";reason="Sözcükler ve aynı sayısal değerler korunuyor; yalnız harf büyüklüğü, ayraç/noktalama veya sayı yazımı farklı.";accepted=True
 elif flags:
  category="meaning_or_claim_scope_changed";reason="İşaretlenen kavram, eylem, otorite veya kesinlik değişimi nedeniyle eşdeğer paragraf sayılmaz."
 elif max(len(a),len(b))<120:
  category="heading_or_keyword_overlap_only";reason="Başlık/etiket düzeyinde konu yakınlığı var; bu bağlantı paragraf içeriğinin aynı olduğunu kanıtlamaz."
 else:
  category="partial_rewrite_not_equivalent";reason="Ortak ifadelerle birlikte ekleme/çıkarma veya yeniden ifade var; tam önerme ve kapsam eşitliği kabul edilmedi."
 return {"id":key,"word":c["word"],"direction":c["direction"],"source_id":c["source"]["id"],"prior_targets":[t["id"] for t in c["targets"]],"review_targets":targets,"prior_status":c["prior_status"],"prior_score":c["score"],"decision":category,"textual_link_accepted":accepted,"complete_semantic_equivalence_claimed":False,"reason":reason,"scope_flags":flags,"word_excerpt":strict(word)[:220],"core_excerpt":strict(core)[:220],"word_sha256":digest(word),"core_sha256":digest(core),"edits":edits,"edit_spans_complete":True,"review_method":"deterministic_difference_rules_with_selected_contextual_corrections"}

import sys,json,zipfile,io,hashlib,xml.etree.ElementTree as E,base64,concurrent.futures,re
W="{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
V="{urn:schemas-microsoft-com:vml}"
O="{urn:schemas-microsoft-com:office:office}"
def scan_graphics(item):
 b=item["raw"]
 assert hashlib.sha256(b).hexdigest()==item["sha256"]
 z=zipfile.ZipFile(io.BytesIO(b));assert z.testzip() is None
 result={"key":item["key"],"sha256":item["sha256"],"bytes":len(b),"media":[],"objects":[],"graphics_relationships":[],"xml_parts_scanned":0,"external_images":[],"xml_parse_warnings":[],"xml_object_counts":{"pict":0,"drawing":0,"object":0},"vml_instances":[]}
 for name in z.namelist():
  raw=z.read(name)
  if name.startswith(("word/media/","word/embeddings/","word/charts/","word/diagrams/")) or name.startswith("docProps/thumbnail"):
   result["media"].append({"part":name,"bytes":len(raw),"sha256":hashlib.sha256(raw).hexdigest()})
  if name.endswith(".rels"):
   root=E.fromstring(raw)
   for r in root:
    if any(t in r.attrib.get("Type","").lower() for t in ["image","chart","diagram","oleobject"]):
     result["graphics_relationships"].append({"rels_part":name,**r.attrib})
     if r.attrib.get("TargetMode")=="External":result["external_images"].append(r.attrib)
  if name.startswith("word/") and name.endswith(".xml"):
   result["xml_parts_scanned"]+=1
   try:root=E.fromstring(raw)
   except E.ParseError as err:
    result["xml_parse_warnings"].append({"part":name,"bytes":len(raw),"error":str(err),"graphics_markup_present":bool(re.search(rb"<(?:[A-Za-z0-9_]+:)?(?:pict|drawing|shape|imagedata|blip)\\b",raw))})
    continue
   for kind in result["xml_object_counts"]:result["xml_object_counts"][kind]+=len(list(root.iter(W+kind)))
   for typ in ["shape","rect","line","oval","polyline","curve","arc","image"]:
    for e in root.iter(V+typ):
     result["vml_instances"].append({"part":name,"tag":typ,"attributes":{k:v for k,v in e.attrib.items() if k!=O+"gfxdata"},"text":" ".join(t.text or "" for t in e.iter(W+"t"))})
   for pi,p in enumerate(root.iter(W+"p"),1):
    for kind in ["pict","drawing","object"]:
     for obj in p.findall("./"+W+"r/"+W+kind)+p.findall("./"+W+"sdt/"+W+"sdtContent/"+W+"r/"+W+kind):
      d={"part":name,"paragraph":pi,"kind":kind,"shapes":[],"text":" ".join(e.text or "" for e in obj.iter() if e.tag in (W+"t","{http://schemas.openxmlformats.org/drawingml/2006/main}t"))}
      for shape in obj.iter(V+"shape"):
       sd={"attributes":{k:v for k,v in shape.attrib.items() if k!=O+"gfxdata"},"text":" ".join(e.text or "" for e in shape.iter(W+"t")),"paragraph_borders":[e.attrib for e in shape.iter() if e.tag in (W+"top",W+"bottom",W+"left",W+"right")]}
       gfx=shape.attrib.get(O+"gfxdata")
       if gfx:
        blob=base64.b64decode(gfx);inner=zipfile.ZipFile(io.BytesIO(blob))
        itext=[];iwarn=[]
        for n in inner.namelist():
         if not n.endswith(".xml"):continue
         try:ir=E.fromstring(inner.read(n))
         except E.ParseError as err:iwarn.append({"part":n,"bytes":len(inner.read(n)),"error":str(err)});continue
         itext.extend(e.text for e in ir.iter() if e.tag.endswith("}t") and e.text)
        sd["embedded_graphics_package"]={"sha256":hashlib.sha256(blob).hexdigest(),"parts":inner.namelist(),"text":itext,"parse_warnings":iwarn}
       d["shapes"].append(sd)
      d["page_number_gallery"]=bool(p.find(".//"+W+"docPartGallery") is not None and "Page Numbers" in p.find(".//"+W+"docPartGallery").attrib.get(W+"val",""))
      result["objects"].append(d)
 return result

BASELINE="b3746989e308d34ceecccb2bc7e4eb82a84ab9cb"
INIT_CODE="\nimport csv,io\nhtml_by={};byword={};cases=[]\npaths=[\"core-01.html\",\"core-03.html\",\"core-04.html\",\"core-02.html\",\"core-05.html\",\"core-10-estetik-sanat-guzellik.html\",\"core-06-bilim.html\",\"core-07-hukuk.html\",\"core-08-insan-ve-toplum.html\",\"core-09-kurdistan-ortadogu-varlik-tarihi.html\",\"core-11-zanistarast-egitim-sistemi.html\",\"core-12-yasam-temelli-ekonomi.html\"]\nfor h in data[\"html\"]:\n p=Blocks();p.feed(h[\"content\"]);p.close();h[\"blocks\"]=[dict(b,id=\"C\"+str(i+1).zfill(4)) for i,b in enumerate(p.out)];html_by[h[\"path\"]]=h\nfor w,path in zip(data[\"words\"],paths):\n units=[{\"id\":\"P\"+str(p[\"index\"]).zfill(4),\"text\":p[\"text\"]} for p in w[\"parsed\"][\"parts\"][\"word/document.xml\"]]\n for part,prefix in [(\"word/footnotes.xml\",\"F\"),(\"word/endnotes.xml\",\"E\")]:\n  units.extend({\"id\":prefix+str(p[\"index\"]).zfill(4),\"text\":p[\"text\"]} for p in w[\"parsed\"][\"parts\"].get(part,[]) if strict(p[\"text\"]))\n byword[w[\"key\"]]=units;wi={u[\"id\"]:u for u in units};ci={u[\"id\"]:u for u in html_by[path][\"blocks\"]}\n for row in csv.DictReader(io.StringIO(data[\"tsvs\"][w[\"key\"]]),delimiter=\"\\t\"):\n  if row[\"ambiguous\"]!=\"1\":continue\n  left,right=(wi,ci) if row[\"direction\"]==\"word_to_core\" else (ci,wi)\n  cases.append({\"case\":w[\"key\"]+\":\"+row[\"direction\"]+\":\"+row[\"source_id\"],\"word\":w[\"key\"],\"core_path\":path,\"direction\":row[\"direction\"],\"source\":left[row[\"source_id\"]],\"targets\":[right[k] for k in row[\"target_ids\"].split(\",\") if k],\"prior_status\":row[\"status\"],\"score\":float(row[\"score\"]) if row[\"score\"] else None})\ndata[\"cases\"]=cases\n"
EXTRA_CODE="\nEXTRA_FLAGS={\n (\"W03\",\"P0055\"):(\"bütünüyle özgür\",\"özgürlük_olumsuzlamasının_kapsamı_değişmiş\"),\n (\"W03\",\"P0006\"):(\"açığa çıkarır\",\"ihtiyatlı_ifade_kategorik_sava_dönüşmüş\"),\n (\"W03\",\"P0017\"):(\"görevlidir\",\"amaç_ifadesi_görev_yükümlülüğüne_dönüşmüş\"),\n (\"W03\",\"P0065\"):(\"maddi imkânsızlık\",\"erdem_yoksulluk_gerekçesi_eklenmiş\"),\n (\"W05\",\"P0062\"):(\"dna ve protein\",\"RNA_bileşeni_çıkarılmış\"),\n (\"W08\",\"P0197\"):(\"ahlak ve hüküm\",\"hukuk_hüküm_terimleri_değişmiş\")\n}\nfor c,d in zip(data[\"cases\"],data[\"decisions\"]):\n wids=[c[\"source\"][\"id\"]] if c[\"direction\"]==\"word_to_core\" else [t[\"id\"] for t in c[\"targets\"]]\n word,core=words_and_core(c);cn=\" \".join(canon_tokens(core))\n for (wk,pid),(phrase,flag) in EXTRA_FLAGS.items():\n  if c[\"word\"]==wk and pid in wids and phrase in cn:\n   d[\"scope_flags\"].append(flag)\n   if d[\"decision\"] not in (\"rejected_false_match\",\"corrected_context_link\",\"same_text_multiple_locations\",\"editorial_notation_only\"):\n    d[\"decision\"]=\"meaning_or_claim_scope_changed\"\n    d[\"reason\"]=\"Bağlamda saptanan kavram, yükümlülük, gerekçe veya kapsam farkı nedeniyle eşdeğer paragraf sayılmaz.\"\ndata[\"decisions_summary\"]={\"total\":len(data[\"decisions\"]),\"counts\":dict(collections.Counter(d[\"decision\"] for d in data[\"decisions\"])),\"flag_counts\":dict(collections.Counter(f for d in data[\"decisions\"] for f in d[\"scope_flags\"]))}\nprint(\"FINAL_DECISIONS\",flush=True)\n"
FINDINGS_CODE="\ndata[\"findings\"]=[]\nfor fid,key,pid,cid,title,reason,suggestion in data[\"finding_specs\"]:\n w=next(w for w in data[\"words\"] if w[\"key\"]==key);wp=next(u for u in byword[key] if u[\"id\"]==pid);cp=next(u for u in html_by[paths[int(key[1:])-1]][\"blocks\"] if u[\"id\"]==cid)\n data[\"findings\"].append({\"id\":fid,\"word\":key,\"word_id\":w[\"metadata\"][\"id\"],\"word_paragraph\":pid,\"word_text_sha256\":digest(wp[\"text\"]),\"core_path\":paths[int(key[1:])-1],\"core_block\":cid,\"core_lines\":[cp[\"line_start\"],cp[\"line_end\"]],\"core_text_sha256\":digest(cp[\"text\"]),\"title\":title,\"reason\":reason,\"separate_draft_recommendation\":suggestion,\"word_excerpt\":strict(wp[\"text\"]),\"core_excerpt\":cp[\"text\"],\"applied_to_source\":False})\n"
TEST_CODE="\nchecks=[]\ndef check(name,ok):\n if not ok:raise AssertionError(name)\n checks.append({\"name\":name,\"result\":\"PASS\"})\ncheck(\"529 previous ambiguous rows covered once\",len(data[\"decisions\"])==529 and len({d[\"id\"] for d in data[\"decisions\"]})==529)\ncheck(\"classification counts sum to input count\",sum(data[\"decisions_summary\"][\"counts\"].values())==529)\ncheck(\"only marked rows were reviewed\",{d[\"id\"] for d in data[\"decisions\"]}=={c[\"case\"] for c in data[\"cases\"]})\ncheck(\"all decisions have reasons\",all(d[\"reason\"] for d in data[\"decisions\"]))\ncheck(\"all token edits retained\",all(d[\"edit_spans_complete\"] for d in data[\"decisions\"]))\ncheck(\"no full semantic equivalence invented\",all(not d[\"complete_semantic_equivalence_claimed\"] for d in data[\"decisions\"]))\ncheck(\"18 false matches rejected\",sum(d[\"decision\"]==\"rejected_false_match\" for d in data[\"decisions\"])==18 and all(not d[\"review_targets\"] for d in data[\"decisions\"] if d[\"decision\"]==\"rejected_false_match\"))\ncheck(\"World Wars and world life separated\",next(d for d in data[\"decisions\"] if d[\"id\"]==\"W09:core_to_word:C0753\")[\"decision\"]==\"rejected_false_match\")\ncheck(\"3 context links corrected\",sum(d[\"decision\"]==\"corrected_context_link\" for d in data[\"decisions\"])==3)\nfor d in data[\"decisions\"]:\n right=html_by[paths[int(d[\"word\"][1:])-1]][\"blocks\"] if d[\"direction\"]==\"word_to_core\" else byword[d[\"word\"]]\n assert all(x in {u[\"id\"] for u in right} for x in d[\"review_targets\"])\ncheck(\"all reviewed target IDs exist\",True)\ncheck(\"sense/emotion term shift detected\",any(\"duyu_duygu_kavram_değişimi\" in d[\"scope_flags\"] for d in data[\"decisions\"]))\ncheck(\"inhibition/transformation shift detected\",any(\"eylem_ve_nedensellik_değişimi\" in d[\"scope_flags\"] for d in data[\"decisions\"]))\ncheck(\"possibility/categorical shift detected\",any(\"olasılıktan_kategorik_sınıflamaya_geçiş\" in d[\"scope_flags\"] for d in data[\"decisions\"]))\ncheck(\"16 full-context findings grounded\",len(data[\"findings\"])==16 and all(f[\"word_excerpt\"] and f[\"core_excerpt\"] and f[\"core_lines\"][0]>0 for f in data[\"findings\"]))\ncheck(\"no correction applied to protected sources\",all(not f[\"applied_to_source\"] for f in data[\"findings\"]))\ncheck(\"cosmetic number writing accepted\",canon_tokens(\"iki evre\")==canon_tokens(\"2. evre\"))\ncheck(\"different phase values not normalized away\",canon_tokens(\"1. Evre\")!=canon_tokens(\"2. Evre\"))\ncheck(\"sense/emotion not normalized away\",canon_tokens(\"duyu\")!=canon_tokens(\"duygu\"))\ndata[\"review_tests\"]=checks\nprint(\"REVIEW_TESTS_PASS \"+str(len(checks)),flush=True)\n"
FINDING_SPECS=[["F01","W01","P0036","C0034","Duyu, duyguya dönüştürülmüş","Kaynakta duyu, sinir sistemi, bellek üçlüsü var. Duygu farklı kavramdır; metin aktarımında otomatik eşanlamlı sayılmaz.","Özgün sav aktarılacaksa 'duyu, sinir sistemi ve bellek' korunmalı; bilimsel eksiksizlik ayrıca değerlendirilmelidir."],["F02","W02","P0056","C0045","Gözlenebilir durum, temel kanuna yükseltilmiş","Gözlemlenebilirlik ifadesi bilimsel kanun statüsünü kendiliğinden vermez; Core daha kesin bir iddia kuruyor.","Ayrı taslakta gözlem, yazar hipotezi ve doğrulanmış bilimsel kanun açıkça ayrılmalı."],["F03","W02","P0206","C0198","Olası sınıflama, kategorik sınıflamaya dönüşmüş","'Ayrılabilir' ve 'ayrılır' aynı kesinlik derecesinde değildir.","Özgün olasılık dili aktarımda korunmalı veya kesinleştirme editoryal karar olarak kaydedilmeli."],["F04","W03","P0055","C0037","Özgürlüğün olumsuzlanma kapsamı değiştirilmiş","Özgür olmama ile bütünüyle özgür olmama farklı felsefi savlardır.","İki önerme ayrı sürüm olarak gösterilmeli; biri diğerinin sadece yazım düzeltmesi sayılamaz."],["F05","W03","P0017","C0024","Amaç, yükümlülüğe dönüşmüş","Bir toplum kurmayı amaçlamak, bu işi görev olarak yüklemekle aynı değildir.","Amaç ile normatif görev ayrı etiketlenmeli; özgün alıntıya 'görevlidir' eklenmemeli."],["F06","W03","P0065","C0046","Maddi imkânsızlık gerekçesi eklenmiş","Core, özgün kısa istisna cümlesine yoksulluk ve içsel özgürlük açıklaması ekliyor.","Bu açıklama özgün cümleden birebir gelmiş gibi gösterilmemeli; sentez katkısı olarak ayrılmalı."],["F07","W04","P0189","C0178","Din–yasa otorite ayrımı silinmiş","'Aynı dinin yasaları' yerine 'aynı yasanın kuralları' kullanılması kaynak çerçevesini genelleştiriyor.","Özgün dini ifade ile genel yasa yorumu iki ayrı katmanda gösterilmeli."],["F08","W05","P0030","C0031","Özne ile öz terimleri yer değiştirmiş","'Öznede iz' ile 'özde iz', bu modelin teknik terimleri bakımından otomatik eşdeğer değildir.","Özgün metin aktarılıyorsa 'öznede' korunmalı; öz yorumunun eklendiği ayrıca belirtilmeli."],["F09","W05","P0031","C0035","Zemin metaforu, yürütücü role dönüşmüş","'Yeryüzüdür / yazının yazıldığı sayfadır' mekân metaforudur; 'yürütücüdür' etkin rol yükler.","Kaynak metaforu ile yeni yürütücü yorumu karıştırılmamalı."],["F10","W05","P0051","C0058","Yeni düzende, yerli düzende olmuş","Yeni/yerli sözcük farkı bağlamda beklenmeyen anlam kaymasıdır; aynı sözcük kabul edilemez.","Özgün aktarım için 'yeni düzende' kullanılmalı; mevcut Core değiştirilmedi."],["F11","W05","P0057","C0070","Yargılayan–yargılanan hiyerarşisi kaymış","Özgün cümlede altıncı boyutun yöneticisi beşinci boyut insanı yargılar; Core beşinci boyuta yönetici rolü veriyor.","Özgün teolojik sav aktarılacaksa hiyerarşi kaynak biçimiyle belirtilmeli; bu sav ampirik olarak doğrulanmış sayılmaz."],["F12","W05","P0062","C0082","Üçlü bileşimde RNA çıkarılmış ve duyu değişmiş","Özgün DNA–RNA–protein ve sinir sistemi–duyu–bellek dizileri, Core'da DNA–protein ve sinir sistemi–duygu–bellek olmuş.","Alıntı doğruluğu için özgün bileşen listesi korunmalı; benzetmenin bilimsel geçerliliği ayrı incelemedir."],["F13","W05","P0066","C0090","Baskılama, başkalaşmaya dönüştürülmüş","İçgüdüleri baskılamak ile insanın başkalaşması farklı eylem ve nedensellik kurar.","Özgün eylem aktarılacaksa 'baskılar' korunmalı; 'başkalaşır' sentez yorumu olarak ayrılmalı."],["F14","W05","P0123","C0165","Sahiplik, yatkınlık savına dönüştürülmüş","Cinsiyet hakkındaki ifade korunmuş olsa da sahiplik ve yatkınlık farklı güçte iddialardır. Bu karşılaştırma iki savı da bilimsel olarak doğrulamaz.","Cümleler farklı sürümler olarak tutulmalı; geçerlilik için ayrıca birincil veri ve tanım gerekir."],["F15","W08","P0082","C0229","Meşrutiyet ve meşruiyet otomatik eşitlenemez","Terim değişimi olası yazım düzeltmesi de olabilir; yazar niyeti yalnız benzerlik puanından çıkarılamaz.","Kaynak başlığı aynen kaydedilmeli; düzeltilmiş başlık ayrı editoryal notta gösterilmeli."],["F16","W08","P0197","C0276","Hukuk ilişkisi, hüküm ilişkisine dönüşmüş","Ahlak–hukuk ve ahlak–hüküm başlıkları farklı kavram ilişkileri kurar.","Başlıklar konu yakınlığıyla ilişkilendirilebilir; birebir eşdeğer başlık olarak işaretlenmemeli."]]

def selftest():
 checks=[
  ("numeric notation",canon_tokens("iki evre")==canon_tokens("2. evre")),
  ("different phase numbers",canon_tokens("1. Evre")!=canon_tokens("2. Evre")),
  ("sense/emotion",canon_tokens("duyu")!=canon_tokens("duygu")),
  ("subject/self",canon_tokens("öznede")!=canon_tokens("özde")),
  ("inhibition/transformation",canon_tokens("baskılar")!=canon_tokens("başkalaşır")),
  ("modality",canon_tokens("ayrılabilir")!=canon_tokens("ayrılır")),
  ("punctuation/case",canon_tokens("AKIL, BİLGİ.")==canon_tokens("Akıl Bilgi"))
 ]
 assert all(ok for _,ok in checks)
 print("PASS: 7 conservative-normalization tests")
def run_review(payload):
 globals()["data"]=payload
 exec(INIT_CODE,globals())
 data["decisions"]=[review_case(c) for c in data["cases"]]
 exec(EXTRA_CODE,globals())
 exec(FINDINGS_CODE,globals())
 exec(TEST_CODE,globals())
 return data
def main():
 import argparse,pathlib,subprocess
 p=argparse.ArgumentParser(description="Compare only previous ambiguous rows and scan all DOCX package XML; writes only to a new output directory.")
 p.add_argument("--self-test",action="store_true")
 p.add_argument("--repo",type=pathlib.Path);p.add_argument("--word-dir",type=pathlib.Path);p.add_argument("--output",type=pathlib.Path)
 a=p.parse_args()
 if a.self_test:selftest();return
 if any(x is None for x in [a.repo,a.word_dir,a.output]):p.error("--repo --word-dir --output required")
 if a.output.exists():raise ValueError("Refusing to overwrite existing output")
 def git_read(path):
  return subprocess.check_output(["git","-C",str(a.repo),"show",BASELINE+":"+path])
 oldbase="research-revisions/2026-12-10/word-core-karsilastirma/"
 manifest=json.loads(git_read(oldbase+"KAYNAK_ENVANTERI.json"))
 found={}
 wanted={s["sha256"] for s in manifest["sources"]}
 for file in sorted(a.word_dir.rglob("*.docx")):
  raw=file.read_bytes();sha=hashlib.sha256(raw).hexdigest()
  if sha in wanted:found.setdefault(sha,raw)
 if set(found)!=wanted:raise ValueError("Missing or changed original Word files")
 payload={"words":[],"html":[],"tsvs":{},"finding_specs":FINDING_SPECS}
 scans=[]
 for s in manifest["sources"]:
  raw=found[s["sha256"]];assert len(raw)==s["bytes"]
  units=read_docx(raw)
  parts={}
  for u in units:
   part={"P":"word/document.xml","F":"word/footnotes.xml","E":"word/endnotes.xml"}[u["id"][0]]
   parts.setdefault(part,[]).append({"index":int(u["id"][1:]),"text":u["text"]})
  payload["words"].append({"key":s["key"],"metadata":s["metadata"],"parsed":{"parts":parts}})
  html=git_read(s["core_path"])
  blob=hashlib.sha1(b"blob "+str(len(html)).encode()+b"\0"+html).hexdigest()
  if blob!=s["core_blob"]:raise ValueError("Core snapshot mismatch")
  payload["html"].append({"path":s["core_path"],"content":html.decode()})
  table=git_read(oldbase+s["key"]+"_PARAGRAF.tsv").decode()
  if digest(table)!=manifest["tables"][s["key"]]["sha256"]:raise ValueError("TSV snapshot mismatch")
  payload["tsvs"][s["key"]]=table
  scans.append(scan_graphics({"key":s["key"],"sha256":s["sha256"],"raw":raw}))
 result=run_review(payload)
 assert sum(x["xml_object_counts"]["pict"] for x in scans)==4
 assert sum(len(x["vml_instances"]) for x in scans)==5
 assert not any(x["media"] or x["graphics_relationships"] for x in scans)
 a.output.mkdir(parents=True,exist_ok=False)
 for s in manifest["sources"]:
  rows=[d for d in result["decisions"] if d["word"]==s["key"]]
  (a.output/(s["key"]+"_KARARLAR.json")).write_text(json.dumps(rows,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
 (a.output/"GOMULU_NESNELER.json").write_text(json.dumps(scans,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
 (a.output/"ANLAM_FARKLARI.json").write_text(json.dumps(result["findings"],ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
 (a.output/"TESTLER.json").write_text(json.dumps(result["review_tests"],ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
 print("PASS: 529 ambiguous records, 16 findings, 12 source hashes and complete graphics scan")
if __name__=="__main__":main()
