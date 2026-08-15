from rest_framework import serializers
from django.contrib.auth import get_user_model
from .models import UserProfile, CustomerCategory, Product, Invoice

User = get_user_model()


# ─────────────────────────────────────────
# USER REGISTRATION
# ─────────────────────────────────────────

class UserRegistrationSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=6)

    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'password']

    def validate_email(self, value):
        if User.objects.filter(email=value).exists():
            raise serializers.ValidationError(
                "A user with this email already exists."
            )
        return value

    def validate_username(self, value):
        if not value.strip():
            raise serializers.ValidationError("Username cannot be blank.")
        return value

    def create(self, validated_data):
        user = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data['email'],
            password=validated_data['password'],
        )
        # Auto-create an empty profile for the new user
        UserProfile.objects.create(user=user)
        return user


# ─────────────────────────────────────────
# USER PROFILE
# ─────────────────────────────────────────

class UserProfileSerializer(serializers.ModelSerializer):
    username = serializers.CharField(source='user.username', read_only=True)
    email = serializers.EmailField(source='user.email', read_only=True)

    class Meta:
        model = UserProfile
        fields = ['id', 'username', 'email', 'phone', 'address']

    def validate_phone(self, value):
        if value and len(value) > 20:
            raise serializers.ValidationError(
                "Phone number cannot exceed 20 characters."
            )
        return value


# ─────────────────────────────────────────
# CUSTOMER CATEGORY
# ─────────────────────────────────────────

class CustomerCategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = CustomerCategory
        fields = ['id', 'name', 'description']

    def validate_name(self, value):
        if not value.strip():
            raise serializers.ValidationError(
                "Category name cannot be blank."
            )
        return value


# ─────────────────────────────────────────
# PRODUCT
# ─────────────────────────────────────────

class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = ['id', 'name', 'description', 'price']

    def validate_name(self, value):
        if not value.strip():
            raise serializers.ValidationError(
                "Product name cannot be blank."
            )
        return value

    def validate_price(self, value):
        if value <= 0:
            raise serializers.ValidationError(
                "Price must be greater than zero."
            )
        return value


# ─────────────────────────────────────────
# INVOICE
# ─────────────────────────────────────────

class InvoiceSerializer(serializers.ModelSerializer):
    # Human-readable names shown in GET responses
    customer_name = serializers.CharField(
        source='customer.name', read_only=True
    )
    product_name = serializers.CharField(
        source='product.name', read_only=True
    )

    class Meta:
        model = Invoice
        fields = [
            'id',
            'customer', 'customer_name',
            'product', 'product_name',
            'quantity', 'price',
            'created_at',
        ]

    def validate_quantity(self, value):
        if value <= 0:
            raise serializers.ValidationError(
                "Quantity must be greater than zero."
            )
        return value

    def validate_price(self, value):
        if value <= 0:
            raise serializers.ValidationError(
                "Price must be greater than zero."
            )
        return value