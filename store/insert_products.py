import sys
import os
import django

# Add project root to Python path
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, PROJECT_ROOT)

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "quickcart.settings")
django.setup()

from store.models import Category, Product, Store

PRODUCT_DATA = {
    "Dairy & Eggs": [
        ("Milk", 2.99, "Fresh milk.", "milk.jpg"),
        ("Eggs", 3.49, "Farm fresh eggs.", "eggs.jpg"),
        ("Cheese", 4.99, "Cheddar cheese block.", "cheese.jpg"),
    ],
    "Fruits & Vegetables": [
        ("Apple", 1.99, "Fresh red apples.", "apple.jpg"),
        ("Banana", 1.49, "Ripe bananas.", "banana.jpg"),
        ("Tomato", 2.49, "Juicy tomatoes.", "tomato.jpg"),
    ],
    "Bakery": [
        ("Bread", 2.99, "Whole wheat bread loaf.", "bread.jpg"),
        ("Croissant", 3.49, "Buttery croissant.", "croissant.jpg"),
        ("Muffin", 2.99, "Chocolate chip muffin.", "muffin.jpg"),
    ],
    "Meat & Seafood": [
        ("Chicken Breast", 6.99, "Boneless chicken breast.", "chicken.jpg"),
        ("Salmon", 12.99, "Fresh Atlantic salmon.", "salmon.jpg"),
        ("Shrimp", 9.99, "Raw shrimp pack.", "shrimp.jpg"),
    ],
    "Snacks & Beverages": [
        ("Chips", 2.49, "Crispy salted chips.", "chips.jpg"),
        ("Soda", 1.99, "Refreshing soft drink.", "soda.jpg"),
        ("Cookies", 3.49, "Chocolate cookies.", "cookies.jpg"),
    ],
    "Pantry Essentials": [
        ("Rice", 4.99, "Long grain rice.", "rice.jpg"),
        ("Pasta", 2.49, "Italian pasta pack.", "pasta.jpg"),
        ("Oil", 6.99, "Sunflower cooking oil.", "oil.jpg"),
    ],
    "Frozen Foods": [
        ("Frozen Pizza", 5.99, "Cheese frozen pizza.", "pizza.jpg"),
        ("Frozen Veggies", 3.99, "Mixed vegetables.", "frozen_veggies.jpg"),
        ("Ice Cream", 4.49, "Vanilla ice cream tub.", "icecream.jpg"),
    ],
    "Household Supplies": [
        ("Detergent", 7.99, "Laundry detergent.", "detergent.jpg"),
        ("Dish Soap", 2.99, "Lemon dish soap.", "dishsoap.jpg"),
        ("Tissues", 1.99, "Soft tissue box.", "tissues.jpg"),
    ],
    "Personal Care": [
        ("Shampoo", 5.99, "Anti-dandruff shampoo.", "shampoo.jpg"),
        ("Soap", 1.49, "Bathing soap bar.", "soap.jpg"),
        ("Toothpaste", 3.49, "Mint toothpaste.", "toothpaste.jpg"),
    ],
    "Baby Care": [
        ("Baby Lotion", 4.99, "Gentle baby lotion.", "baby_lotion.jpg"),
        ("Diapers", 9.99, "Pack of diapers.", "diapers.jpg"),
        ("Baby Wipes", 3.49, "Soft baby wipes.", "baby_wipes.jpg"),
    ],
    "Pet Supplies": [
        ("Dog Food", 8.99, "Dry dog food.", "dog_food.jpg"),
        ("Cat Litter", 6.99, "Clumping cat litter.", "cat_litter.jpeg"),
        ("Pet Shampoo", 4.99, "Pet grooming shampoo.", "pet_shampoo.jpg"),
    ],
    "Spices & Masalas": [
        ("Turmeric", 2.49, "Pure turmeric powder.", "turmeric.jpg"),
        ("Chili Powder", 2.99, "Red chili powder.", "chili.jpg"),
        ("Garam Masala", 3.49, "Indian garam masala.", "garam_masala.jpg"),
    ],
}

def add_products():
    print("Adding products...\n")

    store = Store.objects.first()
    if not store:
        print("❌ No store found.")
        return

    for category_name, items in PRODUCT_DATA.items():
        try:
            category = Category.objects.get(name__iexact=category_name)
        except Category.DoesNotExist:
            print(f"❌ Category not found: {category_name}")
            continue

        print(f"📂 Category: {category_name}")

        for name, price, description, image_file in items:

            # ⭐ FINAL DUPLICATE CHECK
            exists = Product.objects.filter(
                name__iexact=name.strip(),
                category=category
            ).exists()

            if exists:
                print(f"   ⚠ Already exists: {name}")
                continue

            Product.objects.create(
                name=name.strip(),
                description=description,
                price=price,
                stock=20,
                category=category,
                store=store,
                image=f"products/{image_file}"
            )
            print(f"   ✔ Added: {name}")

    print("\n🎉 Done! No duplicates added.")

if __name__ == "__main__":
    add_products()
