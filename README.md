# AlgoSözlük – Bilgisayar Bilimleri Kavram ve Algoritma Sözlüğü

BPR201 İnternet Tabanlı Programlama dersi final projesi kapsamında geliştirilmiş, Python (Flask) ve SQLite tabanlı dinamik bir web uygulamasıdır.

## Projenin Amacı ve Hedef Kitle
- **Site Adı:** AlgoSözlük
- **Hedef Kitle:** Programlamaya yeni başlayan öğrenciler ve teknik kavramları hızlıca tekrar etmek isteyen geliştiriciler.
- **Amaç:** Karmaşık bilgisayar bilimleri ve algoritma kavramlarını sade bir dille tek yerde toplamak, başlığa göre anlık arama yapılmasını sağlamak ve yeni kavramların kalıcı olarak veritabanına eklenmesine olanak tanımak.

## GitHub Bağlantısı
- Repository: `https://github.com/AyhanKaya74/algosozluk`

## Kullanılan Teknolojiler
- **Ön Yüz (Frontend):** HTML5, CSS3 (`style.css`), JavaScript (`script.js`)
- **Arka Yüz (Backend):** Python, Flask
- **Veritabanı:** SQLite (`data/site.db`)
- **Geliştirme Ortamı:** GitHub Codespaces, GitHub Copilot

---

## Klasör Yapısı
```algosozluk[Codespaces: fluffy happiness]
├── data/
│   └── site.db (seed.py ile üretilir)
├── screenshots/
│   ├── 01_anasayfa_2.png
│   ├── 01_anasayfa.png
│   ├── 02_normal_arama.png
│   ├── 03_bos_sonuc.png
│   ├── 04_ekle_ve_yeni_kart_2.png
│   ├── 04_ekle_ve_yeni_kart.png
│   └── 05_mobil_390px.png
├── static/
│   ├── script.js
│   └── style.css
├── templates/
│   ├── base.html
│   ├── ekle.html
│   ├── hakkinda.html
│   ├── icerikler.html
│   ├── index.html
│   ├── kategoriler.html
│   └── kaynaklar.html
├── AI_NOTLARI.md
├── app.py
├── README.md
├── schema.sql
├── seed.py
└── TEST_NOTLARI.md
```

---

## Veritabanı Şeması (`schema.sql`)
Uygulamadaki tüm kavramlar `data/site.db` içindeki `icerik` tablosunda saklanır:

```sql
CREATE TABLE IF NOT EXISTS icerik (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    baslik TEXT NOT NULL,
    aciklama TEXT NOT NULL,
    bilgi TEXT,
    olusturma TEXT DEFAULT CURRENT_TIMESTAMP
);
```

---

## API Uçları

| HTTP Metodu | Uç (Endpoint) | Açıklama |
| :--- | :--- | :--- |
| `GET` | `/api/icerikler` | SQLite veritabanındaki tüm kavramları `id` azalan sırada JSON formatında döndürür. |
| `POST` | `/api/icerikler` | Yeni bir kavram kaydı oluşturur. `baslik` veya `aciklama` boşsa `400`, başarılıysa `201` döndürür. |

---

## Kurulum ve Çalıştırma Adımları
Veritabanı dosyası (`data/site.db`) sıfırdan `seed.py` ile üretilir.

1. Projeyi klonlayın veya ZIP dosyasından çıkarıp ana klasöre girin.
2. Flask paketini yükleyin (kurulu değilse):
   ```bash
   pip install flask
   ```
3. Veritabanını oluşturun ve 9 başlangıç kavramını yükleyin:
   ```bash
   python seed.py
   ```
4. Uygulamayı başlatın:
   ```bash
   python app.py
   ```
5. Tarayıcıdan **`http://127.0.0.1:5000`** adresini açın.

---

## Sayfalar

| Sayfa | Adres | Açıklama |
| :--- | :--- | :--- |
| **Ana Sayfa** | `/` | Site tanıtımı, hedef kitle, toplam kavram sayısı ve İçerikler sayfasına bağlantı. |
| **İçerikler** | `/icerikler` | Veritabanından çekilen kavram kartları, canlı başlık araması, sonuç sayacı, boş sonuç mesajı ve Temizle düğmesi. |
| **Kategoriler** | `/kategoriler` | Kavramların alanlarına göre özet dağılımı ve yeniden düzenlenmiş kategori kartları. |
| **Ekle** | `/ekle` | SQLite veritabanına kalıcı olarak yeni kavram ekleme formu. |
| **Kaynaklar** | `/kaynaklar` | Öğrenme ve tekrar için önerilen 5 temel kaynak. |
| **Hakkında** | `/hakkinda` | Konu seçme gerekçesi ve sitenin ziyaretçiye katkısı. |
