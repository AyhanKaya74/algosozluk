# Yapay Zekâ Kullanım Kaydı

Bu projede geliştirme sürecini planlamak, Flask/SQLite altyapısını kurmak, canlı arama ve mobil uyumlu arayüzü oluşturmak için **GitHub Copilot (Codespaces)** kullanılmıştır.

---

## Kullanılan Promptlar

### Prompt 1 – Proje Planı ve Klasör Yapısı
- **Tarih:** 21.12.2026
- **Araç:** GitHub Copilot (Codespaces Chat)
- **Amaç:** Şartnameye uygun klasör yapısını, 6 sayfalık mimariyi ve kabul ölçütlerini planlamak.
- **Prompt Tam Metni:**
  > BPR201 final projem için "AlgoSözlük" (Bilgisayar Bilimleri Kavram ve Algoritma Sözlüğü) adlı dinamik bir web sitesi geliştireceğim. Python, Flask ve SQLite kullanarak proje klasör ve dosya yapısını planla. Ana klasörde app.py, schema.sql, seed.py, README.md, AI_NOTLARI.md, TEST_NOTLARI.md dosyaları ile data/, screenshots/, templates/ ve static/ klasörleri yer alacak. templates/ içinde ortak şablon base.html ile birlikte 6 sayfa (index.html, icerikler.html, ekle.html, hakkinda.html, kategoriler.html, kaynaklar.html) bulunacak. Veritabanında 'icerik' tablosu (id, baslik, aciklama, bilgi, olusturma) olacak; GET /api/icerikler ve POST /api/icerikler uçları çalışacak. Dosya yapısını ve kabul ölçütlerini özetle.
- **Alınan Yanıtın Özeti:** Dosya ağacı, veritabanı sütunları ve her sayfanın sorumluluklarını içeren bir mimari plan oluşturdu.
- **Karar ve Gerekçe:** **Kabul edildi.** Şartnamedeki önerilen Flask yapısına ve teslim kontrol listesine birebir uyuyordu.

### Prompt 2 – Veritabanı Şeması ve 9 Kartlık Başlangıç Verisi
- **Tarih:** 21.12.2026
- **Araç:** GitHub Copilot (Codespaces Chat)
- **Amaç:** SQLite şemasını (`schema.sql`) ve 9 özgün kavramı yükleyen `seed.py` dosyasını oluşturmak.
- **Prompt Tam Metni:**
  > Proje kök dizinindeki schema.sql ve seed.py dosyalarını oluştur. schema.sql içinde eğer yoksa 'icerik' tablosunu (id INTEGER PRIMARY KEY AUTOINCREMENT, baslik TEXT NOT NULL, aciklama TEXT NOT NULL, bilgi TEXT, olusturma TEXT DEFAULT CURRENT_TIMESTAMP) oluşturan SQL kodu yer alsın. seed.py dosyası ise data/ klasörünü oluşturup data/site.db SQLite veritabanına bağlansın, schema.sql dosyasını çalıştırsın, tablodaki eski kayıtları temizleyip bilgisayar bilimleri ve algoritmalarla ilgili 9 farklı özgün kavramı (baslik, aciklama, bilgi) eklesin. Kodların içine Türkçe açıklama satırları ekle.
- **Alınan Yanıtın Özeti:** Tablo oluşturan SQL kodu ile `sqlite3` kullanarak 9 kavram ekleyen `seed.py` üretildi.
- **Karar ve Gerekçe:** **Kabul edildi.** `seed.py` her çalıştırıldığında aynı kayıtların çoğalmaması için önce temizleme yapılması veri tutarlılığı sağladı.

