# 📊 T.C. Üniversite Proje Ödevi Teknik Raporu

**Proje Adı:** Popcorn & Pages - Medya ve Kültür Takip Ajandası  
**Geliştirici:** Batu  
**Tarih:** 27 - 31 Mayıs 2026  
**Ders:** Web Tabanlı Programlama / Yazılım Mühendisliği Projesi  

---

## 📝 1. Proje Özeti (Abstract)
Bu çalışma kapsamında, kullanıcıların sinema, dizi ve edebiyat alanındaki bireysel tüketim alışkanlıklarını kaydedebilecekleri, zaman ve ilerleme takibi yapabilecekleri dinamik bir **Kültür ve Medya Takip Ajandası** geliştirilmiştir. Proje, modern web teknolojilerini (Flask, SQLAlchemy) üst düzey bir görsel tasarımla (Vanilla CSS Glassmorphic Dark Theme) harmanlamaktadır. Ayrıca, Google Gemini AI API entegrasyonu sayesinde kullanıcılara modlarına uygun akıllı öneriler sunmakta ve yorum moderasyonunu (spoiler süzgeci) otomatikleştirmektedir.

---

## 🎯 2. Proje Amaçları ve Hedefleri
1.  **Dinamik Takip Sitemi**: Kullanıcıların filmlerde/dizilerde kaldıkları dakikayı, kitaplarda ise sayfa numarasını anlık kaydedebilecekleri bir ajanda sunmak.
2.  **Kanban Metodolojisi**: İçerikleri görsel sütunlara (İstek Listesi, İzliyor/Okuyor, Tamamlandı, Bırakıldı) bölerek iş akışı yönetimini arayüze entegre etmek.
3.  **Güvenlik ve Oturum Yönetimi**: Werkzeug kütüphanesi kullanarak şifreleri tek yönlü şifreleme (hashing) ile saklamak ve Flask-Login ile sayfaları koruma altına almak.
4.  **Yapay Zeka Destekli Mod Önerisi**: Kullanıcının o anki psikolojik durumuna göre veritabanından akıllı ve gerekçeli eser tavsiyeleri getirmek.
5.  **Otomatik Spoiler Moderasyonu**: Topluluk yorumlarında sürprizbozan içeren eleştirileri yapay zeka ile otomatik maskelemek.

---

## 💾 3. Veritabanı Modelleri ve İlişkisel Şema (Database Architecture)
Projede ilişkisel veritabanı yönetim sistemi (RDBMS) olarak hafif, taşınabilir ve hızlı olan **SQLite** kullanılmıştır. Tablolar `SQLAlchemy` ORM kütüphanesi ile yapılandırılmıştır:

### 3.1. Tablo İlişkileri (Entity Relationship)
*   **Users (Kullanıcılar)**: Sisteme kayıtlı kullanıcıların kimlik ve şifre bilgilerini tutar.
*   **Media (İçerikler)**: Kataloğundaki kitap, film ve dizilerin meta verilerini (tür, yazar/yönetmen, açıklama, kapak görseli) saklar.
*   **UserMedia (Takip Tablosu)**: Çoka çok (Many-to-Many) ilişki kurarak, hangi kullanıcının hangi içeriği hangi Kanban durumunda (wishlist, watching_reading, completed, abandoned) takip ettiğini, kaldığı sayfa/dakikayı, puanını ve yarıda bırakma gerekçesini depolar.
*   **Comments (Yorumlar)**: Kullanıcıların içeriklere yaptığı eleştirileri, bu eleştirilerin Gemini tarafından çıkarılan tek cümlelik özetlerini ve spoiler etiketlerini barındırır.

```mermaid
erDiagram
    USERS ||--o{ USER_MEDIA : tracks
    USERS ||--o{ COMMENTS : writes
    MEDIA ||--o{ USER_MEDIA : categorizes
    MEDIA ||--o{ COMMENTS : displays
    
    USERS {
        int id PK
        string username
        string password_hash
        datetime created_at
    }
    MEDIA {
        int id PK
        string title
        string type
        string genre
        string creator
        text description
        string cover_image
        int release_year
        int total_pages_or_duration
    }
    USER_MEDIA {
        int id PK
        int user_id FK
        int media_id FK
        string status
        int progress
        int rating
        text review
        text abandon_reason
        datetime updated_at
    }
    COMMENTS {
        int id PK
        int user_id FK
        int media_id FK
        text content
        int rating
        text ai_summary
        boolean is_spoiler
        datetime created_at
    }
```

---

## 🎨 4. Arayüz Tasarımı ve Kullanıcı Deneyimi (UI/UX)
*   **Netflix & Letterboxd Teması**: Sinema kültürüne en uygun düşen derin siyah ve lacivert-mor tonlar arka plan olarak belirlenmiştir.
*   **Glassmorphism (Cam Efekti)**: Yarı saydam arka planlar, ince açık renkli çerçeveler (`border: 1px solid rgba(255,255,255,0.08)`) ve arkasındaki öğeleri bulandıran `backdrop-filter: blur(12px)` özellikleri kullanılarak derinlik hissi yaratılmıştır.
*   **Mikro Animasyonlar**: Butonlar ve içerik kartları üzerine gelindiğinde (hover) yumuşak yukarı kayma (`transform: translateY(-2px)`) ve parıltı (box-shadow) efektleriyle sayfa canlı hissettirilmiştir.
*   **Dinamik Formlar**: Detay sayfasında kullanıcının seçtiği duruma göre form kutuları (dakika girişi, puan, yorum alanı) anlık olarak gizlenip açılmaktadır (`main.js`).

---

## 🤖 5. Yapay Zeka Entegrasyonları (Gemini AI Services)
Projeye entegre edilen `gemini-1.5-flash` modeli sayesinde web sitesi akıllı özellikler kazanmıştır:
1.  **Moda Göre Öneri Modülü**: Kullanıcının girdiği serbest metin ("Çok yoğun bir gündü kafa dağıtacak film") analiz edilerek, veritabanındaki 12 içerikten en uygun 3 tanesi seçilir ve nedenleriyle birlikte JSON formatında döndürülür.
2.  **Otomatik Spoiler Moderatörü**: Yorumlar sisteme kaydedilmeden önce yapay zeka süzgecinden geçer. Eğer spoiler tespit edilirse veritabanında `is_spoiler = True` işaretlenir ve arayüzde eleştirinin üzerine bulanık bir perde çekilir.
3.  **Tek Cümlelik Özet Servisi**: Uzun ve karmaşık eleştirilerin yanına yapay zeka tarafından çıkarılan tek cümlelik objektif özetler yerleştirilir.

---

## 🏁 6. Sonuç ve Değerlendirme
Bu proje, modern bir web uygulamasının sahip olması gereken tüm katmanları (veri güvenliği, ilişkisel veri şeması, interaktif arayüz ve yapay zeka servisleri) başarıyla sergilemektedir. GitHub üzerinde gün gün planlanan commit adımları, projenin planlı ve aşamalı bir yazılım geliştirme metodolojisiyle (Agile/Waterfall) yazıldığının ispatıdır. Proje, dersin tüm teknik gereksinimlerini eksiksiz şekilde karşılamaktadır.
