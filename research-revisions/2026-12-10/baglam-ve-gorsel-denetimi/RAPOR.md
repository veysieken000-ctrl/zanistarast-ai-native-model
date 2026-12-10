# Belirsiz eşleşmeler ve gömülü nesneler — kapanış incelemesi

Tarih: **2026-12-10**. Dal: `research/revision-2026-10`.
Başlangıç commit'i: `b3746989e308d34ceecccb2bc7e4eb82a84ab9cb`.
Bu çalışma önceki paragraf karşılaştırmasının **belirsiz aday kuyruğunu ve gömülü nesne kapsamını** inceler. Özgün kaynaklara veya önceki dökümlere düzeltme uygulanmadı.

## Sonuç ve karar kapsamı

Önceki 6.452 yönlü karşılaştırma kaydında `ambiguous=1` olan **529 kayıt** tek tek karar kaydına alındı. Bunların 523'ü değişmiş metin adayı, altısı aynı metnin birden çok konumda bulunmasıydı. Her kayıt için kaynak/hedef kimlikleri, önceki puan, sözcük düzeyinde bütün değişiklik aralıkları, metin özetleri, gerekçe ve yeni karşılaştırma kararı bulunur.

| Karar | Yönlü kayıt |
| --- | ---: |
| Yalnız yazım/noktalama veya aynı sayının yazılışı | 49 |
| Aynı metin; birden çok konum, tek köken seçilmedi | 6 |
| Doğru bağlama taşınan aday | 3 |
| Yanlış eşleşme olarak reddedilen bağ | 18 |
| Anlam, kavram, iddia gücü veya kapsam değişikliği | 33 |
| Başlık/anahtar sözcük yakınlığı; paragraf kökeni değil | 135 |
| Kısmi yeniden yazım; tam eşdeğerlik kabul edilmedi | 285 |
| **Toplam** | **529** |

Sayılar iki yönlü kayıt sayılarıdır; örneğin aynı değişikliğin Word → Core ve Core → Word karşılıkları iki satır olabilir. Bunlar 529 ayrı bilimsel hata veya 33 bağımsız yeni hata sayısı değildir.

**“İncelendi” ile “anlamı bütünüyle aynıdır” birbirinden ayrıldı.** Yazım farkları için dar, denetlenebilir normalizasyon kullanıldı; diğer kayıtlarda ortak kelimelerden tam semantik eşdeğerlik çıkarılmadı. Üç bağ düzeltildi, 18 yanıltıcı bağ kaldırıldı; başlık benzerlikleri ve kısmi yeniden yazımlar kendi sınırlı statülerinde kapatıldı. Tekil kökeni metinden seçilemeyen tekrarlar zorla tek paragrafa bağlanmadı.

Her kaynak için `W01_BAGLAM_KARARLARI.json`–`W12_BAGLAM_KARARLARI.json` dosyası vardır. **W07'de belirsiz aday yoktur**; boş karar listesi bunun kaydıdır, Bilim metninin tamamının aynen aktarıldığı anlamına gelmez. Önceki `no_reliable_match` kayıtlarına bu turda uydurma bağ eklenmedi.

Yöntem, bütün adaylarda kural tabanlı sözcük/fark denetimi ile **seçilmiş tam bağlam incelemelerini** birleştirir. Bütün cümlelerin bağımsız uzman/filolog tarafından onaylandığı ileri sürülmez. Sonucun teknik anlamı, bütün eski belirsiz adaylara açıklanabilir karşılaştırma statüsü verilmesidir.

## Bağlamla düzeltilen ve reddedilen bağlantılar

