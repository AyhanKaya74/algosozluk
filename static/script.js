// Sayfa türüne göre yalnızca ilgili içerik davranışını başlat.
const aramaKutusu = document.getElementById("icerik-arama");
const kartKapsayicisi = document.getElementById("icerik-kartlari");

if (aramaKutusu && kartKapsayicisi) {
    const sonucSayaci = document.getElementById("sonuc-sayaci");
    const bosSonuc = document.getElementById("bos-sonuc");
    const temizleDugmesi = document.getElementById("arama-temizle");
    let icerikler = [];

    // Veriyi yalnızca sayfa açılırken bir kez al; aramalar bellekteki kayıtları kullanır.
    async function icerikleriYukle() {
        kartKapsayicisi.setAttribute("aria-busy", "true");

        try {
            const yanit = await fetch("/api/icerikler");
            if (!yanit.ok) {
                throw new Error(`Sunucu ${yanit.status} durum kodunu döndürdü.`);
            }

            const kayitlar = await yanit.json();
            if (!Array.isArray(kayitlar)) {
                throw new Error("Sunucudan beklenen içerik listesi alınamadı.");
            }

            icerikler = kayitlar;
            kartlariGoster();
        } catch (hata) {
            console.error("İçerikler yüklenemedi:", hata);
            kartKapsayicisi.replaceChildren();
            bosSonuc.hidden = true;
            sonucSayaci.textContent = "İçerikler yüklenirken bir hata oluştu.";
        } finally {
            kartKapsayicisi.setAttribute("aria-busy", "false");
        }
    }

    // Başlıkta arama yapıp eşleşen kartları ve sonucu güncelle.
    function kartlariGoster() {
        const aramaMetni = aramaKutusu.value.trim().toLocaleLowerCase("tr-TR");
        const eslesenIcerikler = icerikler.filter((icerik) =>
            (icerik.baslik || "").toLocaleLowerCase("tr-TR").includes(aramaMetni)
        );

        kartKapsayicisi.replaceChildren();
        sonucSayaci.textContent = `${eslesenIcerikler.length} kavram gösteriliyor.`;
        bosSonuc.hidden = eslesenIcerikler.length !== 0;

        eslesenIcerikler.forEach((icerik) => {
            const kart = document.createElement("article");
            kart.className = "content-card";

            const baslik = document.createElement("h2");
            baslik.textContent = icerik.baslik || "Başlıksız kavram";
            kart.append(baslik);

            const aciklama = document.createElement("p");
            aciklama.textContent = icerik.aciklama || "";
            kart.append(aciklama);

            const bilgi = document.createElement("p");
            bilgi.className = "card-info";
            bilgi.textContent = icerik.bilgi || "Kategori / karmaşıklık bilgisi belirtilmemiş.";
            kart.append(bilgi);

            kartKapsayicisi.append(kart);
        });
    }

    aramaKutusu.addEventListener("input", kartlariGoster);
    temizleDugmesi.addEventListener("click", () => {
        aramaKutusu.value = "";
        kartlariGoster();
        aramaKutusu.focus();
    });

    icerikleriYukle();
}

const icerikFormu = document.getElementById("icerik-formu");
const formMesaji = document.getElementById("form-mesaji");

if (icerikFormu && formMesaji) {
    const baslikAlani = icerikFormu.elements.baslik;
    const aciklamaAlani = icerikFormu.elements.aciklama;
    const bilgiAlani = icerikFormu.elements.bilgi;
    const kaydetDugmesi = icerikFormu.querySelector('button[type="submit"]');

    // Mesajı ekrana erişilebilir biçimde, başarı ve hata için ayrı renkte yaz.
    function mesajGoster(metin, tur) {
        formMesaji.textContent = metin;
        formMesaji.hidden = false;
        formMesaji.classList.remove("is-error", "is-success");

        if (tur === "hata") {
            formMesaji.classList.add("is-error");
            formMesaji.style.color = "#b42318";
            formMesaji.setAttribute("role", "alert");
            formMesaji.setAttribute("aria-live", "assertive");
        } else {
            formMesaji.classList.add("is-success");
            formMesaji.style.color = "#16803c";
            formMesaji.setAttribute("role", "status");
            formMesaji.setAttribute("aria-live", "polite");
        }
    }

    // Formu JSON olarak gönder; sunucu hatalarını kullanıcıya aynen bildir.
    icerikFormu.addEventListener("submit", async (olay) => {
        olay.preventDefault();

        const baslik = baslikAlani.value.trim();
        const aciklama = aciklamaAlani.value.trim();

        if (!baslik || !aciklama) {
            mesajGoster("Kavram başlığı ve açıklama boş bırakılamaz.", "hata");
            return;
        }

        kaydetDugmesi.disabled = true;

        try {
            const yanit = await fetch(icerikFormu.action, {
                method: "POST",
                headers: {
                    "Content-Type": "application/json",
                },
                body: JSON.stringify({
                    baslik,
                    aciklama,
                    bilgi: bilgiAlani.value.trim(),
                }),
            });

            let sonuc = {};
            try {
                sonuc = await yanit.json();
            } catch {
                // JSON olmayan hata yanıtlarında durum koduyla açıklayıcı mesaj göster.
            }

            if (yanit.status !== 201) {
                mesajGoster(
                    sonuc.hata || sonuc.message || `Kayıt eklenemedi (HTTP ${yanit.status}).`,
                    "hata"
                );
                return;
            }

            mesajGoster("Kavram başarıyla kaydedildi.", "basari");
            icerikFormu.reset();
        } catch (hata) {
            console.error("Kavram kaydedilemedi:", hata);
            mesajGoster("Sunucuya ulaşılamadı. Lütfen bağlantınızı kontrol edip yeniden deneyin.", "hata");
        } finally {
            kaydetDugmesi.disabled = false;
        }
    });
}
