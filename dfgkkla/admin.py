from django.contrib import admin
from .models import Seller, Buyer, Product, Sale, Report

@admin.register(Seller)
class SellerAdmin(admin.ModelAdmin):
    list_display = ['name', 'contact_info']

@admin.register(Buyer)
class BuyerAdmin(admin.ModelAdmin):
    list_display = ['name', 'contact_info']

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['name', 'price']

@admin.register(Sale)
class SaleAdmin(admin.ModelAdmin):
    list_display = ['seller', 'buyer', 'product', 'quantity', 'sale_date', 'total_price']

@admin.register(Report)
class ReportAdmin(admin.ModelAdmin):
    list_display = ['report_type', 'created_at']