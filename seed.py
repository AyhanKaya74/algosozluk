"""AlgoSözlük veritabanını şemayla kurar ve örnek kavramlarla doldurur."""

from pathlib import Path
import sqlite3


# Dosya yollarını komutun çalıştırıldığı dizine değil, bu dosyanın konumuna göre belirle.
PROJE_DIZINI = Path(__file__).resolve().parent
VERITABANI_DIZINI = PROJE_DIZINI / "data"
VERITABANI_YOLU = VERITABANI_DIZINI / "site.db"
SEMA_YOLU = PROJE_DIZINI / "schema.sql"

# Bilgisayar bilimleri ve algoritmalarla ilgili başlangıç kavramları.
KAVRAMLAR = [
    (
        "Algoritma",
        "Bir problemi çözmek için izlenen sonlu ve düzenli adımlar dizisi.",
        "Bir algoritma girdiyi alır, tanımlı işlemleri uygular ve istenen çıktıyı üretir. "
        "Adımların açık ve sonlu olması, algoritmanın doğru biçimde uygulanabilmesini sağlar.",
    ),
    (
        "İkili arama",
        "Sıralı bir koleksiyonda aranan değeri aralıkları yarıya indirerek bulma yöntemi.",
        "İkili arama her adımda orta elemanı hedefle karşılaştırır ve aramanın yapılacağı "
        "yarıyı seçer. Sıralı verilerde zaman karmaşıklığı O(log n) olur.",
    ),
    (
        "Yığın",
        "Son eklenen elemanın ilk çıkarıldığı LIFO ilkesine dayalı veri yapısı.",
        "Yığınlarda ekleme ve çıkarma işlemleri genellikle tepe noktasında yapılır. "
        "Fonksiyon çağrıları ve geri alma işlemleri yığın kullanımına örnektir.",
    ),
    (
        "Kuyruk",
        "İlk eklenen elemanın ilk çıkarıldığı FIFO ilkesine dayalı veri yapısı.",
        "Kuyruğa yeni elemanlar sona eklenir ve işlemler baştaki elemandan devam eder. "
        "Görev sıralama ve genişlik öncelikli arama kuyruklardan yararlanır.",
    ),
    (
        "Bağlı liste",
        "Elemanları, sonraki elemanlara ait bağlantılar aracılığıyla sıralayan veri yapısı.",
        "Bağlı listenin düğümleri veri ve bağlantı bilgisi taşır. Eleman ekleme veya silme "
        "bağlantıları güncelleyerek yapılabilir; rastgele konuma erişim ise dizilere göre daha yavaştır.",
    ),
    (
        "İkili arama ağacı",
        "Her düğümün sol alt ağacında küçük, sağ alt ağacında büyük değerlerin bulunduğu ağaç.",
        "İkili arama ağacı arama, ekleme ve silme işlemlerini sıralama ilişkisine göre yapar. "
        "Ağacın dengeli kalması bu işlemlerin verimli olmasına yardımcı olur.",
    ),
    (
        "Derinlik öncelikli arama",
        "Bir grafikte bir dal boyunca ilerleyip sonra geri dönen dolaşma yöntemi.",
        "Derinlik öncelikli arama ziyaret edilmemiş komşulara ilerler; ilerleyecek komşu "
        "kalmadığında önceki düğümlere döner. Uygulamada özyineleme veya yığın kullanılabilir.",
    ),
    (
        "Dinamik programlama",
        "Tekrarlanan alt problemleri saklayıp sonuçlarını yeniden kullanan çözüm yaklaşımı.",
        "Dinamik programlama, örtüşen alt problemlere ve optimal alt yapı özelliğine sahip "
        "problemlerde etkilidir. Sonuçlar üstten alta önbelleğe alınabilir veya alttan üste hesaplanabilir.",
    ),
    (
        "Büyük O gösterimi",
        "Bir algoritmanın kaynak kullanımının girdi büyüklüğüne göre nasıl arttığını ifade eden gösterim.",
        "Büyük O gösterimi çoğunlukla çalışma süresinin veya bellek kullanımının büyüme hızını "
        "tanımlar. Sabit katsayıları ve daha düşük dereceli terimleri göz ardı ederek algoritmaları "
        "büyük girdilerde karşılaştırmayı kolaylaştırır.",
    ),
]


def veritabanini_hazirla():
    """Şemayı uygula, eski kayıtları sil ve dokuz örnek kavram ekle."""
    # Veritabanı klasörü yoksa oluştur.
    VERITABANI_DIZINI.mkdir(parents=True, exist_ok=True)

    # Şema dosyasını oku ve SQLite bağlantısı üzerinde tabloyu hazırla.
    sema = SEMA_YOLU.read_text(encoding="utf-8")
    with sqlite3.connect(VERITABANI_YOLU) as baglanti:
        baglanti.executescript(sema)

        # Önceki çalıştırmalardan kalan kayıtları temizle.
        baglanti.execute("DELETE FROM icerik")

        # Oluşturulma zamanını veritabanının varsayılan değerine bırak.
        baglanti.executemany(
            "INSERT INTO icerik (baslik, aciklama, bilgi) VALUES (?, ?, ?)",
            KAVRAMLAR,
        )

    print(f"Veritabanı hazırlandı: {VERITABANI_YOLU}")
    print(f"{len(KAVRAMLAR)} kavram eklendi.")


if __name__ == "__main__":
    veritabanini_hazirla()
