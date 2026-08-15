from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, UserProfile, CustomerCategory, Product, Invoice


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    pass


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    pass


@admin.register(CustomerCategory)
class CustomerCategoryAdmin(admin.ModelAdmin):
    pass


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    pass


@admin.register(Invoice)
class InvoiceAdmin(admin.ModelAdmin):
    pass