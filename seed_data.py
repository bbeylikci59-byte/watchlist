from app import app
from models import db, Media

def seed_database():
    with app.app_context():
        # Check if database is already seeded
        if Media.query.first() is not None:
            print("Database already contains data, skipping seeding.")
            return

        print("Seeding database with initial media items...")
        
        items = [
            # Movies (Filmler)
            Media(
                title="Interstellar",
                type="movie",
                genre="Bilim Kurgu",
                creator="Christopher Nolan",
                description="Bir grup astronot, insanlığın hayatta kalmasını güvence altına almak için solucan deliğinden geçerek yeni bir yaşanabilir gezegen arayışına çıkar. Zaman, yerçekimi ve sevginin boyutlar arası sınırları zorlayan hikayesi.",
                cover_image="https://images.unsplash.com/photo-1506318137071-a8e063b4bec0?w=500&auto=format&fit=crop&q=80",
                release_year=2014,
                total_pages_or_duration=169
            ),
            Media(
                title="Inception",
                type="movie",
                genre="Bilim Kurgu",
                creator="Christopher Nolan",
                description="Çok yetenekli bir hırsız olan Dom Cobb'un uzmanlık alanı, zihnin en savunmasız olduğu rüya görme anında, bilinçaltının derinliklerindeki değerli sırları çalmaktır. Bu kez görevi çalmak değil, fikir eklemektir.",
                cover_image="https://images.unsplash.com/photo-1508700115892-45ecd05ae2ad?w=500&auto=format&fit=crop&q=80",
                release_year=2010,
                total_pages_or_duration=148
            ),
            Media(
                title="The Matrix",
                type="movie",
                genre="Aksiyon",
                creator="Lana Wachowski, Lilly Wachowski",
                description="Bir bilgisayar programcısı olan Neo, kendisini distopik bir gelecekte bulur. Yaşadığı dünyanın aslında yapay zeka makineleri tarafından insanları kontrol etmek için yaratılmış sanal bir simülasyon olduğunu öğrenir.",
                cover_image="https://images.unsplash.com/photo-1526374965328-7f61d4dc18c5?w=500&auto=format&fit=crop&q=80",
                release_year=1999,
                total_pages_or_duration=136
            ),
            Media(
                title="The Dark Knight",
                type="movie",
                genre="Aksiyon",
                creator="Christopher Nolan",
                description="Batman, Teğmen Gordon ve Savcı Harvey Dent'in yardımıyla Gotham sokaklarını suç örgütlerinden temizlemeye başlar. Ancak karşılarına zeka dolu ve anarşist bir kaos lideri olan Joker çıkar.",
                cover_image="https://images.unsplash.com/photo-1478760329108-5c3ed9d495a0?w=500&auto=format&fit=crop&q=80",
                release_year=2008,
                total_pages_or_duration=152
            ),
            
            # Series (Diziler)
            Media(
                title="Breaking Bad",
                type="series",
                genre="Dram",
                creator="Vince Gilligan",
                description="Kanser teşhisi konan sıradan bir lise kimya öğretmeni olan Walter White, ailesinin geleceğini güvence altına almak için eski bir öğrencisiyle birlikte metamfetamin üretip satmaya başlar.",
                cover_image="https://images.unsplash.com/photo-1532187863486-abf9d39d66e8?w=500&auto=format&fit=crop&q=80",
                release_year=2008,
                total_pages_or_duration=3120 # Toplam dakika tahmini
            ),
            Media(
                title="Cosmos: A Spacetime Odyssey",
                type="series",
                genre="Belgesel",
                creator="Neil deGrasse Tyson",
                description="Evrenin uçsuz bucaksız derinliklerinde, bilimin ışığında zaman ve mekan yolculuğuna çıkan, kozmosun gizemlerini ve insanlığın yerini muhteşem görsel efektlerle anlatan belgesel serisi.",
                cover_image="https://images.unsplash.com/photo-1462331940025-496dfbfc7564?w=500&auto=format&fit=crop&q=80",
                release_year=2014,
                total_pages_or_duration=585
            ),
            Media(
                title="Sherlock",
                type="series",
                genre="Gizem",
                creator="Steven Moffat, Mark Gatiss",
                description="Sör Arthur Conan Doyle'un ünlü dedektifi Sherlock Holmes ve ortağı Dr. John Watson, günümüz Londra'sında teknoloji ve üstün gözlem yeteneğini kullanarak karmaşık suç vakalarını çözüyor.",
                cover_image="https://images.unsplash.com/photo-1509248961158-e54f6934749c?w=500&auto=format&fit=crop&q=80",
                release_year=2010,
                total_pages_or_duration=1170
            ),
            
            # Books (Kitaplar)
            Media(
                title="Dune",
                type="book",
                genre="Bilim Kurgu",
                creator="Frank Herbert",
                description="Çöl gezegeni Arrakis'i kontrol eden asil aile Atreides'in oğlu Paul Atreides'in, gezegenin yerlileri Fremleri organize ederek galaktik imparatorluğa ve hain Harkonnen ailesine karşı mücadelesi.",
                cover_image="https://images.unsplash.com/photo-1509316975850-ff9c5deb0cd9?w=500&auto=format&fit=crop&q=80",
                release_year=1965,
                total_pages_or_duration=600 # Sayfa sayısı
            ),
            Media(
                title="1984",
                type="book",
                genre="Roman",
                creator="George Orwell",
                description="Büyük Birader'in her şeyi gözetlediği, düşünce suçunun ölümle cezalandırıldığı, gerçeklerin çarpıtıldığı distopik bir diktatörlükte, sıradan bir memur olan Winston Smith'in sisteme karşı sessiz isyanı.",
                cover_image="https://images.unsplash.com/photo-1544947950-fa07a98d237f?w=500&auto=format&fit=crop&q=80",
                release_year=1949,
                total_pages_or_duration=328
            ),
            Media(
                title="Sapiens: Hayvanlardan Tanrılara Bir İnsanlık Tarihi",
                type="book",
                genre="Tarih",
                creator="Yuval Noah Harari",
                description="Önemsiz bir hayvandan Dünya'nın efendisine dönüşen Homo sapiens'in bilişsel, tarım ve bilimsel devrimler aracılığıyla yazdığı büyüleyici tarihini, dinleri, imparatorlukları ve parayı sorgulayarak ele alan eser.",
                cover_image="https://images.unsplash.com/photo-1448375240586-882707db888b?w=500&auto=format&fit=crop&q=80",
                release_year=2011,
                total_pages_or_duration=412
            ),
            Media(
                title="Cesur Yeni Dünya",
                type="book",
                genre="Roman",
                creator="Aldous Huxley",
                description="İnsanların fabrikasyon olarak üretildiği, acının ve mutsuzluğun 'soma' adlı bir ilaçla yok edildiği, sanatın ve ailenin gereksiz sayıldığı, görünüşte kusursuz ama özgürlüksüz bir gelecek toplumu.",
                cover_image="https://images.unsplash.com/photo-1512820790803-83ca734da794?w=500&auto=format&fit=crop&q=80",
                release_year=1932,
                total_pages_or_duration=272
            ),
            Media(
                title="Sineklerin Tanrısı",
                type="book",
                genre="Roman",
                creator="William Golding",
                description="Bir uçak kazası sonucu ıssız bir adada mahsur kalan bir grup Britanyalı çocuğun, hayatta kalmaya çalışırken içlerindeki vahşetin ve iktidar hırsının uyanmasıyla nasıl birer canavara dönüştüklerini anlatan alegorik başyapıt.",
                cover_image="https://images.unsplash.com/photo-1476514525535-07fb3b4ae5f1?w=500&auto=format&fit=crop&q=80",
                release_year=1954,
                total_pages_or_duration=224
            )
        ]

        for item in items:
            db.session.add(item)
        
        db.session.commit()
        print("Database successfully seeded with 12 classic media items!")

if __name__ == '__main__':
    seed_database()
