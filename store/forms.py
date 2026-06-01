from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from .models import User, ProductReview, Order, ContactMessage


# ─── Registration Form ─────────────────────────────────────────
class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=True)
    phone = forms.CharField(max_length=20, required=False)
    profile_photo = forms.ImageField(required=False)
    id_document   = forms.FileField(required=False)

    class Meta:
        model  = User
        fields = [
            'username', 'email', 'phone',
            'password1', 'password2',
            'profile_photo', 'id_document'
        ]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs['class'] = 'form-control'
        self.fields['profile_photo'].widget.attrs['class'] = 'form-control'
        self.fields['id_document'].widget.attrs['class']   = 'form-control'


# ─── Login Form ────────────────────────────────────────────────
class LoginForm(AuthenticationForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs['class'] = 'form-control'
            field.widget.attrs['placeholder'] = field.label


# ─── Forgot Password Form ──────────────────────────────────────
class ForgotPasswordForm(forms.Form):
    email = forms.EmailField(
        widget=forms.EmailInput(attrs={
            'class':       'form-control',
            'placeholder': 'Enter your registered email'
        })
    )


# ─── Profile Update Form ───────────────────────────────────────
class ProfileUpdateForm(forms.ModelForm):
    class Meta:
        model  = User
        fields = [
            'first_name', 'last_name', 'email',
            'phone', 'address', 'city', 'postal_code',
            'profile_photo', 'id_document'
        ]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs['class'] = 'form-control'


# ─── Product Review Form ───────────────────────────────────────
class ReviewForm(forms.ModelForm):
    rating = forms.ChoiceField(
        choices=[(i, f'{i} Star{"s" if i > 1 else ""}') for i in range(1, 6)],
        widget=forms.Select(attrs={'class': 'form-select'})
    )

    class Meta:
        model  = ProductReview
        fields = ['rating', 'comment']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['comment'].widget.attrs.update({
            'class':       'form-control',
            'rows':        3,
            'placeholder': 'Share your experience with this product...'
        })


# ─── Checkout / Order Form ─────────────────────────────────────
class CheckoutForm(forms.ModelForm):
    PAYMENT_CHOICES = [
        ('card', '💳 Credit / Debit Card'),
        ('cash', '💵 Cash on Delivery'),
    ]
    payment_method = forms.ChoiceField(
        choices=PAYMENT_CHOICES,
        widget=forms.RadioSelect(attrs={'class': 'form-check-input'})
    )
    address_proof = forms.FileField(
        required=False,
        widget=forms.FileInput(attrs={'class': 'form-control'})
    )

    class Meta:
        model  = Order
        fields = [
            'full_name', 'phone', 'address',
            'city', 'postal_code',
            'payment_method', 'address_proof'
        ]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for name, field in self.fields.items():
            if name not in ('payment_method', 'address_proof'):
                field.widget.attrs['class'] = 'form-control'
        self.fields['full_name'].widget.attrs['placeholder']  = 'Your full name'
        self.fields['phone'].widget.attrs['placeholder']      = '+1 (555) 000-0000'
        self.fields['address'].widget.attrs['placeholder']    = '123 Main Street'
        self.fields['city'].widget.attrs['placeholder']       = 'Windsor'
        self.fields['postal_code'].widget.attrs['placeholder']= 'N9A 1A1'


# ─── Search Form ───────────────────────────────────────────────
class SearchForm(forms.Form):
    query    = forms.CharField(
        required=False,
        widget=forms.TextInput(attrs={
            'class':       'form-control',
            'placeholder': 'Search for products...'
        })
    )
    category = forms.CharField(
        required=False,
        widget=forms.Select(attrs={'class': 'form-select'})
    )

    def __init__(self, *args, categories=None, **kwargs):
        super().__init__(*args, **kwargs)
        if categories:
            choices = [('', 'All Categories')] + [
                (c.slug, c.name) for c in categories
            ]
            self.fields['category'].widget.choices = choices


# ─── Contact Form ──────────────────────────────────────────────
class ContactForm(forms.ModelForm):
    class Meta:
        model  = ContactMessage
        fields = ['name', 'email', 'message']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['name'].widget.attrs.update({
            'class': 'form-control', 'placeholder': 'Your name'
        })
        self.fields['email'].widget.attrs.update({
            'class': 'form-control', 'placeholder': 'your@email.com'
        })
        self.fields['message'].widget.attrs.update({
            'class': 'form-control', 'rows': 5,
            'placeholder': 'How can we help you?'
        })