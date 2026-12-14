import requests
import pandas as pd
from datetime import datetime, timezone
from pathlib import Path

resp = requests.get("https://jsonplaceholder.typicode.com/users",timeout=10)
resp.raise_for_status()
data = resp.json()

print("Ex: 1")
print(f"Users  : {len(data)} ,{resp.status_code}")
df = pd.json_normalize(data)
print("Ex: 2")
print (df.shape)
print(df[["name","address.city"]].head(3))

print("Ex: 3")
# paginated fetch of /posts
BASE = "https://jsonplaceholder.typicode.com/posts"
all_posts = []
page = 1

while True:
    resp = requests.get(BASE, params={"_page": page, "_limit": 10}, timeout=10)
    resp.raise_for_status()
    page_data = resp.json()
    if not page_data:
        break
    all_posts.extend(page_data)
    page += 1

df_posts = pd.DataFrame(all_posts)
print(f"\nTotal posts fetched : {len(df_posts)}")
print(f"Pages fetched       : {page - 1}")
print(df_posts[["id", "title"]].head(3))

print("Ex: 4")
try:
    bad = requests.get("https://jsonplaceholder.typicode.com/no-such-endpoint", timeout=10)
    bad.raise_for_status()
except requests.HTTPError as e:
    print(f"HTTP error: {e.response.status_code} {e.response.reason}")




print("Ex: 5")
posts_path = Path(__file__).parent / "data" / "posts.parquet"
df_posts["extracted_at"] = datetime.now(timezone.utc)
df_posts.to_parquet(posts_path, index=False)
print(pd.read_parquet(posts_path).shape)