- **W01 C0207 → P0129:** “Doğa boyutu iki evreden oluşur” cümlesi, önceki adayda Zihin boyutuna bağlanmıştı. Doğa pasajına taşındı.
- **W01 C0279 → P0156:** “2. Evre: Hüküm” başlığı, farklı bölümdeki “1. Evre: Hüküm” başlığı yerine ahlakın ikinci evresini açıklayan pasaja bağlandı.
- **W01 C0314 → P0176:** “2. Evre: Ahlak” açıklaması, birinci evre hüküm pasajından ayrılıp özgün ikinci evre ahlak paragrafına bağlandı. Bu bağ düzeltmesi, Core'daki her yüklemin kaynakla aynı olduğunu onaylamaz.
- **W09 C0753:** “1. ve 2. Dünya Savaşları” ile “Dünya hayatı” bağlantısı reddedildi. Sözcük benzerliği tarihsel savaşları varoluş evresiyle özdeşleştiremez.
- **W02 C0225:** Uyumdan doğru bilgi çıkaran cümle, çatışmadan olay çıkaran farklı önerme ile aynı kabul edilmedi.
- **W08 C0047:** Fıtrat–hukuk ilişkisi ile ahlak–hukuk ilişkisi başlıkları ayrı kavramları ilişkilendirir.
- İngilizce makale başlığının “Keywords” listesine; devlet/eğitim hakkındaki önermelerin genel “düzen, sistem, varlık” listelerine bağlanması gibi diğer zayıf eşleşmeler de reddedildi.

Reddedilen 18 kaydın `review_targets` alanı boştur; eski aday, `prior_targets` alanında izlenebilirlik için korunur. Düzeltilen üç bağın yeni hedef kimlikleri doğrulandı. Hiçbir karar önceki dosyayı değiştirmez.

## On altı somut anlam ve aktarım farkı

Tam kaynak paragrafları, Core blokları ve gerekçeli **ayrı taslak önerileri** [ANLAM_VE_AKTARIM_FARKLARI.json](ANLAM_VE_AKTARIM_FARKLARI.json) içinde yer alır.

| Bulgu | Özgün Word | Core dayanağı | Fark |
| --- | --- | --- | --- |
| F01 | W01 P0036 | `core-01.html` C0034, satır 155 | Duyu, duyguya dönüştürülmüş |
| F02 | W02 P0056 | `core-03.html` C0045, satır 220 | Gözlenebilir durum, temel kanuna yükseltilmiş |
| F03 | W02 P0206 | `core-03.html` C0198, satır 810 | Olası sınıflama, kategorik sınıflamaya dönüşmüş |
| F04 | W03 P0055 | `core-04.html` C0037, satır 222 | Özgürlüğün olumsuzlanma kapsamı değiştirilmiş |
| F05 | W03 P0017 | `core-04.html` C0024, satır 151 | Amaç, yükümlülüğe dönüşmüş |
| F06 | W03 P0065 | `core-04.html` C0046, satır 284 | Maddi imkânsızlık gerekçesi eklenmiş |
| F07 | W04 P0189 | `core-02.html` C0178, satır 894 | Din–yasa otorite ayrımı silinmiş |
| F08 | W05 P0030 | `core-05.html` C0031, satır 174 | Özne ile öz terimleri yer değiştirmiş |
| F09 | W05 P0031 | `core-05.html` C0035, satır 202 | Zemin metaforu, yürütücü role dönüşmüş |
| F10 | W05 P0051 | `core-05.html` C0058, satır 326 | Yeni düzende, yerli düzende olmuş |
| F11 | W05 P0057 | `core-05.html` C0070, satır 377 | Yargılayan–yargılanan hiyerarşisi kaymış |
| F12 | W05 P0062 | `core-05.html` C0082, satır 427 | Üçlü bileşimde RNA çıkarılmış ve duyu değişmiş |
| F13 | W05 P0066 | `core-05.html` C0090, satır 459 | Baskılama, başkalaşmaya dönüştürülmüş |
| F14 | W05 P0123 | `core-05.html` C0165, satır 730 | Sahiplik, yatkınlık savına dönüştürülmüş |
| F15 | W08 P0082 | `core-07-hukuk.html` C0229, satır 1031 | Meşrutiyet ve meşruiyet otomatik eşitlenemez |
| F16 | W08 P0197 | `core-07-hukuk.html` C0276, satır 1195 | Hukuk ilişkisi, hüküm ilişkisine dönüşmüş |

Öne çıkanlar:

