from django.contrib import admin
from .models import Category, Product, ProductImage


class ProductImageInline(admin.TabularInline):
    model = ProductImage
    extra = 1


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'parent', 'order', 'is_published']
    list_editable = ['order', 'is_published']
    list_filter = ['is_published']
    search_fields = ['name']
    prepopulated_fields = {'slug': ('name',)}


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'price', 'unit', 'in_stock', 'is_popular', 'is_published']
    list_editable = ['price', 'in_stock', 'is_popular', 'is_published']
    list_filter = ['category', 'is_published', 'is_popular', 'in_stock']
    search_fields = ['name', 'description']
    prepopulated_fields = {'slug': ('name',)}
    inlines = [ProductImageInline]
    fieldsets = (
        ('Основное', {
            'fields': ('name', 'slug', 'category', 'description')
        }),
        ('Цены и наличие', {
            'fields': ('price', 'unit', 'in_stock')
        }),
        ('Изображение', {
            'fields': ('image',)
        }),
        ('Дополнительно', {
            'fields': ('characteristics', 'is_popular', 'is_published')
        }),
    )