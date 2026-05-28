# 📅 Geliştirici Günlüğü (Devlog) - Popcorn & Pages

Bu günlük, **Popcorn & Pages** projesinin 27 Mayıs - 31 Mayıs 2026 tarihleri arasındaki günlük geliştirme adımlarını, kararlarını ve teknik detaylarını kayıt altında tutmak amacıyla oluşturulmuştur.

---

## 📅 27 Mayıs 2026 - 1. Gün: Temel Altyapı ve Veritabanı Tasarımı
*   **Hedef**: Proje bağımlılıklarını belirlemek, veritabanı şemasını (SQLite) kurmak, başlangıç veri setini (Seed Data) hazırlamak ve GitHub yapısını kurmak.
*   **Gerçekleştirilenler**:
    *   `requirements.txt` dosyası oluşturularak Flask, SQLAlchemy, Flask-Login ve Google GenerativeAI paketleri tanımlandı.
    *   `.env` çevre değişkenleri yapısı kuruldu.
    *   `models.py` içerisinde veritabanı tabloları (`User`, `Media`, `UserMedia`, `Comment`) tanımlandı. İlişkiler (Foreign Key ve Relationships) belirlendi.
    *   `seed_data.py` ile veritabanına 12 adet klasik eser (kitaplar, diziler, filmler) önceden yüklenecek şekilde seed logic'i yazıldı.
    *   Projenin GitHub deposu oluşturuldu ve ilk commit başarıyla gönderildi.
*   **Oluşturulan Dosyalar**:
    *   `requirements.txt`
    *   `.env`
    *   `models.py`
    *   `seed_data.py`
    *   `README.md`
    *   `GUNLUK.md`
    *   `RAPOR.md`
*   **Commit Mesajı**: `feat: initialize project skeleton, database models and seed script`

---

## 📅 28 Mayıs 2026 - 2. Gün: Güvenli Oturum Yönetimi ve Üyelik Sistemi
*   **Hedef**: Kullanıcıların güvenli kayıt olması, şifreli giriş yapması ve oturum kontrolü sistemini kurmak.
*   **Planlanan Teknik Detaylar**:
    *   `Werkzeug` kütüphanesi ile şifreleri `pbkdf2:sha256` yöntemiyle hash'leme logic'i eklenecek.
    *   `Flask-Login` ile `/login`, `/register` ve `/logout` rotaları aktif edilecek.
    *   Cam efekti (Glassmorphic) barındıran modern arayüz tasarımı (`base.html`, `login.html`, `register.html`) giydirilecek.
*   **Commit Mesajı**: `feat: implement secure user authentication and session management`

---

## 📅 29 Mayıs 2026 - 3. Gün: Arama, Filtreleme ve Keşfet Sayfası
*   **Hedef**: Ana sayfadaki içerik kataloğunu listelemek ve gelişmiş filtreleme sistemini entegre etmek.
*   **Planlanan Teknik Detaylar**:
    *   Ana sayfa rotası (`/`) üzerinden başlığa ve yaratıcıya (yönetmen/yazar) göre dinamik arama logic'i kurulacak.
    *   Format (Film, Dizi, Kitap) ve Türe (Bilim Kurgu, Aksiyon vb.) göre filtreleme butonları ve veritabanı sorguları aktif edilecek.
    *   Görsel medya afişleri 2:3 kart oranlarında listelenecek.
*   **Commit Mesajı**: `feat: add discovery catalog with advanced search and genre filters`

---

## 📅 30 Mayıs 2026 - 4. Gün: Kanban Ajandası ve Detay Sayfası
*   **Hedef**: Kullanıcıların içerik durumlarını (İstek, İzliyor, Bitti, Bıraktı) kaydetmesini sağlamak ve profil sayfasında Kanban tablosunu sunmak.
*   **Planlanan Teknik Detaylar**:
    *   İçerik detay sayfasında (`media_detail.html`) durum seçimine göre dinamik olarak sayfa/dakika ilerlemesi, puan/yorum veya bırakma nedeni kutuları açılacak (`main.js`).
    *   Kullanıcı profili (`profile.html`) üzerinde aylık tüketim istatistikleri, favori tür analizi ve 4 sütunlu Kanban Panosu sergilenecek.
*   **Commit Mesajı**: `feat: implement personal tracking system and dynamic kanban boards`

---

## 📅 31 Mayıs 2026 - 5. Gün: Gemini AI Entegrasyonları ve Final Teslim
*   **Hedef**: Yapay zeka ile mod önerisi, yorumlarda spoiler moderasyonu ve AI yorum özetlerini entegre ederek projeyi tamamlamak.
*   **Planlanan Teknik Detaylar**:
    *   `gemini-1.5-flash` modeli entegre edilecek.
    *   Kullanıcının o anki ruh haline göre kütüphaneden 3 içerik öneren **AI Öneri Asistanı** (`/ai/recommend` AJAX rotası) aktif edilecek.
    *   Yazılan eleştirilerde spoiler tespiti yapan yapay zeka süzgeci ve uzun yorumlar için tek cümlelik özet balonu eklenecek.
    *   Özel 404 hata sayfası entegre edilerek son testler gerçekleştirilecek.
*   **Commit Mesajı**: `feat: integrate Gemini AI assistant for mood recommendations and review moderation`