- **Varlık:** Zihinsel üçlüde “duyu” yerine “duygu” yazılmış. İki teknik terim eşanlamlı kabul edilmedi.
- **Akıl ve Bilgi:** “Gözlenebilir durum” ifadesi “gözlenen temel kanun” yapılmış; “ayrılabilir” de “ayrılır” biçimine kesinleştirilmiş. Bu, bilimsel kanıt üretilmiş olduğu anlamına gelmez.
- **Etik:** Amaç, görev yükümlülüğüne çevrilmiş; özgürlüğün olumsuzlanma kapsamı değişmiş; maddi imkânsızlık gerekçesi özgün kısa cümleye eklenmiş.
- **Yönetim:** “Dinin yasaları” ifadesi genel “yasanın kuralları”na dönüştürülmüş; otorite kaynağı farklılaşmış.
- **Duygu:** “Öznede → özde”, “yeryüzüdür → yürütücüdür”, “yeni → yerli”, “baskılar → başkalaşır” değişimleri ve yargılayan/yargılanan rolündeki kayma ayrı ele alındı. DNA–RNA–protein üçlüsünde RNA'nın çıkarılması da kaydedildi.
- **Hukuk:** “Meşrutiyet/meşruiyet” olası yazım sorunu diye otomatik geçilmedi; yazar niyeti bilinmeden kesinleştirilemez. Ahlak–hukuk başlığının ahlak–hüküm başlığına dönüşmesi ayrıca gösterildi.

Bunlar **kaynak sadakati ve sürümler arası anlam farklarıdır**. Her iki sürümde ortak kalan iddiaların bilimsel geçerliliği bu karşılaştırmayla onaylanmaz. Cinsiyet/zekâ veya boyutlar hakkındaki önermeler de yalnız korunmuş oldukları için bilimsel gerçek sayılmaz. Yeni öneriler sadece ayrı bulgu dosyasındadır; Word veya Core metnine uygulanmış değildir.

## Gömülü nesneler: bilimsel resim bulunmadı

**12 ham DOCX dosyasının tamamı**, sabit SHA-256 ve ZIP bütünlüğü kontrolüyle yeniden okundu. Ana metin yanında üstbilgi, altbilgi, dipnot ve diğer **101 Word XML parçası**, paket dosya adları ve ilişki kayıtları tarandı.

- `word/media`, gömülü grafik, diyagram ve OLE içeriği: **0**.
- Resim/grafik ilişkisi ve harici resim bağı: **0**.
- `w:drawing` ve `w:object`: **0**.
- `w:pict`: **4**; hepsi **W02 / Akıl** dosyasında.
- VML `shape/rect` örneği: **5**; hepsi metinsiz sayfa düzeni öğesi.

Önceki raporda ana metindeki tek `w:pict` kaydı görsel olarak açık bırakılmıştı. Bütün paket taraması, ayrıca üstbilgide üç kapsayıcı daha buldu:

| Konum | Nesne | İnceleme sonucu |
| --- | --- | --- |
| `word/document.xml`, P0067 | “Otomatik Şekil 13”, 40,35 × 34,75 pt | Sayfa numarası galerisine bağlı boş metin kutusu; dolgu ve şekil çizgisi kapalı. Boş paragrafın üst/alt kenarlıkları var. Bilimsel resim veya veri yok. |
| `word/header1.xml`, paragraf 2 | AutoShape 4 | `#31849b` renkli yatay üstbilgi çizgisi; metin ve grafik verisi yok. |
| Aynı üstbilgi grubu | Rectangle 470 | Dolgusuz/çizgisiz, metinsiz dikdörtgen. |
| Aynı üstbilgi | Dikdörtgen 471 ve 472 | Sağ/sol kenar süsleri; dolgu `#4bacc6`, çizgi `#4f81bd`; metin yok. |

Eski iç çizgi önbelleğindeki `drs/connectorxml.xml` yalnız XML bildirimi içeren **57 byte** bir parça olduğundan ayrıştırma uyarısı verdi. Uyarı saklanmıştır. Gerçek çizginin geometri ve rengi dış VML'de bulunduğu için bundan kayıp bilimsel grafik sonucu çıkarılmadı.

