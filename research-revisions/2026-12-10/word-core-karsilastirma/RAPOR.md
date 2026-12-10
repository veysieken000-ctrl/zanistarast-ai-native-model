# Özgün Word – Core HTML – önceki revizyon karşılaştırması

Tarih: **2026-12-10**. Dal: `research/revision-2026-10`.
Başlangıç commit'i: `89db052b077bdc93a985a41337e2a432fbcc8a2d`.
Sonucun kapsamı: **Kaynak bulma, kopya ayırma ve bütün metni kapsayan paragraf karşılaştırması tamamlandı.** Benzerlik adaylarının tümü için insan tarafından kesin köken/semantik eşleme veya bilimsel doğrulama tamamlandı anlamına gelmez.

## Kaynaklar bulundu

**12 farklı ana makalenin ham Word metnine erişildi.** Drive'daki 34 proje Word kaydı, sağlayıcının SHA-256 özetleriyle 12 farklı ikili dosya grubuna ayrıldı. Bu sayı tek başına 12 ayrı makale demek değildi: “9-Kürdistan'ın toplumsal iletişim yöntemi.docx” adlı dosya gerçekte **Akıl ve Bilginin Kaynağı** varyantını içeriyordu. Bu dosyanın en az 50 karakterli 144 paragrafından 141'i Akıl belgesindeki paragraflarla aynı normalize metni taşıyor. Boş olmayan bütün paragraflarda karşılık 180 paragrafın 173'üdür. Salt dosya adı veya byte farkı ayrı makale kanıtı sayılmadı.

Doğru Kürdistan metni e-posta arşivindeki **2025-12-24 tarihli kaynak iletinin** ekinde bulundu: **10-Kürdistan'ın toplumsal iletişim yöntemi.docx**. İç başlık: **KÜRDİSTAN’IN TOPLUMSAL VARLIK YÖNTEMİ**; 68.606 byte; SHA-256 `5d030d0f81ead5b505fbeb0cc59c22b6673da7aad772b909d2ed553b844fdba4`; ana XML'de 364 paragraf. Bu dosya yanlış adlandırılmış Akıl varyantından farklıdır.

Aynı kaynak iletide **1-VARLIK SİSTEMLERİ VE BOYUTLARI.docx** özgün adlı ek de bulundu. SHA-256'sı Drive'daki “kopyası” adlı dosyayla birebir aynı: `bce2fb8618f951bf920bb7dbacb9576e5d29aa82afee360a42e44778b9072f18`. Dolayısıyla bu kopya yeni bir ana makale sayılmadı; özgün adlı ek ile içerik bağı doğrulandı.

Kullanıcının **11, eksik özgün 10 bulunduğunda 12** kuralı doğrultusunda bu envanterde 12 ana metin seçildi. Akıl varyantı, yeniden yüklemeler, kitap derlemeleri ve İngilizce taslaklar ek ana makale sayılmadı. Doğru Word kaynağını bulma işi bu turda tamamlandı.

**Numaralandırma uyarısı:** Önceki `ORJINAL_10_INSAN_TOPLUM_KAYNAK_ESLESTIRME_T10_1_T10_3.md` kaydı, kullanıcı kaynak kimliği kararına dayanarak `9-insan ve toplum.docx` belgesini “özgün 10” diye adlandırmıştı. Bu tarihsel kullanıcı kimliği kararı burada sessizce değiştirilmedi. Yeni bulunan ekin *dosya adında* 10 yazmasıyla bu tarihsel numara aynı şey değildir. Envanterin **W01–W12** kodları teknik kimliktir; önceki T10 bulguları W09'a, yeni Kürdistan eki W10'a bağlanır. Core sıra numarası da özgün dosya sıra numarası yerine kullanılmaz.

## Tüm paragrafların karşılaştırma dökümü

2431 ana XML paragrafı (1578 dolu, 853 boş), bir dolu dipnot ve Core sayfalarında çıkarılan 4020 metin bloğu karşılaştırıldı. Toplam **6452 yönlü kayıt** üretildi: Word → Core ve Core → Word. Paragraf sırası, metin SHA-256'sı, HTML satır aralığı, bölüm kimliği ve eşleşme statüsü TSV'lerde yer alır. Word paragrafları `P0001`, dipnot `F0003`; Core blokları `C0001` biçiminde tanımlanır.

