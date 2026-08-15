from django.db import models
from django.contrib.auth.models import AbstractUser
from .managers import CustomUserManager


class User(AbstractUser):
    """
    Custom user model extending AbstractUser.
    AbstractUser keeps all built-in Django auth functionality.
    We attach the custom manager so create_user/create_superuser work correctly.
    """
    email = models.EmailField(unique=True)
    objects = CustomUserManager()

    def __str__(self):
        return self.username


class UserProfile(models.Model):
    """
    Extra profile information for each User.
    OneToOneField ensures one profile per user.
    Created automatically when a user registers.
    """
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name='profile'
    )
    phone = models.CharField(max_length=20, blank=True)
    address = models.TextField(blank=True)

    def __str__(self):
        return f"Profile of {self.user.username}"


class CustomerCategory(models.Model):
    """
    Represents a category of customer (e.g. Retail, Wholesale).
    Used as the 'customer' reference inside an Invoice.
    """
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name_plural = "Customer Categories"


class Product(models.Model):
    """
    A product that can be referenced inside an Invoice.
    """
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return self.name


class Invoice(models.Model):
    """
    An inventory invoice linking a CustomerCategory and a Product.
    - customer  → which CustomerCategory
    - product   → which Product
    - quantity  → units sold
    - price     → per-unit price at time of invoice (independent of Product.price)
    """
    customer = models.ForeignKey(
        CustomerCategory,
        on_delete=models.PROTECT,
        related_name='invoices'
    )
    product = models.ForeignKey(
        Product,
        on_delete=models.PROTECT,
        related_name='invoices'
    )
    quantity = models.PositiveIntegerField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Invoice #{self.pk} - {self.customer} - {self.product}"