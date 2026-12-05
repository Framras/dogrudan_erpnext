# dogrudan_erpnext

GİB ile Doğrudan Entegrasyon; [trebelge](https://github.com/Framras/trebelge) üzerine kurulur.
Entegratörle gönderen şirketlerin bu uygulamaya ihtiyacı yoktur.

## Doğrudan Entegrasyon (e-Fatura'yı GİB'e kendiniz göndermek)

Entegratör seçimi değildir: **TR GIB eBelge Company Settings → Doğrudan Entegrasyon** bölümünde
belge türü başına açılır. Açılan tür GİB'e doğrudan gider; diğerleri seçili Entegratörle
gitmeye devam eder (ör. e-Fatura doğrudan, e-Arşiv İzibiz ile). e-Fatura gönderilir ve alınır
(posta kutusu, aşağıda); KABUL/RED her iki yönde çalışır. İrsaliyeden (Delivery Note) e-İrsaliye de
doğrudan gönderilir ve alınır; İrsaliye Yanıtı her iki yönde çalışır.

- **Ön koşullar (GİB):** GİB'e Doğrudan Entegrasyon başvurusu (BİS Raporu, Test Tanım Formu),
  sabit Türkiye IP'si, güvenilir SSL sertifikası; GİB yalnız formda bildirilen IP'den gelen
  çağrıyı kabul eder. Test bitince Canlı Tanım Formu (canlı IP test IP'sinden farklı olmalı).
- **Ayarlar:** "e-Fatura Doğrudan Entegrasyonla" ve **GİB Ortamı** (Test / Canlı). Sunucu İmzası,
  e-Fatura Gönderici Etiketi (GB) ve e-Fatura Posta Kutusu Etiketi (PK) dolu olmalı.
- **Gönderim:** onaylanmış bir e-Fatura'da **e-Belge → GİB'e Doğrudan Gönder**. Fatura ilk kez
  gönderilirken numarasını (GİB Portal'daki kuralla, seriden) ve ETTN'sini alır; numara Fatura No
  alanına yazılır. Fatura arka planda GİB XSD ve şematronla denetlenir, mali mühürle imzalanır,
  zarfa konur ve GİB'e iletilir. İmzalı XML ve PDF e-Belge Arşivi'nde kilitli saklanır.
  e-Belge gönderimine kapalı belgede (**e-Belge Gönderimine Kapalı** işaretli ya da açılış faturası)
  düğme çıkmaz; gönderilmek istenirse numara verilmeden reddedilir.
- **Takip:** **TR GIB Dogrudan Gonderim** listesi; her faturanın durumu ve GİB durum kodu. Durum
  10 dakikada bir GİB'den sorulur: **1300** → Tamamlandı; GİB hata kodu (11xx, 1215, 1230) →
  Hata. Hatalı fatura düğmeyle **aynı numara ve ETTN** ile yeni bir zarfta yeniden gönderilir.
- Yanıtı kaybolan bir gönderim yeniden denendiğinde GİB zarfı tanırsa (2001) fatura ikinci kez
  gönderilmez, takip edilir.
- e-Fatura doğrudan gönderilirken GİB Portal paketi hazırlanmaz.
- **Posta kutusu (alma):** GİB'e Tanım Formunda bildirilecek adres
  `https://<site>/api/method/dogrudan_erpnext.postbox.efatura`. Yalnız GİB'in IP'leri çağırabilir: site
  ayarına `"trebelge_gib_ips": ["<GİB IP'si ya da ağı>", …]` yazılır (boşsa her çağrı reddedilir;
  değiştirdikten sonra web sunucusunu yeniden başlatın). Ters vekil sunucu (nginx) arkasında
  `X-Forwarded-For` başlığını vekil sunucu yazmalıdır, dışarıdan geleni değil.
- **Gelen zarflar:** **TR GIB Gelen Zarf** listesi. GİB'in teslim ettiği her zarf saklanır ve
  arka planda denetlenir: zarf ve GİB şeması, her faturanın imzası (GİB imzayı denetlemez),
  şematron, alıcının posta kutusu etiketi ile VKN'si. Geçen faturalar UBL TR Invoice olarak
  kaydedilir. GİB'e sistem yanıtı gider: **1200** ya da hata kodu (ör. 1177 geçersiz imza, 1181
  adres bulunamadı); tek bir hatalı fatura bütün zarfı geçersiz kılar. Yanıt iletilemezse 10
  dakikada bir yeniden denenir.
- Gönderdiğimiz faturalara alıcıdan gelen sistem yanıtı (1200) kaydı **Tamamlandı** yapar.
- **Alıcının yanıtı (KABUL / RED):** ticari faturaya alıcının uygulama yanıtı gönderici birimimize
  (GB) gelir. İmzası ve şematronu denetlenir; yalnız faturayı gönderdiğimiz müşterinin (VKN)
  yanıtı ve faturaya gelen **ilk** yanıt geçerlidir. **TR GIB Dogrudan Gonderim** kaydında **Yanıt**,
  açıklaması ve zamanı görünür; yanıt belgesi kayda eklenir. Gönderim durumu değişmez.
- **e-İrsaliye:** ayarlarda "e-İrsaliye Doğrudan Entegrasyonla" seçilir; e-İrsaliye Gönderici
  Etiketi (GB) ve e-İrsaliye Posta Kutusu Etiketi (PK) dolu olmalı. Onaylı irsaliyede
  **e-İrsaliye → GİB'e Doğrudan Gönder**: numara serinin sırasıyla **İrsaliye No** alanına yazılır,
  imzalanıp aynı zarf ve web servisiyle gönderilir; durum aynı **TR GIB Dogrudan Gonderim**
  listesinde izlenir. e-İrsaliye kullanıcısı olmayan müşteriye giden irsaliye GİB'in sanal
  alıcısına gider. Stok Hareketinden düzenlenen e-İrsaliye Entegratörle gider; iade irsaliyesi
  e-İrsaliye olarak gönderilmez.
- **Gelen e-İrsaliye:** e-İrsaliye posta kutusuna (PK) gelen irsaliye denetlenip **TR GIB Gelen
  Irsaliye** listesine (menüde "Gelen Doğrudan İrsaliyeler") düşer; satırlar tamamı kabul edilmiş
  olarak gelir. Satırlarda kabul / eksik / red / fazla miktarları girip **İrsaliye Yanıtı Gönder**:
  yanıt **İrsaliye Yanıtı** serisinden numaralanır, imzalanıp PK'mızdan gönderenin GB etiketine
  gider. Süre fiili sevk tarihinden itibaren **7 gün**dür. Gönderilemezse ya da GİB zarfı
  reddederse irsaliye yeniden **Alındı** olur; aynı numara ve ETTN ile tekrar gönderilir.
  **Alış İrsaliyesi Taslağı** satırlardaki kalem ve miktarlarla taslak alış irsaliyesi oluşturur
  (reddedilen miktar varsa red deposu sorulur).
- **Müşterinin İrsaliye Yanıtı:** gönderdiğimiz e-İrsaliyeye müşterinin yanıtı GB'mize gelir;
  **TR GIB Dogrudan Gonderim** kaydında **Yanıt** (KABUL, RED ya da KISMİ KABUL) ve toplam
  miktarlar görünür, yanıt belgesi kayda eklenir. İlk yanıt geçerlidir.
- **e-Arşiv:** ayarlarda "e-Arşiv Doğrudan Entegrasyonla" seçilir (Sunucu İmzası gerekir). Onaylı
  e-Arşiv faturada **e-Belge → GİB'e Doğrudan Gönder**: fatura e-Arşiv serisinin sırasıyla
  numaralanır, imzalanır ve kayda eklenir; durum **Düzenlendi** olur (GİB'e gönderilmez). Alıcının
  e-postası varsa (gönderim şekli ELEKTRONİK) imzalı XML ve PDF arka planda e-postayla gider; kayıtta
  **E-posta Gönderildi** görünür. Her gece 00:15'te, biten günlerin düzenlenmiş e-Arşiv faturaları
  için şirket ve gün başına bir **TR GIB e-Arsiv Raporu** (menüde "e-Arşiv Raporları") hazırlanır:
  GİB'in e-Arşiv raporu XML'i, GİB şemasıyla denetlenip rapora eklenir. Raporda her faturanın
  imzalı XML'inin adresi (faturaUrl) yer alır; GİB bu adresten faturayı indirebilir, bu yüzden site
  internetten erişilebilir olmalıdır. Rapor mali mühürle ve zaman damgasıyla imzalanır: ayarlarda
  **Zaman Damgası** bölümüne servisin adresi (RFC 3161) ve, istiyorsa, kullanıcı adı ile şifresi
  girilir. Mali mühür şirketin VKN'sine ait olmalıdır. İmza GİB'in istediği arşiv imzasıdır
  (XAdES-A): mühürün sertifika zinciri ve güncel iptal listeleri (CRL) sertifikadaki adreslerden
  alınıp imzaya eklenir, üstüne ikinci bir zaman damgası basılır; sunucu bu adreslere
  erişebilmelidir. Mühür iptal edilmişse rapor imzalanmaz. Hazırlanan rapor 10 dakika içinde GİB'in
  e-Arşiv servisine gönderilir (istek de aynı mali mühürle imzalanır; ortam ayarlardaki **GİB
  Ortamı**) ve durumu 10 dakikada bir sorulur: GİB işleyince rapor ve faturaları **Tamamlandı**
  olur. GİB raporu reddederse rapor **Hata** olur, hata kodu ve açıklaması raporda görünür;
  faturaları bir sonraki gecenin raporuna girer. GİB'e ulaşılamazsa gönderim tekrar denenir.
  **İptal:** düzenlenmiş e-Arşiv faturanın satış faturası ERPNext'te iptal edilince kayda **İptal
  Tarihi** yazılır; fatura, iptal gününün raporunda "faturaIptal" olarak bildirilir (aynı gün
  düzenlenip iptal edilen fatura aynı raporda hem düzenlenmiş hem iptal olarak yer alır). Kayıtta
  **İptal Raporu**, raporda **İptal Sayısı** görünür. Henüz düzenlenmemiş (kuyruktaki) faturanın
  iptali bildirilmez. Şimdilik yalnız GİB test ortamı tanımlıdır (canlı adresi GİB izin verince
  eklenir); o zamana kadar canlıda açmayın.
- **Gelen faturalar:** posta kutusundan geçen her fatura **TR GIB Gelen Fatura** listesine
  (menüde "Gelen Doğrudan Faturalar") düşer. **Alış Faturası Taslağı** düğmesi, gönderenin VKN'sine
  sahip tedarikçiyle taslak alış faturası oluşturur.
- **Yanıtımız (KABUL / RED):** ticari faturada **Yanıt → Kabul Et / Reddet** (red için gerekçe
  zorunlu). Yanıt faturanın alınmasından sonra **8 gün** içinde verilir; Sunucu İmzası ile
  imzalanıp posta kutumuzdan (PK) gönderenin GB etiketine gönderilir. Gönderilemezse ya da GİB
  zarfı reddederse fatura yeniden **Alındı** olur ve hata **Yanıt Hatası** alanında görünür.
