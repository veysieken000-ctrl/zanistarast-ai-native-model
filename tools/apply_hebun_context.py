"""Apply the source-traced Hebûn context to the public v04 map."""
from pathlib import Path
import hashlib,json
ROOT=Path(__file__).resolve().parents[1]

def apply_context(data):
 c=json.loads((ROOT/'HEBUN-CONTEXT.json').read_text(encoding='utf-8'))
 s={x['id']:x for x in c['statements']}
 nodes={x['id']:x for x in data['nodes']}
 definitions={
  'O':('Öz',s['EHAD']['text_tr']+' '+s['OZ']['text_tr']),
  'Y':('Yek · ölçütü belirtilen bütünlük',s['TEK_YEK']['text_tr']),
  'Varliksi':('Varlıksı · ölçek ve ölçüt',s['VARLIKSI']['text_tr']),
  'Insan':('İnsan · iradî ahlak ve ölçü',s['HUMAN_MEASURE']['text_tr']+' '+s['AXES']['text_tr']),
  'Af':('Fıtrî ahlak · verilmiş işleyiş',s['MORALITY']['text_tr']),
  'Ai':('İradî ahlak · insanın tercihi',s['MORALITY']['text_tr']+' '+s['RESPONSIBILITY']['text_tr']),
  'Art1':('Zelal · doğal, saf ve ilk hâl',s['ZELAL_DELAL']['text_tr']+' Sanattaki Zelal bu genel kavramın alan uygulamasıdır.'),
  'Art2':('Delal · olgunlaşmış hâl',s['ZELAL_DELAL']['text_tr']+' Sanattaki Delal bu genel kavramın alan uygulamasıdır.')
 }
 for key,(label,description) in definitions.items():
  nodes[key]['label']=label;nodes[key]['description']=description
 nodes['O']['symbol']='Özᵢ'
 nodes['Art1']['type']=nodes['Art2']['type']='DevelopmentState'
 if 'Tek' not in nodes:
  data['nodes'].append({'id':'Tek','label':'Tek · biriciklik','description':s['TEK_YEK']['text_tr'],'symbol':'Tekᵢ','group':'oz','type':'Singularity','status':'Kurucu tanım','claim_label':'Kurucu tanım; H01 v14-r19'})
 edges={x['id']:x for x in data['edges']}
 additions=[('H01.R01','Y','Tek','Yek’in tekil oluşu; tersi zorunlu değil'),('H01.R02','O','Tek','Bireye özgü Öz ve tekillik; kavram özdeşliği değil')]
 for id,source,target,label in additions:
  if id not in edges:data['edges'].append({'id':id,'source':source,'target':target,'label':label,'kind':'kavramsal-ayrim','scope':'H01 v14-r19 §§2–3.7; ölçüt ve ölçek açıklanır','epistemic_status':'Kurucu kavramsal açıklama; ampirik ölçüm değildir'})
 for e in data['edges']:
  if e['id'] in ['R056','R061']:e['label']='Öz ve katmanların alan temsili; +Tek ile kavram özdeşliği kurulmaz'
 for pair in data['binary_pairs']:
  if pair['id']=='IK05':pair.update(first='Öz',reading='Öz ve katmanlar farklı rollerdir; zamana bağlı olan katmanlarla varlık göstermedir.')
  if pair['id']=='IK06':pair.update(kind='Tekillik ve bütünlük ayrımı',reading=s['TEK_YEK']['text_tr'])
 for f in data['formulas']:
  if f['id']=='M01':f.update(title='Öz ve Tek ayrımı',expression='Zamansız(oᵢ) ∧ Değişmez(oᵢ); Tekᵢ: biriciklik; Yekᵢ: ölçütlü bütünlük',explanation=s['OZ']['text_tr']+' '+s['TEK_YEK']['text_tr'],nodes=['O','Tek','Y','At','E'])
  if f['id']=='M05':
   f['explanation']=f['explanation'].replace('özel Tek/özün','bireye özgü Öz ve Tek ayrımının')
   if 'zorunlu parçacık sayımı değildir' not in f['explanation']:f['explanation']+=' Bu simgesel alan gösterimi bütün atomlar için zorunlu parçacık sayımı değildir.'
  if f['id']=='M27':f.update(title='Bireye özgü Öz',explanation=s['EHAD']['text_tr']+' '+s['TEK_YEK']['text_tr'])
 for a in data['upper_applications']:
  for k,v in a.get('local_reading',{}).items():
   if isinstance(v,str):a['local_reading'][k]=v.replace('Tek=öz=Yek','Öz, Tek ve Yek’in ayrı rolleri').replace('Tek=öz','Öz ve Tek ayrımı')
 for n in data['nodes']:
  if isinstance(n.get('description'),str):n['description']=n['description'].replace('Tek=öz adlandırmasıyla','Öz ve Tek kavramlarıyla')
 by_section={x['id']:x for x in data['sections']}
 by_section['varliksi']['lead']=s['VARLIKSI']['text_tr']
 by_section['varliksi']['paragraphs']=[s['TEK_YEK']['text_tr'],s['HUMAN_MEASURE']['text_tr']]
 # Latest central synthesis qualifies the historical two-assent shorthand.
 if 'zanabun' in by_section:
  by_section['zanabun']['paragraphs'].append('ANA-SENTEZ-01 v06-r07 uyarınca ikinci bilenin son açıklaması kişisel uzlaşmadan bağımsız değişmez gerçek ve hakikat karşılığıdır. Eski iki insan onayı anlatımı tek başına bilgi ölçütü yapılmaz.') if not any('ANA-SENTEZ-01' in p for p in by_section['zanabun']['paragraphs']) else None
 sections=[
  {'id':'hebun-oz-tek','title':'Öz, Tek ve Yek','lead':s['OZ']['text_tr'],'paragraphs':[s['EHAD']['text_tr'],s['TEK_YEK']['text_tr']]},
  {'id':'hebun-zelal-delal','title':'Zelal ve Delal','lead':s['ZELAL_DELAL']['text_tr'],'paragraphs':[s['CONTINUITY']['text_tr']]},
  {'id':'hebun-ahlak','title':'Fıtrî ve iradî ahlak','lead':s['MORALITY']['text_tr'],'paragraphs':[s['RESPONSIBILITY']['text_tr'],s['HUMAN_MEASURE']['text_tr']]},
  {'id':'hebun-yontem','title':'Hebûn’un iki yönlü araştırma yöntemi','lead':s['RESEARCH_METHOD']['text_tr'],'paragraphs':['Bu açıklamalar H01 v14-r19 ile 18 kurucu kaydının kavramsal kapsamıdır; tam makale yayını, yeni DOI veya ampirik doğrulama değildir.']}
 ]
 existing={x['id'] for x in data['sections']}
 data['sections']=[x for x in sections if x['id'] not in existing]+data['sections']
 data['site_revision']='2026-12-12.hebun-v14-r19'
 data['hebun_context']={'version':c['version'],'guide':c['guide'],'data':'HEBUN-CONTEXT.json','source_commit':c['source']['commit'],'base_model_version':'v04','base_counts':{'nodes':143,'edges':245},'current_context_not_manuscript_release':True}
 for kind in ['nodes','edges']:
  data['counts'][kind]=len(data[kind])
  singular='node' if kind=='nodes' else 'edge'
  data['integrity']['source_'+singular+'_ids_sha256']=hashlib.sha256('\n'.join(sorted(x['id'] for x in data[kind])).encode()).hexdigest()
 data['source_validation']['historical_v04_checks_only']=True
 return data
