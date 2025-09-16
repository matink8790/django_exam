from django.contrib.auth.models import AbstractUser
from django.db import models

class CustomUser(AbstractUser):
    # هر فیلد اضافی که لازم داری اضافه کن، مثلا:
    email = models.EmailField(unique=True)
    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = ["username"]
    phone_number = models.CharField(max_length=15, blank=True, null=True)
    def __str__(self):
        return self.username

class Product(models.Model) :
    image = models.ImageField(upload_to='images/', null=True, blank=True)
    name = models.CharField(max_length=100)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    def __str__(self):
        return self.name
    
class Comment(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='comments')
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    email = models.EmailField()
    subject_short = models.CharField(max_length=100)
    subject_long = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name} - {self.product.name}"