[Gömülü nesne envanteri](GOMULU_NESNE_ENVANTERI.json) tüm dosyaların sonuçlarını içerir. [XML'den şematik önizleme](W02_SUS_NESNELERI.svg) renk ve ölçü bilgileriyle oluşturulup görsel olarak incelendi. Bu, **özgün Word ekran görüntüsü veya Word yerleşim motorunun birebir çıktısı değildir**; açıklama ve kılavuz kutuları denetim için eklenmiştir.

Bu nedenle Core'a taşınmamış bir bilimsel resim, etiket veya grafik verisi bu 12 Word'de saptanmadı. Metinsiz sayfa süsleri bilimsel içerik gibi sayılmadı.

İncelenen 12 Core kaynak dosyasında da `img/svg/canvas` öğesi yoktur. **120 `pre` metin bloğu** vardır; bunlar raster resim değil, önceki metin dökümüne dahil edilen yazı/şema bloklarıdır. Bu tespit canlı sitenin tüm arayüz varlıkları için bir tarama değildir.

## Okunan kaynaklar ve kontroller

- 12 ham Word: Önceki kaynak envanterindeki dosyalar; byte özetleri bu turda yeniden eşleştirildi.
- 12 Core HTML: Sabit başlangıç commit'inde aynı blob kimliklerini taşıyan kaynaklar ve aday bağlamları.
- Önceki 12 TSV, kaynak envanteri, karşılaştırma betiği, rapor ve diğer karşılaştırma kayıtları: Değişmeyen blob kimlikleriyle kullanıldı.
- Akıl belgesinin üstbilgi, boş metin kutusu, VML geometri/renk bilgileri ve iç çizim önbellekleri ayrıca okundu.

[TEST_VE_OKUMA_KAYDI.json](TEST_VE_OKUMA_KAYDI.json) dosyasında **18 gerçek-korpus karar kontrolü, 12 gömülü nesne/SVG kontrolü ve dağıtılan betiğin 7 testi** kayıtlıdır. Türkçe I/İ/ı/i ayrımı için betik testi ilk denemede eksik normalizasyonu yakaladı; düzeltildi ve bütün kararlar yeniden hesaplandı. Önceki paragraf dökümü değiştirilmedi.

Kontroller; 529 kaydın eksiksiz ve tekil kapsanmasını, bütün hedef kimliklerinin varlığını, yanlış bağların kaldırılmasını, düzeltme konumlarını, sözcük farklarının eksiksiz kaydını, 16 bulgunun kaynak yerlerini, korunmuş dosya özetlerini ve çizim kapsamını sınar. Bilimsel deney, bağımsız uzman onayı veya uygulama/API testi değildir.

Yeniden üretim: [denetim.py](denetim.py), standart Python kütüphanesiyle çalışır; ağ kullanmaz, kaynaklara yazmaz ve mevcut çıktı dizininin üzerine yazmayı reddeder. Word dosyalarını SHA-256 ile seçer; Core/TSV'yi sabit commit'ten okur:

```sh
python denetim.py --self-test
python denetim.py --repo /path/to/zanistarast-ai-native-model --word-dir /private/word-belgeleri --output /path/to/yeni-denetim
```

## Koruma ve tamamlanma sınırı

Bu turda yalnız yeni `baglam-ve-gorsel-denetimi` dizinine kayıtlar eklendi. Özgün Word, Core HTML, önceki revizyonlar ve paragraf dökümleri, `main`, canlı siteler ve kapalı Science Core v1 değiştirilmedi. Zanistarast-takip deposuna erişilmedi; yayın, DOI, dergi başvurusu veya e-posta gönderimi yapılmadı. Ana makale sayısı **12** olarak korundu; kopyalar ayrı sayılmadı.

İstenen belirsiz aday ve gömülü nesne karşılaştırması **bu kapsamla tamamlandı**. Tam semantik eşdeğerlik kanıtlanmayan yerler eşdeğer sayılmadan, nedenleriyle kayıt altına alındı. Tarihsel tekil yazım kökeni ve yazarın niyeti metinden belirlenemediğinde kesinleştirilmedi; bunlar bilimsel doğrulama veya bağımsız filolojik onay yapılmış gibi sunulmadı.
