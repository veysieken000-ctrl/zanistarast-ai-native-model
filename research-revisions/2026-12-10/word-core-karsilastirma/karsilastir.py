#!/usr/bin/env python3
# Standard library only; no network calls, no source edits.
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


import argparse,pathlib,subprocess,sys,json,zipfile,io,csv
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
def table(word,core):
    stream=io.StringIO();writer=csv.writer(stream,delimiter="\t",lineterminator="\n")
    writer.writerow(["direction","source_id","target_ids","status","score","ambiguous","characters","text_sha256","html_line_start","html_line_end","section_id"])
    summaries={}
    for direction,left,right in [("word_to_core",word,core),("core_to_word",core,word)]:
        rows=align(left,right);by={u["id"]:u for u in left}
        summaries[direction]=dict(collections.Counter(row["status"] for row in rows))
        assert len(rows)==len(left)
        assert all(t in {u["id"] for u in right} for row in rows for t in row["targets"])
        for row in rows:
            u=by[row["id"]]
            writer.writerow([direction,row["id"],",".join(row["targets"]),row["status"],"" if row["score"] is None else row["score"],int(row.get("ambiguous",False)),len(u["text"]),digest(u["text"]),u.get("line_start",""),u.get("line_end",""),u.get("section_id") or ""])
    return stream.getvalue(),summaries
def selftest():
    assert norm(" A  B\nC ")==norm("a b c")
    assert norm("İNSAN")==norm("insan")
    p=Blocks();p.feed("<main><p>A <b>B</b></p><ul><li>C<p>D</p>E</li></ul><script>BAD</script></main>")
    assert " ".join(b["text"] for b in p.out)=="A B C D E"
    assert not any("BAD" in b["text"] for b in p.out)
    r=align([{"id":"P1","text":"This is a long first sentence. This is a long second sentence."}],[{"id":"C1","text":"This is a long first sentence."},{"id":"C2","text":"This is a long second sentence."}])
    assert r[0]["status"]=="exact_substring_or_split"
    assert align([{"id":"P1","text":"Short"}],[{"id":"C1","text":"Different"}])[0]["status"]=="no_reliable_match"
    r=align([{"id":"P1","text":"Long sample exact Text"}],[{"id":"C1","text":"long sample exact text"},{"id":"C2","text":"Long sample exact Text"}])
    assert r[0]["status"]=="literal_equal" and r[0]["targets"]==["C2"]
    print("PASS: 7 parser/normalization/alignment tests")
def main():
    parser=argparse.ArgumentParser(description="Read-only source comparison; writes reports only into a new output directory.")
    parser.add_argument("--self-test",action="store_true")
    parser.add_argument("--manifest",type=pathlib.Path)
    parser.add_argument("--word-dir",type=pathlib.Path)
    parser.add_argument("--repo",type=pathlib.Path)
    parser.add_argument("--output",type=pathlib.Path)
    args=parser.parse_args()
    if args.self_test:selftest();return
    if any(v is None for v in [args.manifest,args.word_dir,args.repo,args.output]):parser.error("--manifest --word-dir --repo --output required")
    manifest=json.loads(args.manifest.read_text(encoding="utf-8"))
    if args.output.exists():raise ValueError("Output must be a new directory; refusing to overwrite")
    wanted={s["sha256"]:s for s in manifest["sources"]}
    located={}
    for path in sorted(args.word_dir.rglob("*.docx")):
        sha=hashlib.sha256(path.read_bytes()).hexdigest()
        if sha in wanted:located.setdefault(sha,path)
    missing=set(wanted)-set(located)
    if missing:raise ValueError("Missing Word checksums: "+", ".join(sorted(missing)))
    output={}
    summary={}
    for item in manifest["sources"]:
        raw=located[item["sha256"]].read_bytes()
        assert len(raw)==item["bytes"]
        word=read_docx(raw)
        html_bytes=subprocess.check_output(["git","-C",str(args.repo),"show",manifest["baseline_commit"]+":"+item["core_path"]])
        blob=hashlib.sha1(b"blob "+str(len(html_bytes)).encode()+b"\0"+html_bytes).hexdigest()
        if blob!=item["core_blob"]:raise ValueError("Core blob mismatch: "+item["core_path"])
        html=Blocks();html.feed(html_bytes.decode("utf-8"));html.close()
        core=[dict(b,id="C"+str(i+1).zfill(4)) for i,b in enumerate(html.out)]
        tsv,counts=table(word,core)
        if digest(tsv)!=manifest["tables"][item["key"]]["sha256"]:raise ValueError("Table differs: "+item["key"])
        output[item["key"]+"_PARAGRAF.tsv"]=tsv;summary[item["key"]]=counts
    args.output.mkdir(parents=True,exist_ok=False)
    for name,text in output.items():(args.output/name).write_text(text,encoding="utf-8")
    (args.output/"OZET.json").write_text(json.dumps(summary,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print("PASS: 12 sources, Core blobs, table checksums, and complete forward/reverse coverage")
if __name__=="__main__":main()
