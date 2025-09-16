from django.contrib import admin
from django.urls import path
from .views import home,cart, checkout,contact_us
from . import views

urlpatterns = [
    path('', home, name='home'),
    path('cart/', cart, name='cart'),
    path('cart/add/<int:product_id>', views.add_to_cart, name='add_to_cart'),
    path('cart/remove/<int:product_id>', views.remove_from_cart, name='remove_from_cart'),
    path('checkout/', checkout, name='checkout'),
    path('contact-us/', contact_us, name='contact-us'),
    path('signup/', views.signup_view, name='signup_view'),
    path('login/', views.login_view, name='login'),
    path('product/', views.product, name='product'),
    path('product/<int:id>/', views.product_detail, name='product_detail'),
    path('logout/', views.logout_view, name='logout'),
]
