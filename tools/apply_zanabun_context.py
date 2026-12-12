"""Apply the founder's 12 December 2026 Zanabûn/Rasterast clarification.

Node, edge and stage identities and endpoints remain stable. This is a
conceptual public-map correction, not a scientific validation or a training run.
"""
from pathlib import Path
import json

ROOT=Path(__file__).resolve().parents[1]

def apply_zanabun_context(data):
    c=json.loads((ROOT/'ZANABUN-CONTEXT.json').read_text())
    nodes={n['id']:n for n in data['nodes']}
    nodes['E']['description']='Ehad yaratılmamış kurucu kaynaktır. Yaratılmış Öz, Tek ve Yeklerin kaynağıdır; onların parçası, toplamı veya yaratılmış bir bileşik bütün değildir. Yalnız Öz olan Ehad’dır.'
    nodes['He']['description']='İnsanın bilgi adayını kaynak, delil, çıkarım ve itiraz bakımından gerekçeli değerlendirmesi. Onay, ret veya açık bırakma araştırma kararlarıdır; bu işlemi yapan kişi ikinci bilenin tanımı değildir.'
    nodes['Y2']['description']='İlk Yek’le ilişkili ve ayırt edilebilir yeni tekil bütün. Ontolojik ikinci Yek ile epistemolojik doğruluk karşılığı olan ikinci bilen farklı bağlamlardır.'
    nodes['B1']['description']='Bilinen nesneye yönelen ve bir sonuca ulaşan bilen özne. İlgili sonuç, alan ve bağlam açıklanır; ikinci bir insanın imzası bilginin tanımı yapılmaz.'
    nodes['B2'].update(label='İkinci bilen: kesinleşmiş doğruluk karşılığı',type='TruthCounterpart',description=c['second_knower']['text_tr'])
    nodes['Assent'].update(label='İnsanın gerekçeli kabulü / ret / açık',symbol='J(p)',description='İnsanların araştırma ve değerlendirme kararı. Doğruluk kişilerin onayıyla yaratılmaz; kesinleşmiş doğruluk karşılığı bu nedenle kabul edilir. Belirli savın eldeki dayanakları kendi alanında incelenir.')
    nodes['Know'].update(label='Zanabûn: kesinleşmiş doğruluk ve kabul',description='Bilenin bilinene yöneliminden çıkan sonucun kesinleşmiş doğruluk karşılığı ve bu nedenle kabulü. Kurucu tam durumu kanunlaşmış bilgi olarak açıklar. İki insan veya iki model onayı tanımın koşulu değildir; eldeki sınırlı gerekçe tam kesinlikle karıştırılmaz.')
    nodes['ZB']['description']='Bilme ile sonucun kesinleşmiş doğruluk karşılığını ve bu nedenle kabulünü inceleyen epistemoloji. İkinci bilen ikinci insan değildir. Matematik gösterimi, doğa sınaması ve gerekçeli pratik kabulün dayanakları kendi alanlarında açıklanır. Asgari durumun yorumu kurucunun sözüyle ayrı tutulur.'
    nodes['RR']['description']='Hebûn ontolojisi ile Zanabûn epistemolojisi temelinde bilimde kök/doğrulama filtresi, toplumda gövde/yaklaşım. Kaynak, kanıt, çıkarım, itiraz ve düzeltmeyi işler. Toplumsal sonuçlar ilgili bilgi, varsayım veya kararı yeniden incelemeye dönebilir. Harita kontrolü bu işlevlerin ampirik başarısını göstermez.'
    edges={e['id']:e for e in data['edges']}
    edges['R117']['label']='sonucun doğruluk karşılığını araştırma'
    edges['R118']['label']='kesinleşmiş doğruluğu bu nedenle kabul'
    pairs={p['id']:p for p in data['binary_pairs']}
    pairs['IK10']['reading']='Bilenin bilinene yönelimiyle elde edilen sonuç ile kesinleşmiş doğruluk karşılığı ilişkisi; iki kişi sayımı değildir.'
    pairs['IK11'].update(first='Sonuç',second='Kesinleşmiş doğruluk karşılığı',kind='Epistemik karşılık',reading='İkinci bilen sonucun kesinleşmiş doğruluk karşılığıdır; insanın kabulü bu durumu tanır, yaratmaz.')
    pairs['IK12'].update(first='Ehad’ın ilmi',second='İnsanın bilme ve sorumluluğu',reading='Teolojik kaynak ve insanın muhataplığı kendi kapsamında incelenir; epistemolojide ikinci bilenin ikinci insan olduğu sonucu çıkarılmaz.')
    formulas={f['id']:f for f in data['formulas']}
    formulas['M16'].update(title='İnsanın gerekçeli değerlendirmesi',expression='J(p,Deliller,İtirazlar) ∈ {onay,ret,açık}',explanation='Editoryal değerlendirme gösterimi. Değerlendiren kişi, hakem veya model ikinci bilenin tanımı değildir. Bu karar doğruluğu üretmez.')
    formulas['M17'].update(title='Zanabûn: sonuç, doğruluk karşılığı ve kabul',expression='Sonuç → kesinleşmiş doğruluk karşılığı → bu nedenle kabul',explanation='Kurucu tanımı açıklayan kavramsal şema; ispatlanmış yeni matematik aksiyomu değildir. İkinci bilen ikinci insan değildir; kişi veya model sayısı bilgi koşulu yapılmaz. Elde bulunan gerekçe ile tam kesinleşmiş durum ayrılır.')
    for a in data['upper_applications']:
        if a['id']=='ZANABUN':
            a['local_reading']['görünüm']='Bilenin bilinene yöneliminden çıkan sonucun kesinleşmiş doğruluk karşılığı ve bu nedenle kabulü'
            a['local_reading']['iradî']='İnsanın araştırma, değerlendirme, gerekçeli kabul ve sorumlu uygulama tercihleri'
            a['local_reading']['varış']='Sonucun doğruluk karşılığıyla ve sorumlu insan uygulamasıyla ilişkisi; teolojik kaynak ve nihai varış ayrı kapsamda korunur.'
    sections={s['id']:s for s in data['sections']}
    sections['bilgi'].update(title='Zanabûn: ikinci bilen ve kesinleşmiş doğruluk',lead=c['second_knower']['text_tr'],paragraphs=[
        'İkinci bilen ikinci insan, hakem veya model değildir. İnsanların kaynak incelemesi ve hakemliği kendi görev adıyla yazılır; değerleri neyi sınadıklarına bağlıdır.',
        'Kurucunun örnekleri 2 kere 2’nin 4 etmesi ve yerçekimidir. Matematiksel gösterim ile doğa savlarının ampirik sınanması aynı işlem değildir; bilimsel teori yeterince tekrarlandığı için otomatik yasaya dönüşmez.',
        'Kurucunun asgari ifadesi: '+c['second_knower']['minimum_statement_verbatim']+' Bunu belirli zaman diliminde daha iyi doğruluk karşılığının görülememesi olarak okumak asistanın yorumudur. Sayısal süre veya olasılık eşiği eklenmez.',
        'Rasterast’ın bilimdeki doğrulama filtresi/kök ve toplumdaki yaklaşım/gövde işlevleri aynı Hebûn–Zanabûn temelinde ilişkilidir. Toplumsal tecrübe ilgili bilgi, normatif geçiş veya uygulama bağını yeniden açabilir.'])
    for s in data['sections']:
        s['paragraphs']=[p.replace('Ehad, yaratılmamış Tek ve Yek;', 'Ehad, yaratılmamış kurucu kaynak;') for p in s.get('paragraphs',[])]
    data['knowledge_gate'].update(two_distinct_knowers_required=False,self_review_is_second_knower=False,agreement_proves_truth=False,second_knower_meaning='established_truth_counterpart',reviewer_count_defines_knowledge=False)
    data['zanabun_context']={'version':c['version'],'guide':c['guide'],'data':'ZANABUN-CONTEXT.json','base_model_version':'v04','meaning':'Established truth counterpart; not a second human','science':'root; verification filter','society':'trunk; approach'}
    data['site_revision']='2026-12-12.rasterast-v13-r01'
    return data
