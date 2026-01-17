from django.contrib import admin
from .models import Category, Author, Product, Order, OrderLine


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug', 'parent']
    prepopulated_fields = {'slug': ('name',)} # Automatycznie tworzy slug podczas pisania nazwy


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['title', 'category', 'price', 'product_type', 'created_at']
    list_filter = ['category', 'product_type', 'created_at']
    search_fields = ['title', 'description']
    prepopulated_fields = {'slug': ('title',)}


class OrderLineInline(admin.TabularInline):
    model = OrderLine
    extra = 0


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ['id', 'user', 'status', 'order_date', 'total_cost']
    list_filter = ['status', 'order_date']
    inlines = [OrderLineInline]

admin.site.register(Author)