### Prompt 3 – Flask Sunucusu ve API Uçları
- **Tarih:** 21.12.2026
- **Araç:** GitHub Copilot (Codespaces Chat)
- **Amaç:** 6 HTML sayfasının rotalarını ve GET/POST API uçlarını (`app.py`) yazmak.
- **Prompt Tam Metni:**
  > Proje kök dizinindeki app.py dosyasını Python ve Flask kullanarak oluştur. Uygulama data/site.db SQLite veritabanına bağlansın ve başlangıçta yoksa schema.sql dosyasını çalıştırarak tabloyu oluştursun. Şu HTML rotalarını tanımla: '/' (index.html - veritabanındaki toplam içerik sayısını şablona göndersin), '/icerikler' (icerikler.html), '/ekle' (ekle.html), '/hakkinda' (hakkinda.html), '/kategoriler' (kategoriler.html - içeriklerin 'bilgi' alanına göre kategori dağılımını göndersin) ve '/kaynaklar' (kaynaklar.html). Ayrıca iki REST API ucu yaz: 1) GET /api/icerikler (tüm kayıtları id azalan sırada JSON döndürsün), 2) POST /api/icerikler (JSON veya form verisinden baslik, aciklama, bilgi alanlarını alsın; baslik veya aciklama boşsa 400 durum kodu ve Türkçe hata mesajı döndürsün, geçerliyse veritabanına kaydedip 201 döndürsün). Kodların içine Türkçe açıklama satırları ekle.
- **Alınan Yanıtın Özeti:** Flask rotaları, SQLite bağlantı fonksiyonu ve JSON dönen API uçları oluşturuldu.
- **Karar ve Gerekçe:** **Kabul edildi.** Boş başlık kontrolü ve 400 yanıtı şartnamedeki T9 testi için gerekliydi.

### Prompt 4 – Ortak Şablon ve 6 HTML Sayfası
- **Tarih:** 21.12.2026
- **Araç:** GitHub Copilot (Codespaces Chat)
- **Amaç:** Jinja2 miras yapısıyla ortak menüye sahip `base.html` ve 6 alt sayfayı oluşturmak.
- **Prompt Tam Metni:**
  > templates/ klasörü içindeki 7 HTML dosyasını (base.html, index.html, icerikler.html, ekle.html, hakkinda.html, kategoriler.html, kaynaklar.html) Türkçe olarak oluştur. base.html ortak tasarım şablonu olsun, static/style.css ile static/script.js dosyalarını bağlasın ve tüm sayfalarda aynı kalan üst menüyü içersin (Ana Sayfa, İçerikler, Kategoriler, Ekle, Kaynaklar, Hakkında). 1) index.html: 'AlgoSözlük' başlığı, hedef kitle cümlesi ('Programlamaya yeni başlayan öğrenciler ve teknik kavramları hızlıca tekrar etmek isteyen geliştiriciler.'), kısa tanıtım, veritabanındaki toplam kavram sayısı ve İçerikler sayfasına giden buton. 2) icerikler.html: Label'lı bir arama kutusu, sonuç sayacı, 'Temizle' düğmesi, boş sonuç mesajı alanı ve kartların JavaScript ile yükleneceği kapsayıcı div. 3) ekle.html: Label'lı 'Kavram Başlığı', 'Açıklama' ve 'Kategori / Karmaşıklık Bilgisi' alanlarından oluşan form, hata/başarı mesajı alanı ve kaydet butonu. 4) hakkinda.html: AlgoSözlük konusunu seçme gerekçesi ve sitenin ziyaretçiye nasıl yardımcı olduğu. 5) kategoriler.html: Kavramların alanlarına göre özet dağılımı ve açıklamaları. 6) kaynaklar.html: Bilgisayar bilimleri ve algoritma öğrenimi için önerilen 5 temel çalışma kaynağı.
- **Alınan Yanıtın Özeti:** Tüm sayfalar `{% extends 'base.html' %}` kullanarak ortak menüyü paylaştı ve erişilebilir `label` etiketleri eklendi.
- **Karar ve Gerekçe:** **Kabul edildi.** Ortak menünün tek dosyadan yönetilmesi bakım ve tutarlılık sağladı.