| Kimlik | Ham Word kaynağı | Core karşılığı | Word birimi | Boş | Kesin metinsel karşılık | Değişmiş metin adayı | Güvenilir metinsel karşılık yok |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: |
| W01 | 1-VARLIK SİSTEMLERİ VE BOYUTLARI.docx | `core-01.html` | 262 | 66 | 8 | 103 | 85 |
| W02 | 2-Akıl ve bilginin varlığı.docx | `core-03.html` | 312 | 135 | 13 | 28 | 136 |
| W03 | 3-Etik ve ahlak.docx | `core-04.html` | 142 | 30 | 5 | 37 | 70 |
| W04 | 4-varlık yönetim düzeni.docx | `core-02.html` | 281 | 137 | 14 | 51 | 79 |
| W05 | 5-duygu.docx | `core-05.html` | 130 | 31 | 28 | 45 | 26 |
| W06 | 6-Estetil, sanat ve güzellik.docx | `core-10-estetik-sanat-guzellik.html` | 131 | 61 | 1 | 1 | 68 |
| W07 | 7-Bilim.docx | `core-06-bilim.html` | 140 | 78 | 0 | 0 | 62 |
| W08 | 8-hukuk felsefesi.docx | `core-07-hukuk.html` | 208 | 59 | 3 | 8 | 138 |
| W09 | 9-insan ve toplum.docx | `core-08-insan-ve-toplum.html` | 182 | 41 | 1 | 1 | 139 |
| W10 | 10-Kürdistan'ın toplumsal iletişim yöntemi.docx | `core-09-kurdistan-ortadogu-varlik-tarihi.html` | 364 | 109 | 0 | 3 | 252 |
| W11 | 11- EĞİTİM VE ÖĞRETİM.docx | `core-11-zanistarast-egitim-sistemi.html` | 149 | 48 | 0 | 0 | 101 |
| W12 | 12-EKONOMİ.docx | `core-12-yasam-temelli-ekonomi.html` | 131 | 58 | 0 | 0 | 73 |

W01 satırındaki 262 birim, 261 ana XML paragrafı ve bir dolu dipnottur. Diğer satırlar ana XML paragraflarını gösterir. Her satırın ayrıntısı ilgili `Wxx_PARAGRAF.tsv` dosyasındadır.

**Statülerin anlamı:**

- `literal_equal`: Boşluk düzeni dışında aynı metin.
- `normalized_equal`: Unicode, harf büyüklüğü, tırnak/tire ve boşluk normalizasyonuyla aynı metin. Anlam eşitliğine dair ayrı bilimsel hüküm değildir.
- `exact_substring_or_split`: Kaynak metin bir blok içinde veya bitişik bloklara bölünmüş olarak bulunuyor; kısmi kapsama olabilir, paragrafın bütünüyle eşit olduğu iddia edilmez.
- `changed_candidate`: Değişmiş metin için yalnız **aday** bağlantı. `ambiguous=1`; kesin köken ilişkisi değildir.
- `no_reliable_match`: Tanımlı metinsel ölçütle güvenilir aday bulunmadı. “Silindi”, “uyduruldu”, “yanlış” veya “aynı fikir hiç yok” anlamına gelmez.
- `blank`: Boş Word paragrafı; karşılaştırmadan gizlenmedi.

Fuzzy adaylar için sözcük örtüşmesiyle kısa liste, en fazla dört bitişik hedef blok ve `SequenceMatcher` benzerliği (en az 0,55) kullanıldı. Bu eşik semantik kanıt standardı değildir. Kısa/tekrarlayan metinlerin çoklu karşılıkları ayrıca belirsiz sayılır. Ana metindeki başlıklar ve arayüz metinleri de Core dökümünde tutuldu; sayılar yalnız bilimsel önermelerin sayısı değildir.

## Öncelikli dört metinde elle incelenen kaynak farkları

Dokuz somut Word–Core bağlantısının paragraf ve satır dayanakları [REVIZYON_KARSILASTIRMA.json](REVIZYON_KARSILASTIRMA.json) içinde bulunur.

