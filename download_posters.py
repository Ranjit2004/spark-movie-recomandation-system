import pandas as pd
import requests
import os
from urllib.parse import urlparse
import time

def download_posters():
    # Read the movies CSV file
    movies_df = pd.read_csv('data/movies.csv')
    
    # Create posters directory if it doesn't exist
    posters_dir = 'posters'
    if not os.path.exists(posters_dir):
        os.makedirs(posters_dir)
    
    print(f"Downloading {len(movies_df)} movie posters...")
    
    # Download each poster
    for index, row in movies_df.iterrows():
        movie_id = row['movieId']
        title = row['title']
        poster_url = row['poster']
        
        # Extract filename from URL
        parsed_url = urlparse(poster_url)
        filename = os.path.basename(parsed_url.path)
        
        # If no filename in URL, create one
        if not filename or '.' not in filename:
            filename = f"movie_{movie_id}.jpg"
        
        # Full path for the poster
        poster_path = os.path.join(posters_dir, filename)
        
        # Skip if already downloaded
        if os.path.exists(poster_path):
            print(f"Already downloaded: {title}")
            continue
        
        try:
            # Download the poster
            response = requests.get(poster_url, timeout=10)
            response.raise_for_status()
            
            # Save the poster
            with open(poster_path, 'wb') as f:
                f.write(response.content)
            
            print(f"Downloaded: {title}")
            
            # Be respectful to the server
            time.sleep(0.5)
            
        except Exception as e:
            print(f"Failed to download {title}: {str(e)}")
            # Create a placeholder image
            with open(poster_path, 'w') as f:
                f.write(f"Placeholder for {title}")
    
    print("Poster download complete!")

def update_html_to_use_local_posters():
    """
    Update the HTML and JavaScript files to use local posters instead of remote URLs
    """
    # Update script.js
    script_path = 'script.js'
    if os.path.exists(script_path):
        with open(script_path, 'r') as f:
            content = f.read()
        
        # Replace remote URLs with local paths
        import re
        # Match URLs from Amazon and replace with local paths
        content = re.sub(
            r'https://m\.media-amazon\.com/images/[^\s"]+',
            lambda m: 'posters/' + os.path.basename(urlparse(m.group(0)).path),
            content
        )
        
        with open(script_path, 'w') as f:
            f.write(content)
        
        print("Updated script.js to use local posters")
    
    # Update index.html
    html_path = 'index.html'
    if os.path.exists(html_path):
        with open(html_path, 'r') as f:
            content = f.read()
        
        # Replace remote URLs with local paths
        import re
        content = re.sub(
            r'https://m\.media-amazon\.com/images/[^\s"]+',
            lambda m: 'posters/' + os.path.basename(urlparse(m.group(0)).path),
            content
        )
        
        with open(html_path, 'w') as f:
            f.write(content)
        
        print("Updated index.html to use local posters")

if __name__ == "__main__":
    download_posters()
    update_html_to_use_local_posters()
    print("All posters downloaded and HTML files updated!")
    print("The website will now work offline with local posters.")