from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.contrib.auth import get_user_model
from django.contrib import messages
from .models import Product, Comment
# Create your views here.


User = get_user_model()

def home(request) :
    return render(request, 'index.html')

def cart(request) :
    cart = request.session.get('cart', {})
    items = []
    total = 0
    for pid, qty in cart.items():
        product = get_object_or_404(Product, id=pid)
        items.append({'product': product, 'quantity': qty, 'subtotal': product.price * qty})
        total += product.price * qty
    return render(request, 'cart.html', {'items': items, 'total': total})

def checkout(request) :
    return render(request, 'checkout.html')
def sign_up(request) :
    return render(request, 'sign-up.html')

@login_required
def contact_us(request):
    return render(request, 'contact-us.html')

def signup_view(request):
    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        email = request.POST.get('email', '').strip()
        password = request.POST.get('password', '')
        error = []

        if not username :
            error.append('نام کاربری لازم است')
        if not email :
            error.append('ایمیل لازم است')
        if not password :
            error.append('پسورد لازم است')
        if len(password) < 8:
            error.append('پسورد باید حداقل 8 کرکتر باشد')
        if User.objects.filter(username=username).exists():
            error.append('نام کاربری گرفته شده است')
        if User.objects.filter(email=email).exists():
            error.append('ایمیل ثبت قبلا شده است')
        if error:
            return render(request, 'sign-up.html', {'error':error})

        user = User.objects.create_user(
            username=username,
            email=email,
            password=password
            )
        messages.success(request, 'با موفقیت ساخته شد')
        return redirect('login')

    return render(request, 'sign-up.html')

def login_view(request) :
    print('callllelelleleeeleleeeeeeed')
    if request.method == "POST" :
        username = request.POST.get('username')
        password = request.POST.get('password')

        print(f"username : {username}, password : {password}")

        user = authenticate(request, username=username, password=password)

        
        errors = []


        if user is not None:
            login(request, user)
            return redirect("home")
        else:
            errors.append('ایمیل یا رمز عبور اشتباه است')
    return render(request, 'sign-in.html')

def product(request):
    products = Product.objects.all()
    return render(request, 'products.html', {'products': products})

def product_detail(request, id):
    product = get_object_or_404(Product, id=id)

    if request.method == 'POST':
        if request.user.is_authenticated:
            Comment.objects.create(
                product=product,
                first_name=request.POST.get('first_name'),
                last_name=request.POST.get('last_name'),
                email=request.POST.get('email'),
                subject_short=request.POST.get('subject_short'),
                subject_long=request.POST.get('subject_long'),
            )
            return redirect('product_detail', id=product.id)
        else:
            return redirect('login')
    comments_qs = Comment.objects.filter(product=product).order_by("-created_at")[:3]
    comments = list(comments_qs)[::-1]

    return render(request, 'product-details.html', {
        'product': product,
        'comments': comments,
    })

def add_to_cart(request, product_id):
    cart = request.session.get('cart', {})
    try:
        qty = int(request.POST.get('quantity', 1))
    except ValueError:
        qty = 1
    cart[str(product_id)] = cart.get(str(product_id), 0) + qty
    request.session['cart'] = cart
    return redirect('cart')

def remove_from_cart(request, product_id):
    cart = request.session.get('cart', {})
    if str(product_id) in cart:
        del cart[str(product_id)]
        request.session['cart'] = cart
    return redirect('cart')

def logout_view(request):
    logout(request)
    return redirect('home')