- **Varlık:** Word P0036'daki atom üçlüsü Core 01 satır 156'da; P0038'deki parçacık/kuvvet karışıklığı satır 246'da yeniden ifade ediliyor. Önceki V1–V2 düzeltmelerine artık Word dayanağı da bağlandı. Kaynak Word P0052'de H/He proton sayıları ters yazılmış; bu cümle başka Core veya Word'e bakılmadan özgün metne özgü konumuyla ele alınmalıdır.
- **Akıl ve Bilgi:** P0016'daki ikinci özne onayı, Core 03 satır 450'de; P0012'deki ortak düzlem koşulu satır 77'de karşılık buluyor. P0292 doğal düzene uygun yaşamı bilgi kaynağına bağlar; Core satır 478'in geçerlilik cümlesi birebir Word alıntısı değildir. Önceki “referans metne eşitlik” eleştirisi için açık kaynak pasajı bu turda da doğrulanmadı.
- **Duygu:** Word P0007'de insanla sınırlama cümlesi Core 05 satır 105'te; P0066'daki içgüdü/akıl cümlesi satır 456'da korunmuş. D1–D2'nin hangi özgün pasajlara dayandığı artık açık.
- **Ekonomi:** Word P0114 toplumsal hizmetlerin ücretsizliğini savunur; Core 12 satır 121 bunu doğuştan hak ve garanti diliyle sunar. Word P0093 yerel/genel meclislerin kendi ekonomisini ve yardımlaşmayı tartışır; Core'daki “kişi başkası için üretir, toplum ihtiyacını karşılar” formülünün birebir Word karşılığı gibi gösterilemez. Mali uygulanabilirlik incelemesi iki sürümün kapsam farkını dikkate almalıdır.

Bu turda yeni bilimsel hükümler üretilmedi veya mevcut makalelere düzeltme uygulanmadı. Düzeltilenler **kaynak erişimi eksikliği, yanlış dosya eşleştirmesi, kopya sayımı riski ve Word'e birebir olmayan Core cümlesi atfetme riski**dir.

## Önceki revizyonlarla bağlantı

Dalın başlangıç sürümündeki **24 Markdown inceleme/kayıt dosyası** baştan sona makineyle tarandı; Core dosyalarına açık atıflar satırlarıyla envanterlendi. Açıkça “Özgün pasaj” diye verilen alıntılar Word metinlerinde arandı. Bu tarama önceki bütün bilimsel kaynakları yeniden doğrulamak değildir.

Önceki T10-1, T10-2 ve T10-3 alıntıları W09'da sırasıyla **P0028, P0055, P0090**; yeni doğru Kürdistan Word'ünde de **P0072, P0113, P0148** içinde bulunuyor. Ortak pasajlar iki bağımsız bilimsel kanıt gibi sayılmamalıdır. Önceki T10 kaydının başlığı/kimliği yeni ekin dosya adı nedeniyle değiştirilmedi.

Varlık ve Duygu için özgün dayanaklar güçlendi; Akıl ve Ekonomi'de sentez cümlesi ile özgün ifade arasındaki farklar görünür kılındı. Bilim, Estetik, Hukuk, İnsan ve Toplum, Eğitim ve Kürdistan Core'larında düşük sözcüğü sözcüğüne eşleşme, bunların sentez niteliğiyle birlikte değerlendirilmelidir. Tematik karşılık, birebir paragraf kökeni kanıtı olarak sunulmadı.

## Okunan dosyalar ve kaynak bütünlüğü

- Seçilmiş 12 ham Word dosyası: [KAYNAK_ENVANTERI.json](KAYNAK_ENVANTERI.json) içindeki `sources` listesi; dosya adı, kaynak kimliği, boyut, SHA-256, XML paragraf sayısı ve eşleşen Drive kopyaları kayıtlıdır.
- Karşılaştırılan 12 Core HTML dosyası ve 24 önceki Markdown kayıt: aynı envanterde `read_files`; her biri sabit başlangıç commit'inden blob SHA ile alınmıştır.
- İki eski JSON kanıt kaydı, üç önceki test betiği, katkı/koruma belgeleri ve iki workflow da getirildi. Önceki testlerin bu turda çalıştırıldığı ileri sürülmez.
- İki kitap derlemesi (`KİTAP İÇİ MALA SAF.docx`, `HEBUNAME CİLT 1 HEBUN.docx`) yalnız bağlayıcının okunabilir metniyle kaynak araması için tarandı. Ham indirme HTTP 403 verdiğinden bunlar için ZIP/hash doğrulaması veya tam paragraf köken analizi yapıldığı söylenmez; ana makale sayımına eklenmedi.
- Gmail'de yalnız ilgili ekleri taşıyan kaynak ileti seçildi; **üç Word eki okundu**. E-posta gönderimi, yanıt veya başka posta değişikliği yapılmadı. Eklerin sınırlı metin önizlemesi yerine iki gerekli özgün ekin tam ham DOCX verisi ayrıştırıldı.

