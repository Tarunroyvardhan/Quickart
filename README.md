# QuickCarts

QuickCart is a full-stack grocery and daily essentials shopping application built with Django. It allows users to browse products, manage a shopping cart, save items to a wishlist, place orders, submit product reviews, and manage their account through a responsive web interface.

## Features

* User registration, login, logout, and password reset
* Product browsing by category
* Product search and filtering
* Product detail pages
* Product ratings and reviews
* Shopping cart management
* Wishlist functionality
* Checkout with card or cash-on-delivery options
* Order confirmation and order history
* User profile management
* Contact form
* Django Admin dashboard
* Product, category, profile, and document image uploads
* Responsive Bootstrap user interface

## Technology Stack

* Python
* Django 6
* SQLite
* HTML
* CSS
* Bootstrap 5
* Bootstrap Icons
* Django Templates

## Project Structure

```text
Quickart/
├── manage.py
├── quickcart/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
├── store/
│   ├── migrations/
│   ├── static/
│   ├── templates/
│   ├── admin.py
│   ├── forms.py
│   ├── insert_products.py
│   ├── models.py
│   ├── urls.py
│   └── views.py
├── media/
└── db.sqlite3
```

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/Tarunroyvardhan/Quickart.git
cd Quickart
```

### 2. Create a virtual environment

#### Windows PowerShell

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

#### Windows Command Prompt

```cmd
python -m venv .venv
.venv\Scripts\activate
```

#### macOS or Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install --upgrade pip
pip install Django==6.0.5 Pillow
```

### 4. Apply database migrations

```bash
python manage.py migrate
```

### 5. Create an administrator account

```bash
python manage.py createsuperuser
```

Enter a username, email address, and password when prompted.

### 6. Run the development server

```bash
python manage.py runserver
```

Open the application in your browser:

```text
http://127.0.0.1:8000/
```

Open Django Admin:

```text
http://127.0.0.1:8000/admin/
```

## Loading Sample Products

The project includes a product insertion script.

Before running the script, ensure that at least one store and the required product categories exist in the database.

Run:

```bash
python store/insert_products.py
```

The script checks whether a product already exists in the same category before adding it.

## Main Routes

| Route               | Description           |
| ------------------- | --------------------- |
| `/`                 | Home page             |
| `/products/`        | Product catalogue     |
| `/products/<id>/`   | Product details       |
| `/register/`        | User registration     |
| `/login/`           | User login            |
| `/logout/`          | User logout           |
| `/forgot-password/` | Password reset        |
| `/profile/`         | User profile          |
| `/cart/`            | Shopping cart         |
| `/checkout/`        | Checkout              |
| `/orders/`          | Order history         |
| `/wishlist/`        | Wishlist              |
| `/history/`         | User activity history |
| `/about/`           | About page            |
| `/contact/`         | Contact page          |
| `/admin/`           | Django administration |

## Main Models

The application contains the following main database models:

* User
* Category
* Store
* Product
* ProductReview
* Cart
* CartItem
* Order
* OrderItem
* Wishlist
* ContactMessage

## Email Configuration

The application currently uses Django's console email backend for development.

Password reset emails are displayed in the terminal where the Django server is running.

For production use, configure SMTP credentials using environment variables. Do not commit real passwords, secret keys, or email credentials to the repository.

## Development Notes

* SQLite is used as the default database.
* Uploaded files are stored locally in the `media` directory.
* Debug mode is enabled for development.
* The payment flow is a demonstration implementation and is not connected to a real payment gateway.
* Production deployment should use environment variables for secrets.
* Configure `ALLOWED_HOSTS` before deployment.
* Disable `DEBUG` in production.
* Use secure storage and a production-ready database for deployment.

## Contributing

1. Create a new branch.

```bash
git checkout -b feature/your-feature-name
```

2. Make your changes.

3. Test the application.

4. Commit your changes.

```bash
git add .
git commit -m "feat: describe your change"
```

5. Push the branch.

```bash
git push origin feature/your-feature-name
```

6. Open a pull request on GitHub.

## Repository

GitHub repository:

```text
https://github.com/Tarunroyvardhan/Quickart
```
