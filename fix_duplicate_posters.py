import os
import re

def fix_duplicate_posters():
    """Fix duplicate 'posters/' prefixes in index.html"""
    
    html_path = 'index.html'
    if os.path.exists(html_path):
        with open(html_path, 'r') as f:
            content = f.read()
        
        # Fix duplicate posters/ prefix
        # Change "posters/posters/movie_" to "posters/movie_"
        content = re.sub(r'posters/posters/movie_', 'posters/movie_', content)
        
        with open(html_path, 'w') as f:
            f.write(content)
        
        print("Fixed duplicate posters/ prefixes in index.html")

if __name__ == "__main__":
    fix_duplicate_posters()
    print("Index.html has been corrected!")