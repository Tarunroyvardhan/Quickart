from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from django.views.generic import ListView, DetailView
from .models import (
    Product, Category, Store, Cart, CartItem,
    Order, OrderItem, Wishlist, ProductReview
)
from .forms import (
    RegisterForm, LoginForm, ForgotPasswordForm,
    ProfileUpdateForm, CheckoutForm, ReviewForm,
    SearchForm, ContactForm
)

# ─────────────────────────────────────────────
# CLASS-BASED VIEWS
# ─────────────────────────────────────────────

class ProductListView(ListView):
    model               = Product
    template_name       = 'store/product_list.html'
    context_object_name = 'products'

    def get_queryset(self):
        queryset = Product.objects.all()
        query    = self.request.GET.get('query', '')
        category = self.request.GET.get('category', '')

        if query:
            queryset = queryset.filter(
                Q(name__icontains=query) |
                Q(description__icontains=query) |
                Q(category__name__icontains=query)
            )
            # Save to session search history
            history = self.request.session.get('search_history', [])
            if query not in history:
                history.insert(0, query)
                self.request.session['search_history'] = history[:10]

        if category:
            queryset = queryset.filter(category__slug=category)

        return queryset

    def get_context_data(self, **kwargs):
        context             = super().get_context_data(**kwargs)
        context['categories']        = Category.objects.all()
        context['query']             = self.request.GET.get('query', '')
        context['selected_category'] = self.request.GET.get('category', '')
        context['cart']              = get_or_create_cart(self.request)
        return context


class ProductDetailView(DetailView):
    model               = Product
    template_name       = 'store/product_detail.html'
    context_object_name = 'product'

    def get_context_data(self, **kwargs):
        context               = super().get_context_data(**kwargs)
        product               = self.get_object()
        context['reviews']    = product.reviews.all().order_by('-created_at')
        context['form']       = ReviewForm()
        context['cart']       = get_or_create_cart(self.request)
        context['in_wishlist'] = False
        if self.request.user.is_authenticated:
            context['in_wishlist'] = Wishlist.objects.filter(
                user=self.request.user, product=product
            ).exists()
        return context

    def post(self, request, *args, **kwargs):
        product = self.get_object()
        if not request.user.is_authenticated:
            return redirect('login')
        form = ReviewForm(request.POST)
        if form.is_valid():
            review         = form.save(commit=False)
            review.user    = request.user
            review.product = product
            review.save()
            messages.success(request, 'Review submitted!')
        return redirect('product_detail', pk=product.pk)

# ─────────────────────────────────────────────
# HELPERS
# ─────────────────────────────────────────────

def get_or_create_cart(request):
    """Return the cart for logged-in user or session guest."""
    if request.user.is_authenticated:
        cart, _ = Cart.objects.get_or_create(user=request.user)
    else:
        if not request.session.session_key:
            request.session.create()
        session_key = request.session.session_key
        cart, _ = Cart.objects.get_or_create(
            session_key=session_key, user=None
        )
    return cart


# ─────────────────────────────────────────────
# HOME
# ─────────────────────────────────────────────

def home(request):
    categories = Category.objects.all()
    featured   = Product.objects.filter(stock__gt=0).order_by('-id')[:8]
    cart       = get_or_create_cart(request)

    # Cookie-based visit counter
    visit_count = int(request.COOKIES.get('visit_count', 0)) + 1
    response = render(request, 'store/home.html', {
        'categories': categories,
        'featured':   featured,
        'cart':       cart,
    })
    response.set_cookie('visit_count', visit_count, max_age=86400)
    return response


# ─────────────────────────────────────────────
# PRODUCTS
# ─────────────────────────────────────────────

# ─────────────────────────────────────────────
# AUTH
# ─────────────────────────────────────────────

def register(request):
    if request.user.is_authenticated:
        return redirect('home')

    form = RegisterForm(request.POST or None, request.FILES or None)
    if request.method == 'POST':
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, f'Welcome to QuickCart, {user.username}!')
            return redirect('home')

    return render(request, 'store/register.html', {'form': form})


def user_login(request):
    if request.user.is_authenticated:
        return redirect('home')

    form = LoginForm(request, request.POST or None)
    if request.method == 'POST':
        if form.is_valid():
            user = form.get_user()
            login(request, user)

            # Merge guest cart into user cart
            session_key = request.session.session_key
            if session_key:
                guest_cart = Cart.objects.filter(
                    session_key=session_key, user=None
                ).first()
                if guest_cart:
                    user_cart, _ = Cart.objects.get_or_create(user=user)
                    for item in guest_cart.items.all():
                        existing = CartItem.objects.filter(
                            cart=user_cart, product=item.product
                        ).first()
                        if existing:
                            existing.quantity += item.quantity
                            existing.save()
                        else:
                            item.cart = user_cart
                            item.save()
                    guest_cart.delete()

            messages.success(request, f'Welcome back, {user.username}!')
            next_url = request.GET.get('next', 'home')
            return redirect(next_url)
        else:
            messages.error(request, 'Invalid username or password.')

    return render(request, 'store/login.html', {'form': form})


def user_logout(request):
    logout(request)
    messages.success(request, 'You have been logged out.')
    return redirect('home')


