from django.urls import path
from .views import (
    ProductListView, ProductDetailView,
    ProductCreateView, OrderCreateView,
    OrderSummaryView, get_product_price,
    CategoryDetailView
)

urlpatterns = [
    path('products/', ProductListView.as_view(), name='products'),
    path('products/add/', ProductCreateView.as_view(), name='add_product'),
    path('products/<slug:slug>/', ProductDetailView.as_view(), name='product_detail'),
    path('category/<slug:slug>/', CategoryDetailView.as_view(), name='category_detail'),
    path('order/create/', OrderCreateView.as_view(), name='order_create'),
    path('order/<int:order_id>/', OrderSummaryView.as_view(), name='order_summary'),
    path('ajax/get-product-price/', get_product_price, name='get_product_price'),
]