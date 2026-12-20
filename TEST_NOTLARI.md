# Test Sonuçları

Uygulama `python seed.py` ve `python app.py` komutlarıyla çalıştırılarak tarayıcıda ve Geliştirici Araçları (390 px mobil görünüm) üzerinden test edilmiştir.

| No | Test Girdisi | Beklenen Sonuç | Gerçekleşen Sonuç | Karar | Ekran Görüntüsü |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **T1** | Arama kutusuna bir başlığın ayırt edici bölümünü yazın (örn: `programlama`) | Yalnızca eşleşen kartlar görünür; sayaç bu sayıya eşittir | Yalnızca *Dinamik programlama* kartı göründü, sayaç `1` oldu | **Geçti** | `screenshots/02_normal_arama.png` |
| **T2** | Harf büyüklüğünü değiştirip kenarlara boşluk ekleyin (örn: `  prOgRamLamA  `) | Aynı başlıklar eşleşir | Büyük/küçük harf ve boşluklar yok sayılarak aynı kart eşleşti | **Geçti** | — |
| **T3** | Hiçbir başlıkta olmayan bir ifade yazın (örn: `xyz`) | Sayaç 0 olur ve boş sonuç mesajı görünür | Sayaç `0` oldu ve "Aramanızla eşleşen bir kavram bulunamadı" mesajı göründü | **Geçti** | `screenshots/03_bos_sonuc.png` |
| **T4** | Temizle'ye basın; sonra yalnızca boşluk (`   `) yazın | Her iki durumda da tüm kartlar görünür | Hem Temizle'ye basıldığında hem yalnızca boşluk yazıldığında 9 kartın tamamı göründü | **Geçti** | — |
| **T5** | Her sayfadaki menü bağlantılarını açın | Bağlantılar doğru sayfalara gider | Ana Sayfa, İçerikler, Kategoriler, Ekle, Kaynaklar ve Hakkında bağlantıları hatasız çalıştı | **Geçti** | `screenshots/01_anasayfa.png , 01_anasayfa_2.png` |
| **T6** | Ekranı 390 px genişliğe getirin; Tab ile gezinin | Yatay taşma olmaz; input ve düğmeye klavyeyle ulaşılır | Yatay kaydırma çubuğu oluşmadı; Tab tuşuyla tüm menü, input ve düğmelere görünür odakla ulaşıldı | **Geçti** | `screenshots/05_mobil_390px.png` |
| **T7** | Ekle formundan yeni kart kaydedin, sayfayı yenileyin | Kart listede kalıcı olarak görünür | Yeni kavram SQLite veritabanına yazıldı ve sayfa yenilendikten sonra listede kaldı | **Geçti** | `screenshots/04_ekle_ve_yeni_kart.png , 04_ekle_ve_yeni_kart_2.png ` |
| **T8** | Sunucuyu (`Ctrl+C`) durdurup `python app.py` ile yeniden başlatın | Önceki tüm kayıtlar SQLite'tan yeniden gelir | Başlangıçtaki 9 kavram ve sonradan eklenen yeni kavram sunucu yeniden başlayınca eksiksiz geldi | **Geçti** | — |
| **T9** | Ekle formunda başlığı boş bırakıp gönderin | Kayıt oluşmaz; hata mesajı görünür | Form gönderilmedi/400 döndü ve kırmızı uyarı mesajı ekranda göründü | **Geçti** | — |