### Prompt 5 – JavaScript Canlı Arama ve Form Gönderimi
- **Tarih:** 21.12.2026
- **Araç:** GitHub Copilot (Codespaces Chat)
- **Amaç:** `fetch` ile API'den veri çekme, canlı başlık filtresi ve API'ye yeni kayıt gönderme işlevlerini yazmak.
- **Prompt Tam Metni:**
  > static/script.js dosyasını oluştur. Bu dosya iki farklı sayfada hatasız çalışmalı: 1) icerikler.html sayfasındayken sayfa açıldığında GET /api/icerikler ucundan tüm kayıtları bir kez fetch ile çekip bellekte bir dizide tutsun ve kartlar (başlık, açıklama, bilgi) halinde ekrana yazdırsın. Arama kutusuna her harf yazıldığında (input event listener) yalnızca kart başlıklarını filtrelesin; arama büyük/küçük harf duyarsız olsun ve baştaki/sondaki boşlukları (.trim()) yok saysın. Sonuç sayacı eşleşen kart sayısını anlık güncellesin. Eşleşme yoksa boş sonuç mesajı görünsün. Temizle düğmesine basıldığında veya kutuya yalnızca boşluk yazıldığında tüm kartlar geri gelsin. 2) ekle.html sayfasındayken form gönderildiğinde (submit event listener) sayfanın yenilenmesini engellesin. Başlık veya açıklama alanı boşsa (.trim()) sunucuya istek atmadan kırmızı hata mesajı göstersin. Doluysa POST /api/icerikler ucuna JSON olarak göndersin; başarılı olursa (201) yeşil başarı mesajı gösterip formu temizlesin, sunucudan 400 veya başka bir hata dönerse dönen hata mesajını ekranda göstersin. Kodlara Türkçe açıklama satırları ekle.
- **Alınan Yanıtın Özeti:** `fetch` API tabanlı liste yükleme, `input` olayı ile filtreleme ve `submit` olayı ile kayıt ekleme kodları üretildi.
- **Karar ve Gerekçe:** **Kabul edildi.** Verinin tek seferde çekilip tarayıcıda filtrelenmesi şartname kuralını tam karşıladı.

### Prompt 6 – Ortak Tasarım ve Mobil Uyumluluk (CSS)
- **Tarih:** 21.12.2026
- **Araç:** GitHub Copilot (Codespaces Chat)
- **Amaç:** Açık temalı, grid kart düzenli, `:focus-visible` erişilebilirlik destekli ve 390 px mobil uyumlu `style.css` yazmak.
- **Prompt Tam Metni:**
  > static/style.css dosyasını tüm sayfalar için ortak, modern ve okunaklı bir tasarımla oluştur. Açık ve sade bir tema kullan (örneğin açık gri/beyaz arka plan, koyu lacivert veya mavi vurgu renkleri). Üst menü (nav) esnek (flex) yapıda olsun, mobilde düzgün hizalansın. Kartlar grid yapısında dizilsin, yumuşak gölgeye ve iç boşluğa sahip olsun. Form alanları, arama kutusu, Temizle düğmesi ve kaydet butonu net görünsün; klavye ile Tab gezintisinde belirgin odak (:focus-visible) stili eklensin. 390 px genişliğindeki mobil ekranlarda yatay taşma olmaması için responsive (@media) kurallarını ve box-sizing: border-box ayarını ekle. Kodlara Türkçe açıklama satırları ekle.
- **Alınan Yanıtın Özeti:** Esnek navigasyon, CSS Grid kart düzeni, odak halkaları ve mobil medya sorguları üretildi.
- **Karar ve Gerekçe:** **Kabul edildi.** 390 px genişlikte yatay taşma olmadan düzgün görünüm sağladı.

