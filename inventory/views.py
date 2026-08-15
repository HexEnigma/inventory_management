from rest_framework import generics, status
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny
from django.db.models import Sum
from django.contrib.auth import get_user_model

from .models import UserProfile, CustomerCategory, Product, Invoice
from .serializers import (
    UserRegistrationSerializer,
    UserProfileSerializer,
    CustomerCategorySerializer,
    ProductSerializer,
    InvoiceSerializer,
)
from .permissions import IsAuthenticatedOrReadOnly

User = get_user_model()


# ─────────────────────────────────────────
# USER REGISTRATION
# ─────────────────────────────────────────

class UserRegistrationView(generics.CreateAPIView):
    """
    POST /api/register/
    Open to anyone. Creates user + profile.
    """
    serializer_class = UserRegistrationSerializer
    permission_classes = [AllowAny]


# ─────────────────────────────────────────
# USER PROFILE
# ─────────────────────────────────────────

class UserProfileView(generics.RetrieveUpdateAPIView):
    """
    GET   /api/profile/   → view own profile
    PUT   /api/profile/   → full update
    PATCH /api/profile/   → partial update
    Always returns the profile of the currently authenticated user.
    """
    serializer_class = UserProfileSerializer
    permission_classes = [IsAuthenticated]

    def get_object(self):
        # get_or_create is a safety net in case profile wasn't created at registration
        profile, created = UserProfile.objects.get_or_create(
            user=self.request.user
        )
        return profile


# ─────────────────────────────────────────
# CUSTOMER CATEGORY
# ─────────────────────────────────────────

class CustomerCategoryListCreateView(generics.ListCreateAPIView):
    """
    GET  /api/categories/  → list all
    POST /api/categories/  → create new
    Requires authentication for both.
    """
    queryset = CustomerCategory.objects.all()
    serializer_class = CustomerCategorySerializer
    permission_classes = [IsAuthenticated]


class CustomerCategoryDetailView(generics.RetrieveUpdateDestroyAPIView):
    """
    GET    /api/categories/<id>/  → retrieve
    PUT    /api/categories/<id>/  → full update
    PATCH  /api/categories/<id>/  → partial update
    DELETE /api/categories/<id>/  → delete
    """
    queryset = CustomerCategory.objects.all()
    serializer_class = CustomerCategorySerializer
    permission_classes = [IsAuthenticated]


# ─────────────────────────────────────────
# PRODUCT
# ─────────────────────────────────────────

class ProductListCreateView(generics.ListCreateAPIView):
    """
    GET  /api/products/  → anyone can list
    POST /api/products/  → auth required
    """
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]


class ProductDetailView(generics.RetrieveUpdateDestroyAPIView):
    """
    GET    /api/products/<id>/  → anyone can read
    PUT    /api/products/<id>/  → auth required
    PATCH  /api/products/<id>/  → auth required
    DELETE /api/products/<id>/  → auth required
    """
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]


# ─────────────────────────────────────────
# INVOICE
# ─────────────────────────────────────────

class InvoiceListCreateView(generics.ListCreateAPIView):
    """
    GET  /api/invoices/  → anyone can list
    POST /api/invoices/  → auth required
    """
    queryset = Invoice.objects.all()
    serializer_class = InvoiceSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]


class InvoiceDetailView(generics.RetrieveUpdateDestroyAPIView):
    """
    GET    /api/invoices/<id>/  → anyone can read
    PUT    /api/invoices/<id>/  → auth required
    PATCH  /api/invoices/<id>/  → auth required
    DELETE /api/invoices/<id>/  → auth required
    """
    queryset = Invoice.objects.all()
    serializer_class = InvoiceSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]


# ─────────────────────────────────────────
# INVOICE REPORT / SUMMARY
# ─────────────────────────────────────────

class InvoiceReportView(APIView):
    """
    GET /api/invoices/report/
    Returns summary of all invoices.
    Requires authentication.

    Calculations:
      total_invoices       = count of all Invoice rows
      total_products_sold  = sum of all Invoice.quantity values
      total_sales          = sum of (Invoice.price × Invoice.quantity)
    """
    permission_classes = [IsAuthenticated]

    def get(self, request):
        invoices = Invoice.objects.all()

        total_invoices = invoices.count()

        total_products_sold = invoices.aggregate(
            total=Sum('quantity')
        )['total'] or 0

        # Multiply price × quantity per invoice, then sum all
        total_sales = sum(
            inv.price * inv.quantity for inv in invoices
        )

        return Response({
            "total_invoices": total_invoices,
            "total_products_sold": total_products_sold,
            "total_sales": float(total_sales),
        }, status=status.HTTP_200_OK)