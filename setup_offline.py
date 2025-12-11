import os
from PIL import Image, ImageDraw, ImageFont

# Create a placeholder image for missing posters
def create_placeholder_image():
    """Create a placeholder image for missing movie posters"""
    img = Image.new('RGB', (180, 250), color='#2a2a3e')
    draw = ImageDraw.Draw(img)
    
    # Draw a simple placeholder
    draw.rectangle([10, 10, 170, 240], outline='#ff6b6b', width=2)
    draw.text((90, 100), 'No Image', fill='#ffffff', anchor='mm')
    draw.text((90, 130), 'Available', fill='#cccccc', anchor='mm')
    
    os.makedirs('posters', exist_ok=True)
    img.save('posters/placeholder.jpg', 'JPEG')
    print("Created placeholder image: posters/placeholder.jpg")

if __name__ == "__main__":
    try:
        create_placeholder_image()
    except ImportError:
        print("PIL not available, skipping placeholder creation")
        print("You can manually create a placeholder.jpg in the posters folder")


