import urllib.request
import os

# Create media/products folder if it doesn't exist
os.makedirs('media/products', exist_ok=True)

# Free images from Unsplash (open source, no attribution required)
images = [
    ("milk.jpg",      "https://images.unsplash.com/photo-1550583724-b2692b85b150?w=400&q=80"),
    ("bananas.jpg",   "https://images.unsplash.com/photo-1571771894821-ce9b6c11b08e?w=400&q=80"),
    ("bread.jpg",     "https://images.unsplash.com/photo-1585478259715-4d3a29e71d56?w=400&q=80"),
    ("eggs.jpg",      "https://images.unsplash.com/photo-1506976785307-8732e854ad03?w=400&q=80"),
    ("orange_juice.jpg", "https://images.unsplash.com/photo-1621506289937-a8e4df240d0b?w=400&q=80"),
    ("yogurt.jpg",    "https://images.unsplash.com/photo-1488477181946-6428a0291777?w=400&q=80"),
    ("pringles.jpg",  "https://images.unsplash.com/photo-1566478989037-eec170784d0b?w=400&q=80"),
    ("salad.jpg",     "https://images.unsplash.com/photo-1512621776951-a57141f2eefd?w=400&q=80"),
    ("cheese.jpg",    "https://images.unsplash.com/photo-1618164435735-413d3b066c9a?w=400&q=80"),
    ("water.jpg",     "https://images.unsplash.com/photo-1548839140-29a749e1cf4d?w=400&q=80"),
    ("chicken.jpg",   "https://images.unsplash.com/photo-1604503468506-a8da13d82791?w=400&q=80"),
    ("handwash.jpg",  "https://images.unsplash.com/photo-1584515933487-779824d29309?w=400&q=80"),
]

print("Downloading images...")
for filename, url in images:
    filepath = f"media/products/{filename}"
    try:
        urllib.request.urlretrieve(url, filepath)
        print(f"✓ Downloaded {filename}")
    except Exception as e:
        print(f"✗ Failed {filename}: {e}")

print("\nAll done! Images saved to media/products/")