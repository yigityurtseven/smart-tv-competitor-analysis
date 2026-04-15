from app_store_scraper import AppStore
import json

# Search for Teleparty (or Scener, etc.)
# country='us', app_name='teleparty'
tp_ios = AppStore(country='us', app_name='teleparty')
tp_ios.review(how_many=200)

df_ios = pd.DataFrame(tp_ios.reviews)
# Common keys: 'review', 'rating', 'title'
print(df_ios[['review', 'rating']].head())