def forgot_password(request):
    form    = ForgotPasswordForm(request.POST or None)
    success = False

    if request.method == 'POST' and form.is_valid():
        # In production connect to Django's password reset email flow
        # For now we just show the success message
        success = True

    return render(request, 'store/forgot_password.html', {
        'form':    form,
        'success': success,
    })


# ─────────────────────────────────────────────
# PROFILE
# ─────────────────────────────────────────────

@login_required
def profile(request):
    form = ProfileUpdateForm(
        request.POST   or None,
        request.FILES  or None,
        instance=request.user
    )
    if request.method == 'POST':
        if form.is_valid():
            form.save()
            messages.success(request, 'Profile updated successfully!')
            return redirect('profile')

    orders       = Order.objects.filter(user=request.user).order_by('-created_at')
    wishlist     = Wishlist.objects.filter(user=request.user)
    visit_count  = request.COOKIES.get('visit_count', 1)

    return render(request, 'store/profile.html', {
        'form':        form,
        'orders':      orders,
        'wishlist':    wishlist,
        'visit_count': visit_count,
    })


# ─────────────────────────────────────────────
# CART
# ─────────────────────────────────────────────

def cart(request):
    cart = get_or_create_cart(request)
    return render(request, 'store/cart.html', {'cart': cart})


def add_to_cart(request, product_id):
    product = get_object_or_404(Product, pk=product_id)
    cart    = get_or_create_cart(request)

    item, created = CartItem.objects.get_or_create(
        cart=cart, product=product
    )
    if not created:
        item.quantity += 1
        item.save()

    messages.success(request, f'"{product.name}" added to cart!')
    return redirect(request.META.get('HTTP_REFERER', 'home'))


def remove_from_cart(request, item_id):
    item = get_object_or_404(CartItem, pk=item_id)
    item.delete()
    messages.success(request, 'Item removed from cart.')
    return redirect('cart')


def update_cart(request, item_id):
    item     = get_object_or_404(CartItem, pk=item_id)
    quantity = int(request.POST.get('quantity', 1))
    if quantity < 1:
        item.delete()
    else:
        item.quantity = quantity
        item.save()
    return redirect('cart')


# ─────────────────────────────────────────────
# CHECKOUT & ORDERS
# ─────────────────────────────────────────────

@login_required
def checkout(request):
    cart = get_or_create_cart(request)

    if cart.item_count == 0:
        messages.warning(request, 'Your cart is empty.')
        return redirect('cart')

    form = CheckoutForm(request.POST or None, request.FILES or None)

    if request.method == 'POST':
        if form.is_valid():
            order = form.save(commit=False)
            order.user         = request.user
            order.total_amount = cart.total
            order.save()

            # Move cart items to order items
            for item in cart.items.all():
                OrderItem.objects.create(
                    order    = order,
                    product  = item.product,
                    quantity = item.quantity,
                    price    = item.product.price,
                )

            # Clear the cart
            cart.items.all().delete()

            messages.success(request, 'Order placed successfully!')
            return redirect('order_confirmation', order_id=order.id)

    return render(request, 'store/checkout.html', {
        'form': form,
        'cart': cart,
    })

@login_required
def card_details(request):
    if request.method == 'POST':
        card_number = request.POST.get('card_number')
        expiry = request.POST.get('expiry')
        cvv = request.POST.get('cvv')

        # For now just redirect to confirmation
        return redirect('order_confirmation', order_id=1)

    return render(request, 'store/card_details.html')



@login_required
def order_confirmation(request, order_id):
    order = get_object_or_404(Order, pk=order_id, user=request.user)
    return render(request, 'store/order_confirmation.html', {
        'order': order
    })


@login_required
def order_history(request):
    orders = Order.objects.filter(
        user=request.user
    ).order_by('-created_at')
    return render(request, 'store/order_history.html', {
        'orders': orders
    })


# ─────────────────────────────────────────────
# WISHLIST
# ─────────────────────────────────────────────

@login_required
def wishlist(request):
    items = Wishlist.objects.filter(user=request.user)
    return render(request, 'store/wishlist.html', {'items': items})


@login_required
def toggle_wishlist(request, product_id):
    product = get_object_or_404(Product, pk=product_id)
    item    = Wishlist.objects.filter(
        user=request.user, product=product
    ).first()

    if item:
        item.delete()
        messages.success(request, f'"{product.name}" removed from wishlist.')
    else:
        Wishlist.objects.create(user=request.user, product=product)
        messages.success(request, f'"{product.name}" added to wishlist!')

    return redirect(request.META.get('HTTP_REFERER', 'home'))


# ─────────────────────────────────────────────
# USER HISTORY
# ─────────────────────────────────────────────

@login_required
def user_history(request):
    search_history = request.session.get('search_history', [])
    orders         = Order.objects.filter(
        user=request.user
    ).order_by('-created_at')[:5]
    visit_count    = request.COOKIES.get('visit_count', 1)

    return render(request, 'store/user_history.html', {
        'search_history': search_history,
        'orders':         orders,
        'visit_count':    visit_count,
    })


# ─────────────────────────────────────────────
# EXTRA PAGES
# ─────────────────────────────────────────────

def about(request):
    return render(request, 'store/about.html')


def contact(request):
    form    = ContactForm(request.POST or None)
    success = False

    if request.method == 'POST':
        if form.is_valid():
            form.save()
            success = True
            form    = ContactForm()

    return render(request, 'store/contact.html', {
        'form':    form,
        'success': success,
    })