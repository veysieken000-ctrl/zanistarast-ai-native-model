# Materyalên lêkolînê
## Dubarekirina rewşên dabeşkirina Mabûn ên bi şert

**Veysi yê MALA SAF — A25 v04-ku-t01. CC BY 4.0.** DOI ya metna resen (v04-p01): [10.5281/zenodo.25025838](https://doi.org/10.5281/zenodo.25025838).

Hemû mînak sentetîk in. Ew têkiliyên bi şert ên hesabgirî, dabeşkirin, guncaniya fizîkî, dem û destûrê lêdikolin. Ne çavdêriyên ji nifûsekê ne û ne jî pêşbîniya serkeftina saziyê ne.

## 1. Çavkanî û xebitandin

Model.py ya pêvekirî pêkanîna Python a xebitandinbar e. Wê di peldankeke vala ya kar de tomar bikin û python3 model.py bixebitînin. Hawîrdora tomarkirî Python 3.12.16, NumPy 2.3.5 û SciPy 1.17.0 e. Optimîzasyon scipy.optimize.linprog bi HiGHS bi kar tîne.

Çavkanî synthetic-results.json, synthetic-ledger.csv, income-sensitivity.json, space-time-results.json û parçeyên tabloyan li wê peldankê dinivîse. Her çar pelên hejmarî yên pêşkêşkirî di hawîrdora tomarkirî de bayt bi bayt dîsa hatin hilberandin.

Prosedura dabeşkirinê çar bernameyên xêzî yên li pey hev bi kar tîne: rêjeya herî kêm a pêkanînê herî mezin bike; li wê rêjeyê pêkanîna rêjeyî ya giştî herî mezin bike; li wê astê lêçûna xizmetê herî kêm bike; û alîkariyên fona hevpar herî kêm bike. Balansên meclîsan û fona hevpar ji serdemekê bo ya din tên veguhestin. Nepêkaniya dayîna sabît senaryoyê disekinîne û wekî dabînkirina serkeftî ya bê xizmet nayê nirxandin.

## 2. Ketinên bingehîn

**Tablo S1. Çar hesabên sentetîk ên xizmetê**

| Ketin | Perwerdehî | Tenduristî | Plansazî | Xwarin |
|---|---:|---:|---:|---:|
| Yekîneyên hewcedariyê | 20 | 20 | 20 | 20 |
| Dahata dabeşkirinbar | 120 | 90 | 70 | 110 |
| Lêçûna sabît a xizmetê | 60 | 45 | 35 | 50 |
| Lêçûna guherbar a yekîneyê | 2 | 2 | 1.5 | 2 |
| Rezerva destpêkê ya meclîsê | 10 | 10 | 10 | 10 |
| Beşa fona hevpar | 10% | 10% | 10% | 10% |

Şeş serdem tên plan kirin. Rezerva destpêkê ya fona hevpar 20 ye. Dabînkirina tam di her serdemê de 340 lêçûn dike, li hember dahata bingehîn 390. Meblagên pereyî yekîneyên hesabgiriyê yên xeyalî bi hêza kirînê ya sabît in; xizmet yekîneyên dabeşkirinbar in. Ev çar hesab qadên xizmetê ne, ne çar meclîsên sereke yên zêde ne.

## 3. Tomarên senaryo û encaman

Heft rewşên budçeyê rewşa bingehîn; windahiya 80% a dahata perwerdehiyê di serdema 3 de; windahiyên berdewam ên 50% û 60% ên hemû dahatan; pakêta perwerdehiyê ya herêmî ya neguncan; hînkirina gerok a guncan bi lêçûna yekîneyê 3; û pakêteke guncan a bê kapasîteya mamostetiyê lêdikolin.

Synthetic-ledger.csv di her serdema pêkan de rêzek ji bo her meclîsê û dema senaryo disekine tomareke eşkere ya têkçûnê digire nav xwe. Synthetic-results.json ketin, encamên çareserker, balans û kontrolên hundirîn diparêze. Income-sensitivity.json 17 pirkerên dahatê ji 0.4 heta 1.2, bi her du sînoran re, digire nav xwe. Space-time-results.json neh rewşên du cih/du dîrokan an destûrê digire nav xwe ku bi hejmartina cuda hatine kontrolkirin.

Çar berawirdên sereke yên cihê budçeyan sînorker nakin. Ew veguhestina di heman serdemê de, rêwîtiya yek serdemî, nebûna rêya girêdanê û zêdekirina yek yekîneya herêmî di dîroka yekem de cuda dikin. Rewşên destûrê şertên dayî yên xwedîtî, Ahlak û Hukmê wekî ketinên modelê lêdikolin.

## 4. Kontrol çi diyar dikin

Çavkanî 1,024 rewşên biçûk ên pêkaniya pereyî ya du meclîsan, 60 rewşên rezervê di kêmasiya sabît de, hesabgirî û sînorên kapasîteyê yên senaryoyan û neh rewşên dabeşkirinê yên bi hejmartina cuda hatine vekolîn kontrol dike.

Ev kontrolên matematîkî û nermalavê yên hundirîn in. Ne hakemtiya derveyî ne û ne jî verastkirina ezmûnî ya qaîdeyên xwedîtî an meclîsan ên pêşniyarkirî ne. Hejmartina cuda ya di heman pêvajoya lêkolînê de hebûna zanayekî duyemîn ê serbixwe îspat nake.

## 5. Sînor û bikaranîna berpirsiyar

Dabeşkirinên karsaziyan ketinên sentetîk ên ji derveyî modelê hatine diyarkirin in. Dahata hilberîner, biha, stokên ekolojîk û tevgera mirovan nayên texmînkirin. Garantiyên sazî bi dahat, kapasîteya fizîkî, dem û rezervên azad ên berdest sînorkirî dimînin.

Kod rewşên taybet ên diyarkirî yên çarçoveya makaleyê çareser dike. Ew aboriyeke tevahî, modelekî hevsengiya giştî, pergaleke ekolojîk a dînamîk an pêşerojeke neçar çareser nake.

Bikaranîna nû divê nîşandana nivîskar, lîsansa CC BY 4.0, guhertoya çavkaniyê, statûya daneyên sentetîk û cudahiya di navbera matematîka bi şert û performansa dîtî de biparêze. Ev weşana v04 DOI yeke nû ya tescîlkirî îdia nake. Wergera Kurmancî bi alîkariya AI hatiye amadekirin; pejirandina dawî ya mirovî ya wergerê nehatiye tomarkirin û werger DOI ya cûda nagire.
