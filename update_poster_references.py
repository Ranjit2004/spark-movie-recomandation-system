import pandas as pd
import os
import re

def update_poster_references():
    """Update all poster references to use the new local placeholder images"""
    
    # Read the movies CSV file to get the mapping
    movies_df = pd.read_csv('data/movies.csv')
    
    # Create a mapping from old URLs to new local paths
    poster_mapping = {}
    for index, row in movies_df.iterrows():
        movie_id = row['movieId']
        poster_url = row['poster']
        
        # Extract the filename from the URL
        filename = poster_url.split('/')[-1]
        # Map to the new local placeholder
        local_path = f"posters/movie_{movie_id}.jpg"
        poster_mapping[filename] = local_path
    
    print("Poster mapping created:")
    for old, new in list(poster_mapping.items())[:5]:
        print(f"  {old} -> {new}")
    
    # Update script.js
    script_path = 'script.js'
    if os.path.exists(script_path):
        with open(script_path, 'r') as f:
            content = f.read()
        
        # Update the movie data array to use local paths
        for index, row in movies_df.iterrows():
            movie_id = row['movieId']
            local_path = f"posters/movie_{movie_id}.jpg"
            
            # Pattern to match the poster property for this movie
            pattern = rf'(id: {movie_id},[^}}]*poster: ")[^"]*"'
            replacement = rf'\1{local_path}"'
            content = re.sub(pattern, replacement, content)
        
        with open(script_path, 'w') as f:
            f.write(content)
        
        print("Updated script.js to use local placeholder posters")
    
    # Update index.html
    html_path = 'index.html'
    if os.path.exists(html_path):
        with open(html_path, 'r') as f:
            content = f.read()
        
        # Replace remote URLs with local paths
        for old_filename, local_path in poster_mapping.items():
            # Escape special regex characters
            escaped_filename = re.escape(old_filename)
            content = re.sub(escaped_filename, local_path, content)
        
        with open(html_path, 'w') as f:
            f.write(content)
        
        print("Updated index.html to use local placeholder posters")
    
    print("All poster references updated successfully!")

if __name__ == "__main__":
    update_poster_references()
    print("The website will now work offline with local placeholder posters.")