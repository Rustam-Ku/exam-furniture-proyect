from django.db import models
import pytz

# Create your models here.
class BaseModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    update_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True

class ContactModel(models.Model):
    full_name = models.CharField(max_length=255)
    email = models.EmailField(max_length=255)
    subject = models.CharField(max_length=255 , null=True ,blank=True)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    is_read = models.BooleanField(default=False)
    comment  = models.TextField(null=True , blank=True)



    def __str__(self):
        return f"{self.full_name} - {self.email}"
    
    class Meta:
        verbose_name = 'Contact'
        verbose_name_plural = 'Contacts'
    

class Newsletter(models.Model):
    email = models.EmailField(max_length=255, unique=True) 
    created_at = models.DateTimeField(auto_now_add=True)
    subscription_count = models.IntegerField(default=0) 

    def __str__(self):
        return self.email
    
    class Meta:
        verbose_name = 'Newsletter'
        verbose_name_plural = 'Newsletters'
    
class Users_Register(models.Model):
    first_name = models.CharField(max_length=255)
    last_name = models.CharField(max_length=255, null=True, blank=True)
    email = models.EmailField(max_length=255)
    password = models.CharField(max_length=128)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.email
    
    class Meta:
        db_table = "Registered_Users"

class Users_Login(models.Model):
    email = models.EmailField(max_length=255)
    password = models.CharField(max_length=128)
    status = models.BooleanField(default=False)
    active_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.email
    
    class Meta:
        verbose_name = 'User'
        verbose_name_plural = 'Users'

from datetime import datetime

import pytz
from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models

from apps.pages.models import BaseModel


class ProductCategory(BaseModel):
    title = models.CharField(max_length=128)

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = 'product category'
        verbose_name_plural = 'product categories'


class ProductCatalog(models.Model):
    CATEGORY = "category"
    MANUFACTURE = "manufacture"

    TYPE_CHOICES = [
        (CATEGORY, "Category"),
        (MANUFACTURE, "Manufacture"),
    ]

    title = models.CharField(max_length=128)
    type = models.CharField(max_length=20, choices=TYPE_CHOICES)

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = 'product catalog'
        verbose_name_plural = 'product catalogs'


class ProductColor(models.Model):
    title = models.CharField(max_length=128)
    code = models.CharField(max_length=6)

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = 'product color'
        verbose_name_plural = 'product colors'


class ProductModel(BaseModel):
    title = models.CharField(max_length=100)
    short_description = models.TextField()
    long_description = models.TextField()

    image = models.ImageField(upload_to='products/', null=True, blank=True)

    categories = models.ManyToManyField(ProductCategory, related_name='products')
    catalog = models.ForeignKey(ProductCatalog, on_delete=models.CASCADE, related_name='products')
    price = models.DecimalField(max_digits=10, decimal_places=2)

    discount = models.PositiveSmallIntegerField(
        null=True, blank=True,
        validators=[MaxValueValidator(100), MinValueValidator(1)]
    )

    def is_new(self):
        tashkent_tz = pytz.timezone('Asia/Tashkent')
        now = datetime.now(tashkent_tz)

        if self.created_at.tzinfo is None:
            created_at = tashkent_tz.localize(self.created_at)
        else:
            created_at = self.created_at.astimezone(tashkent_tz)

        diff = now - created_at
        return diff.days <= 3

    def is_discount(self):
        if self.discount:
            return self.discount > 0
        return False

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = 'product'
        verbose_name_plural = 'products'


class ProductQuantity(BaseModel):
    product = models.ForeignKey(ProductModel, on_delete=models.CASCADE, related_name='products_quantity')
    quantity = models.PositiveSmallIntegerField()
    colors = models.ForeignKey(ProductColor, on_delete=models.CASCADE, related_name='products_quantity')


class ProductImageModel(BaseModel):
    product = models.ForeignKey(ProductModel, on_delete=models.CASCADE, related_name='images')
    image = models.ImageField(upload_to='products/')

    def __str__(self):
        return self.product.title

    class Meta:
        verbose_name = 'product image'
        verbose_name_plural = 'product images'

        



    