### Prompt 7 – Yeni Footer Tasarımı ve Yeni Site Tasarımı
- **Tarih:** 21.12.2026
- **Araç:** GitHub Copilot (Codespaces Chat)
- **Amaç:** Sitede görmüş olduğum kötü görünen stilleri düzelttirdim ve footer kısmını yeniden dizayn ettirdim.
- **Prompt Tam Metni:**
  > Footer kısmını daha iyi bir hale getir sade kalmış böyle ve Kategoriler kısmının kartlarında hangi kavramı açıkladığı anlaşılmıyor onun için o kavramın başlığını yaz ve kaynaklar sayfasında verilen linklerin altındaki çizgiyi kaldır ve sol tarafında yazan 1. , 2. şeklinde yazan madde sayıları küçük kalmış onları yeniden ayarlayıp yaz.  
- **Alınan Yanıtın Özeti:** Tasarımda istediğim değişiklikler yapıldı ve Footer tasarımı daha modern bir hale getirildi.
- **Karar ve Gerekçe:** **Kabul edildi.** Site tasarımı ve Footer kısmı kullanıcı için daha profesyonel bir hale getirildi.

### Prompt 8 – Hata Ayıklama ve Teslim Öncesi Son Kontrol
- **Tarih:** 21.12.2026
- **Araç:** GitHub Copilot (Codespaces Chat)
- **Amaç:** Tüm dosyaların birbiriyle uyumunu, 400 hata kontrolünü, arama kurallarını ve mobil taşma riskini denetlemek.
- **Prompt Tam Metni:**
  > Projedeki app.py, schema.sql, seed.py, templates/*.html, static/style.css ve static/script.js dosyalarını birlikte incele. 1) API uçlarının (GET /api/icerikler ve POST /api/icerikler) HTML sayfalarıyla uyumlu çalışıp çalışmadığını, 2) Boş başlık gönderildiğinde 400 hatasının dönüp dönmediğini, 3) Arama filtresinin Türkçe karakter/büyük-küçük harf ve trim() kurallarını doğru uygulayıp uygulamadığını, 4) 390 px mobil görünümde yatay taşma riski olup olmadığını kontrol et. Eksik veya hata bulursan düzeltme önerilerini listele.
- **Alınan Yanıtın Özeti:** Dosyalar arası API bağlantıları, doğrulama adımları ve mobil stil kuralları kontrol edilip doğrulandı.
- **Karar ve Gerekçe:** **Kabul edildi.** Teslim öncesi temel regresyon risklerini kontrol etmek için kullanıldı.

---

## Kendi Sözlerimle 2 Kod Açıklaması

### Event Listener ve Arama Filtreleme Koşulu Açıklaması (`static/script.js`)
```javascript
1. Event Listener Açıklaması

aramaKutusu.addEventListener("input", kartlariGoster);

Bu kod parçası static/script.js dosyasındadır. Arama kutusunu (aramaKutusu) dinleyerek kullanıcı klavyeden her karakter yazdığında, sildiğinde veya yapıştırdığında "input" olayını tetikler ve KartlariGoster() fonksiyonunu çalıştırır. Böylece herhangi bir "Ara" butonuna basmaya gerek kalmadan sonuç listesi ve sayaç anlık olarak güncellenir.

2. Arama Filtreleme Koşulu Açıklaması

const aramaMetni = aramaKutusu.value.trim().toLocaleLowerCase("tr-TR");
        const eslesenIcerikler = icerikler.filter((icerik) =>
            (icerik.baslik || "").toLocaleLowerCase("tr-TR").includes(aramaMetni)
        );

Bu kod parçası static/script.js dosyasındadır. Önce kullanıcının yazdığı metnin başındaki ve sonundaki gereksiz boşluklar .trim() ile temizlenir, ardından büyük/küçük harf farkını ortadan kaldırmak için .toLocaleLowerCase() ile küçük harfe çevrilir. .filter() metodu ise tüm kavramlar dizisinde yalnızca baslik alanı aranan ifadeyi içeren (.includes()) kartları seçip yeni bir diziye aktarır; aranan ifade boşsa (veya sadece boşluk girildiyse) tüm kartlar eşleşir ve ekrana gelir.
