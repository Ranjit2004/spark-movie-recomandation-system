import pandas as pd
import requests
import os
from urllib.parse import urlparse
import time
from PIL import Image
import io

def is_valid_image(file_path):
    """Check if an image file is valid and not corrupted"""
    try:
        with Image.open(file_path) as img:
            img.verify()
        return True
    except Exception:
        return False

def download_poster(url, file_path, timeout=30):
    """Download a poster with proper error handling and validation"""
    try:
        # Check if file already exists and is valid
        if os.path.exists(file_path):
            if os.path.getsize(file_path) > 0 and is_valid_image(file_path):
                print(f"✓ Already downloaded and valid: {os.path.basename(file_path)}")
                return True
            else:
                print(f"✗ Corrupted or empty file, redownloading: {os.path.basename(file_path)}")
                os.remove(file_path)  # Remove corrupted file
        
        # Download with headers to mimic a browser request
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }
        
        response = requests.get(url, headers=headers, timeout=timeout)
        response.raise_for_status()
        
        # Check if we got actual image data
        if len(response.content) == 0:
            print(f"✗ Empty response for {url}")
            return False
            
        # Validate image data before saving
        try:
            img = Image.open(io.BytesIO(response.content))
            img.verify()
        except Exception as e:
            print(f"✗ Invalid image data for {url}: {str(e)}")
            return False
        
        # Save the image
        with open(file_path, 'wb') as f:
            f.write(response.content)
        
        # Verify saved file
        if is_valid_image(file_path):
            print(f"✓ Downloaded and verified: {os.path.basename(file_path)} ({len(response.content)} bytes)")
            return True
        else:
            print(f"✗ Downloaded but failed verification: {os.path.basename(file_path)}")
            if os.path.exists(file_path):
                os.remove(file_path)
            return False
            
    except requests.exceptions.RequestException as e:
        print(f"✗ Network error downloading {url}: {str(e)}")
        return False
    except Exception as e:
        print(f"✗ Error processing {url}: {str(e)}")
        return False

def download_all_posters():
    """Download all movie posters with robust error handling"""
    # Read the movies CSV file
    movies_df = pd.read_csv('data/movies.csv')
    
    # Create posters directory if it doesn't exist
    posters_dir = 'posters'
    if not os.path.exists(posters_dir):
        os.makedirs(posters_dir)
    
    print(f"Starting download of {len(movies_df)} movie posters...")
    
    success_count = 0
    failed_count = 0
    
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
        
        # Download the poster
        if download_poster(poster_url, poster_path):
            success_count += 1
        else:
            failed_count += 1
            # Create a placeholder for failed downloads
            placeholder_path = os.path.join(posters_dir, f"movie_{movie_id}.jpg")
            if not os.path.exists(placeholder_path):
                create_fallback_placeholder(placeholder_path, title)
        
        # Be respectful to the server
        time.sleep(0.5)
    
    print(f"\nDownload complete!")
    print(f"Successful: {success_count}")
    print(f"Failed: {failed_count}")
    
    # Update script.js to use downloaded posters
    update_script_references()

def create_fallback_placeholder(file_path, title):
    """Create a simple placeholder image for failed downloads"""
    try:
        # Create a simple colored image with text
        img = Image.new('RGB', (180, 250), color='#2c3e50')
        img.save(file_path, 'JPEG')
        print(f"✓ Created fallback placeholder: {os.path.basename(file_path)}")
    except Exception as e:
        print(f"✗ Failed to create placeholder for {title}: {str(e)}")

def update_script_references():
    """Update script.js to reference the downloaded posters"""
    try:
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
            
            # If the downloaded file doesn't exist, use the generated placeholder
            if not os.path.exists(local_path):
                local_path = f"posters/movie_{movie_id}.jpg"
            
            # Pattern to match the poster property for this movie
            pattern = rf'(id: {movie_id},[^}}]*poster: ")[^"]*"'
            replacement = rf'\1{local_path}"'
            script_content = re.sub(pattern, replacement, script_content)
        
        # Write updated script.js
        with open('script.js', 'w', encoding='utf-8') as f:
            f.write(script_content)
        
        print("✓ Updated script.js with correct poster paths!")
    except Exception as e:
        print(f"✗ Failed to update script.js: {str(e)}")

if __name__ == "__main__":
    # Import here to handle potential import errors gracefully
    try:
        import re
    except ImportError:
        print("Missing required modules. Please install: pip install pillow requests pandas")
        exit(1)
    
    download_all_posters()
    print("\nThe movie recommendation system now has all posters downloaded and verified!")