12 seçilmiş kaynak için ham DOCX arşiv bütünlüğü kontrol edildi. Drive kaynaklarında sağlayıcı SHA-256/MD5 ve byte boyutu ile karşılaştırma yapıldı. Gmail'deki Varlık eki Drive özetiyle aynı çıktı; yeni Kürdistan ekinin SHA-256'sı indirilen ham byte'lardan hesaplandı, bağımsız sağlayıcı özeti bulunmuş gibi sunulmadı.

## Testler ve yeniden üretim

- **57 kontrol geçti:** Normalizasyon/HTML ayrıştırma, bölünmüş paragraf, yanlış kısa eşleşmeyi reddetme; bütün kaynaklarda ileri/geri kapsam, referans bütünlüğü ve belirsizlik etiketi; 12 ayrı seçilmiş kaynak özeti ve yanlış adlandırılmış kopyanın ayrılması.
- Dağıtılan `karsilastir.py --self-test` betiğinin **7 testi geçti**, çıkış kodu 0.
- Dokuz elle incelenen Word/Core satır bağlantısının otomatik konum kontrolü geçti.
- Dağıtılan betiğin ürettiği TSV ile bu turdaki dökümün bütün kaynaklar için aynı SHA-256'yı üretmesi ayrıca kontrol edildi; sonuç [TEST_SONUCLARI.json](TEST_SONUCLARI.json) içinde.
- Commit öncesi/sonrası Git ağacı karşılaştırması, yalnız bu yeni dizine dosya eklendiğini ve mevcut blob/modların korunduğunu denetler. Dalın beklenen başını kontrol eden zorlamasız güncelleme kullanılır.

Yeniden üretim için ham Word dosyalarını özel bir yerel dizine indirip araştırma dalını içeren yerel depoda çalıştırın. Betik ağ kullanmaz, kaynağa yazmaz ve mevcut çıktı dizininin üzerine yazmayı reddeder:

```sh
python karsilastir.py --self-test
python karsilastir.py --manifest KAYNAK_ENVANTERI.json --word-dir /private/word-belgeleri --repo /path/to/zanistarast-ai-native-model --output /path/to/yeni-karsilastirma
```

Word dosyaları ada göre değil SHA-256 ile seçilir; yinelenen kopyalar çoğaltılmaz. Core blob'ları sabit commit'ten okunur ve üretilen TSV özetleri envanterle eşleşmeden çıktı yazılmaz.

## Koruma ve sınırlar

Özgün Word dosyaları, Core HTML'ler, önceki revizyonlar, `main`, canlı siteler ve kapalı Science Core v1 değiştirilmedi. Ham özel Word dosyaları depoya yüklenmedi; yalnız kaynak kimlikleri, sınırlı örnekler ve karşılaştırma kayıtları eklendi. Zanistarast-takip deposuna erişilmedi. Yayın, deploy, DOI veya dergi başvurusu yapılmadı.

Paragraf metinlerinin tamamı tarandı; Akıl Word'ündeki gömülü görselin içeriği görsel olarak incelenmedi. Word biçim düzeni ve görsel/denklem köken analizi kapsam dışıdır. Tüm belirsiz adayların uzman tarafından semantik eşlemesi ve bilimsel iddiaların bağımsız doğrulanması açık kalır. Bunlar kaynak bulma/paragraf taramasıyla karıştırılmaz.

Bu rapor önceki “Word belgelerine erişilemedi” ve “eksik 10 hâlâ bulunamadı” durumunu **yeni bulgularla günceller**; eski tarihli dosyalar geçmiş kayıt olarak korunur.
