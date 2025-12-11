import pandas as pd
from urllib.parse import urlparse
import os

# Read the movies CSV file
df = pd.read_csv('data/movies.csv')

print(f'Total movies: {len(df)}')
missing = []

for _, row in df.iterrows():
    filename = os.path.basename(urlparse(row['poster']).path)
    path = f'posters/{filename}'
    if not os.path.exists(path):
        missing.append((row['movieId'], row['title'], filename))

print(f'Missing posters: {len(missing)}')
if missing:
    for m in missing:
        print(f'  Movie {m[0]}: {m[1]} - Missing: {m[2]}')
else:
    print('All posters are downloaded!')


