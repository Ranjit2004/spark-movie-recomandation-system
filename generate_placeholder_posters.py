import pandas as pd
import os
from PIL import Image, ImageDraw, ImageFont
import random

def generate_placeholder_poster(title, width=180, height=250):
    """Generate a placeholder poster with movie title"""
    # Create a new image with a random color
    r = random.randint(100, 200)
    g = random.randint(100, 200)
    b = random.randint(100, 200)
    image = Image.new('RGB', (width, height), color=(r, g, b))
    
    draw = ImageDraw.Draw(image)
    
    # Try to use a better font, fall back to default if not available
    try:
        # Try common fonts
        fonts = ['arial.ttf', 'Arial.ttf', 'DejaVuSans.ttf', 'Helvetica.ttf']
        font = None
        for font_name in fonts:
            try:
                font = ImageFont.truetype(font_name, 16)
                break
            except:
                continue
        if font is None:
            font = ImageFont.load_default()
    except:
        font = ImageFont.load_default()
    
    # Wrap text to fit in the image
    words = title.split()
    lines = []
    current_line = ""
    
    for word in words:
        test_line = current_line + " " + word if current_line else word
        # Approximate text width (assuming average character width)
        if len(test_line) * 10 > width - 20:
            if current_line:
                lines.append(current_line)
                current_line = word
            else:
                # Word is too long, split it
                lines.append(word[:20] + "-")
                current_line = word[20:]
        else:
            current_line = test_line
    
    if current_line:
        lines.append(current_line)
    
    # Draw text centered
    y_position = (height - len(lines) * 20) // 2
    
    for line in lines:
        # Get text size
        bbox = draw.textbbox((0, 0), line, font=font)
        text_width = bbox[2] - bbox[0]
        text_height = bbox[3] - bbox[1]
        
        x_position = (width - text_width) // 2
        draw.text((x_position, y_position), line, fill=(255, 255, 255), font=font)
        y_position += text_height + 5
    
    return image

def generate_all_placeholders():
    # Read the movies CSV file
    movies_df = pd.read_csv('data/movies.csv')
    
    # Create posters directory if it doesn't exist
    posters_dir = 'posters'
    if not os.path.exists(posters_dir):
        os.makedirs(posters_dir)
    
    print(f"Generating placeholder posters for {len(movies_df)} movies...")
    
    # Generate placeholder for each movie
    for index, row in movies_df.iterrows():
        movie_id = row['movieId']
        title = row['title']
        
        # Create filename
        filename = f"movie_{movie_id}.jpg"
        poster_path = os.path.join(posters_dir, filename)
        
        # Skip if already exists
        if os.path.exists(poster_path):
            print(f"Already exists: {title}")
            continue
        
        # Generate and save placeholder poster
        try:
            poster_image = generate_placeholder_poster(title)
            poster_image.save(poster_path, 'JPEG')
            print(f"Generated: {title}")
        except Exception as e:
            print(f"Failed to generate {title}: {str(e)}")
            # Create a simple text file as fallback
            with open(poster_path, 'w') as f:
                f.write(f"Placeholder for {title}")
    
    print("Placeholder poster generation complete!")

def update_files_to_use_placeholders():
    """Update HTML and JS files to use local placeholder posters"""
    import re
    
    # Update script.js
    script_path = 'script.js'
    if os.path.exists(script_path):
        with open(script_path, 'r') as f:
            content = f.read()
        
        # Replace remote URLs with local paths
        content = re.sub(
            r'https://[^\s"]+',
            lambda m: 'posters/movie_' + re.search(r'/images/I/[^/]+', m.group(0)).group(0).split('_')[-1].split('.')[0] + '.jpg' if '_AC_' in m.group(0) else m.group(0),
            content
        )
        
        # More reliable replacement - replace all Amazon URLs with local paths
        content = re.sub(
            r'https://m\.media-amazon\.com/images/[^\s"]+',
            lambda m: f"posters/movie_{m.group(0).split('_')[-1].split('.')[0]}.jpg",
            content
        )
        
        with open(script_path, 'w') as f:
            f.write(content)
        
        print("Updated script.js to use local placeholders")
    
    # Update index.html
    html_path = 'index.html'
    if os.path.exists(html_path):
        with open(html_path, 'r') as f:
            content = f.read()
        
        # Replace remote URLs with local paths
        content = re.sub(
            r'https://m\.media-amazon\.com/images/[^\s"]+',
            lambda m: f"posters/movie_{m.group(0).split('_')[-1].split('.')[0]}.jpg",
            content
        )
        
        with open(html_path, 'w') as f:
            f.write(content)
        
        print("Updated index.html to use local placeholders")

if __name__ == "__main__":
    try:
        from PIL import Image, ImageDraw, ImageFont
    except ImportError:
        print("Pillow library not found. Installing...")
        import subprocess
        subprocess.check_call(["pip", "install", "Pillow"])
        from PIL import Image, ImageDraw, ImageFont
    
    generate_all_placeholders()
    update_files_to_use_placeholders()
    print("All placeholder posters generated and files updated!")
    print("The website will now work offline with local placeholder posters.")