from django.urls import path
from . import views

urlpatterns = [
    # ── User ────────────────────────────────────
    path('register/', views.UserRegistrationView.as_view(), name='user-register'),
    path('profile/',  views.UserProfileView.as_view(),      name='user-profile'),

    # ── Customer Categories ──────────────────────
    path('categories/',        views.CustomerCategoryListCreateView.as_view(), name='category-list'),
    path('categories/<int:pk>/', views.CustomerCategoryDetailView.as_view(),   name='category-detail'),

    # ── Products ─────────────────────────────────
    path('products/',        views.ProductListCreateView.as_view(), name='product-list'),
    path('products/<int:pk>/', views.ProductDetailView.as_view(),   name='product-detail'),

    # ── Invoices ─────────────────────────────────
    # IMPORTANT: report/ must come BEFORE <int:pk>/ to avoid URL conflict
    path('invoices/report/',   views.InvoiceReportView.as_view(),      name='invoice-report'),
    path('invoices/',          views.InvoiceListCreateView.as_view(),  name='invoice-list'),
    path('invoices/<int:pk>/', views.InvoiceDetailView.as_view(),      name='invoice-detail'),
]