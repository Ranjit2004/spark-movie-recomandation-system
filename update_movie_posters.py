import pandas as pd
from urllib.parse import urlparse
import re
import os

# Read the movies CSV file
movies_df = pd.read_csv('data/movies.csv')

# Read script.js
with open('script.js', 'r', encoding='utf-8') as f:
    script_content = f.read()

# Update each movie's poster path
for index, row in movies_df.iterrows():
    movie_id = row['movieId']
    poster_url = row['poster']
    
    # Extract filename from URL
    parsed_url = urlparse(poster_url)
    filename = os.path.basename(parsed_url.path)
    local_path = f"posters/{filename}"
    
    # Pattern to match the poster property for this movie
    # Match: id: X, ... poster: "anything"
    pattern = rf'(id: {movie_id},[^}}]*poster: ")[^"]*"'
    replacement = rf'\1{local_path}"'
    script_content = re.sub(pattern, replacement, script_content)

# Write updated script.js
with open('script.js', 'w', encoding='utf-8') as f:
    f.write(script_content)

print("Updated script.js with correct poster paths!")
print(f"Updated {len(movies_df)} movies")

