"""AlgoSözlük Flask uygulaması ve içerik API uçları."""

from contextlib import closing
from pathlib import Path
import sqlite3

from flask import Flask, jsonify, render_template, request


# Veritabanı ve şema yollarını proje köküne göre belirle.
PROJE_DIZINI = Path(__file__).resolve().parent
VERITABANI_DIZINI = PROJE_DIZINI / "data"
VERITABANI_YOLU = VERITABANI_DIZINI / "site.db"
SEMA_YOLU = PROJE_DIZINI / "schema.sql"

app = Flask(__name__)


def veritabani_baglantisi_ac():
    """SQLite bağlantısı aç ve satırları sütun adlarıyla erişilebilir yap."""
    baglanti = sqlite3.connect(VERITABANI_YOLU)
    baglanti.row_factory = sqlite3.Row
    return baglanti


def veritabanini_baslat():
    """Veritabanı klasörünü oluştur ve tablo şemasını uygula."""
    # Uygulama ilk kez çalıştırılıyorsa veritabanı klasörünü hazırla.
    VERITABANI_DIZINI.mkdir(parents=True, exist_ok=True)

    # CREATE TABLE IF NOT EXISTS komutu mevcut tabloyu değiştirmeden korur.
    sema = SEMA_YOLU.read_text(encoding="utf-8")
    with closing(veritabani_baglantisi_ac()) as baglanti:
        baglanti.executescript(sema)


def kayitlari_getir():
    """Sözlük kayıtlarını en yeni eklenenden başlayarak listele."""
    with closing(veritabani_baglantisi_ac()) as baglanti:
        satirlar = baglanti.execute(
            """
            SELECT id, baslik, aciklama, bilgi, olusturma
            FROM icerik
            ORDER BY id DESC
            """
        ).fetchall()
    return [dict(satir) for satir in satirlar]


# Uygulama başlarken tablo yoksa şema dosyasından oluştur.
veritabanini_baslat()


@app.route("/")
def ana_sayfa():
    """Ana sayfayı toplam içerik sayısıyla birlikte göster."""
    with closing(veritabani_baglantisi_ac()) as baglanti:
        toplam_icerik = baglanti.execute(
            "SELECT COUNT(*) FROM icerik"
        ).fetchone()[0]
    return render_template("index.html", toplam_icerik=toplam_icerik)


@app.route("/icerikler")
def icerikler_sayfasi():
    """Veritabanındaki içerikleri listeleme şablonuna gönder."""
    return render_template("icerikler.html", icerikler=kayitlari_getir())


@app.route("/ekle")
def ekle_sayfasi():
    """Yeni içerik ekleme sayfasını göster."""
    return render_template("ekle.html")


@app.route("/hakkinda")
def hakkinda_sayfasi():
    """Proje hakkında sayfasını göster."""
    return render_template("hakkinda.html")


@app.route("/kategoriler")
def kategoriler_sayfasi():
    """Bilgi alanındaki değerlere göre içerik dağılımını göster."""
    with closing(veritabani_baglantisi_ac()) as baglanti:
        satirlar = baglanti.execute(
            """
            SELECT
                bilgi AS kategori,
                GROUP_CONCAT(baslik, ', ') AS kavramlar,
                COUNT(*) AS adet
            FROM icerik
            GROUP BY bilgi
            ORDER BY adet DESC, kategori
            """
        ).fetchall()
    kategori_dagilimi = [dict(satir) for satir in satirlar]
    return render_template(
        "kategoriler.html",
        kategori_dagilimi=kategori_dagilimi,
    )


@app.route("/kaynaklar")
def kaynaklar_sayfasi():
    """Kaynaklar sayfasını göster."""
    return render_template("kaynaklar.html")


@app.route("/api/icerikler", methods=["GET"])
def api_icerikleri_listele():
    """Tüm içerikleri id değerine göre azalan sırada JSON döndür."""
    return jsonify(kayitlari_getir())


@app.route("/api/icerikler", methods=["POST"])
def api_icerik_ekle():
    """JSON veya form verisinden yeni bir sözlük içeriği oluştur."""
    # JSON gönderilmişse nesne olmasını, aksi durumda form alanlarını kullan.
    if request.is_json:
        veri = request.get_json(silent=True)
        if not isinstance(veri, dict):
            return jsonify(hata="Geçerli bir JSON nesnesi gönderilmelidir."), 400
    else:
        veri = request.form

    baslik = veri.get("baslik")
    aciklama = veri.get("aciklama")
    bilgi = veri.get("bilgi")

    # Zorunlu alanların metin olmasını ve boşluklardan ibaret olmamasını doğrula.
    if not isinstance(baslik, str) or not baslik.strip():
        return jsonify(hata="Başlık alanı boş olamaz."), 400
    if not isinstance(aciklama, str) or not aciklama.strip():
        return jsonify(hata="Açıklama alanı boş olamaz."), 400
    if bilgi is not None and not isinstance(bilgi, str):
        return jsonify(hata="Bilgi alanı metin olmalıdır."), 400

    baslik = baslik.strip()
    aciklama = aciklama.strip()
    if bilgi is not None:
        bilgi = bilgi.strip() or None

    # Parametreli sorgu kullanarak yeni kaydı ekle ve oluşturulan kaydı döndür.
    with closing(veritabani_baglantisi_ac()) as baglanti:
        with baglanti:
            imlec = baglanti.execute(
                """
                INSERT INTO icerik (baslik, aciklama, bilgi)
                VALUES (?, ?, ?)
                """,
                (baslik, aciklama, bilgi),
            )
            yeni_kayit = baglanti.execute(
                """
                SELECT id, baslik, aciklama, bilgi, olusturma
                FROM icerik
                WHERE id = ?
                """,
                (imlec.lastrowid,),
            ).fetchone()

    return jsonify(dict(yeni_kayit)), 201


if __name__ == "__main__":
    # Geliştirme sunucusunu yalnızca bu dosya doğrudan çalıştırıldığında başlat.
    app.run(debug=True)
