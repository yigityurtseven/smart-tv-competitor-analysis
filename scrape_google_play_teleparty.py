import pandas as pd
from google_play_scraper import Sort, reviews
import time

# Hedef uygulamalar
apps = {
    'Teleparty': 'com.teleparty.android',
    'Rave': 'com.wemesh.android'
}

all_low_reviews = []
TARGET_COUNT = 1000 # Uygulama başına çekilecek max düşük puanlı yorum

for app_name, app_id in apps.items():
    print(f"--- {app_name} için düşük puanlı yorumlar toplanıyor... ---")
    
    for score in [1, 2, 3]: # Sadece 1, 2 ve 3 yıldızlar
        print(f"Puan {score} çekiliyor...")
        
        # 'reviews' fonksiyonu filtreleme yapmamıza izin verir
        result, _ = reviews(
            app_id,
            lang='en',
            country='us',
            sort=Sort.NEWEST,
            count=TARGET_COUNT, # Her puan türünden bu kadar deneyecek
            filter_score_with=score
        )
        
        for r in result:
            r['app_name'] = app_name
            all_low_reviews.append(r)
            
        time.sleep(1) # Ban yememek için ufak bir mola

# DataFrame'e çevir
df = pd.DataFrame(all_low_reviews)

# Eğer toplam çok fazla geldiyse karıştırıp 2000 tanesini seçelim
if len(df) > 2000:
    df = df.sample(n=2000, random_state=42)

# CSV Olarak Kaydet
output_file = "cowatching_issues_raw.csv"
df.to_csv(output_file, index=False, encoding='utf-8-sig')

print(f"\nİşlem tamam! Toplam {len(df)} adet 'dertli' kullanıcı yorumu {output_file} dosyasına kaydedildi.")