from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from .models import Seller, Buyer, Product, Sale, Report
from django.db.models import Sum, F
from datetime import datetime

# CRUD Views
class SellerListView(ListView):
    model = Seller
    template_name = 'dfgkkla/seller_list.html'
    context_object_name = 'sellers'

class SellerCreateView(CreateView):
    model = Seller
    template_name = 'dfgkkla/seller_form.html'
    fields = ['name', 'contact_info']
    success_url = reverse_lazy('dfgkkla:seller_list')

class SellerUpdateView(UpdateView):
    model = Seller
    template_name = 'dfgkkla/seller_form.html'
    fields = ['name', 'contact_info']
    success_url = reverse_lazy('dfgkkla:seller_list')

class SellerDeleteView(DeleteView):
    model = Seller
    template_name = 'dfgkkla/seller_confirm_delete.html'
    success_url = reverse_lazy('dfgkkla:seller_list')

class BuyerListView(ListView):
    model = Buyer
    template_name = 'dfgkkla/buyer_list.html'
    context_object_name = 'buyers'

class BuyerCreateView(CreateView):
    model = Buyer
    template_name = 'dfgkkla/buyer_form.html'
    fields = ['name', 'contact_info']
    success_url = reverse_lazy('dfgkkla:buyer_list')

class BuyerUpdateView(UpdateView):
    model = Buyer
    template_name = 'dfgkkla/buyer_form.html'
    fields = ['name', 'contact_info']
    success_url = reverse_lazy('dfgkkla:buyer_list')

class BuyerDeleteView(DeleteView):
    model = Buyer
    template_name = 'dfgkkla/buyer_confirm_delete.html'
    success_url = reverse_lazy('dfgkkla:buyer_list')

class ProductListView(ListView):
    model = Product
    template_name = 'dfgkkla/product_list.html'
    context_object_name = 'products'

class ProductCreateView(CreateView):
    model = Product
    template_name = 'dfgkkla/product_form.html'
    fields = ['name', 'description', 'price']
    success_url = reverse_lazy('dfgkkla:product_list')

class ProductUpdateView(UpdateView):
    model = Product
    template_name = 'dfgkkla/product_form.html'
    fields = ['name', 'description', 'price']
    success_url = reverse_lazy('dfgkkla:product_list')

class ProductDeleteView(DeleteView):
    model = Product
    template_name = 'dfgkkla/product_confirm_delete.html'
    success_url = reverse_lazy('dfgkkla:product_list')

class SaleListView(ListView):
    model = Sale
    template_name = 'dfgkkla/sale_list.html'
    context_object_name = 'sales'

class SaleCreateView(CreateView):
    model = Sale
    template_name = 'dfgkkla/sale_form.html'
    fields = ['seller', 'buyer', 'product', 'quantity', 'sale_date']
    success_url = reverse_lazy('dfgkkla:sale_list')

class SaleUpdateView(UpdateView):
    model = Sale
    template_name = 'dfgkkla/sale_form.html'
    fields = ['seller', 'buyer', 'product', 'quantity', 'sale_date']
    success_url = reverse_lazy('dfgkkla:sale_list')

class SaleDeleteView(DeleteView):
    model = Sale
    template_name = 'dfgkkla/sale_confirm_delete.html'
    success_url = reverse_lazy('dfgkkla:sale_list')

# Report Views
def reports_view(request):
    return render(request, 'dfgkkla/reports.html')

def sellers_buyers_report(request):
    seller_id = request.GET.get('seller_id')
    if seller_id:
        buyers = Buyer.objects.filter(sales__seller_id=seller_id).distinct()
    else:
        buyers = []
    sellers = Seller.objects.all()
    return render(request, 'dfgkkla/sellers_buyers_report.html', {'sellers': sellers, 'buyers': buyers})

def sales_by_date_report(request):
    date = request.GET.get('date')
    if date:
        sales = Sale.objects.filter(sale_date=date)
    else:
        sales = []
    return render(request, 'dfgkkla/sales_by_date_report.html', {'sales': sales, 'date': date})

def sellers_by_product_report(request):
    product_id = request.GET.get('product_id')
    if product_id:
        sellers = Seller.objects.filter(sales__product_id=product_id).distinct()
    else:
        sellers = []
    products = Product.objects.all()
    return render(request, 'dfgkkla/sellers_by_product_report.html', {'products': products, 'sellers': sellers})

def buyers_by_product_report(request):
    product_id = request.GET.get('product_id')
    if product_id:
        buyers = Buyer.objects.filter(sales__product_id=product_id).distinct()
    else:
        buyers = []
    products = Product.objects.all()
    return render(request, 'dfgkkla/buyers_by_product_report.html', {'products': products, 'buyers': buyers})

def daily_total_report(request):
    date = request.GET.get('date')
    if date:
        total = Sale.objects.filter(sale_date=date).aggregate(total=Sum('total_price'))['total'] or 0
    else:
        total = 0
    return render(request, 'dfgkkla/daily_total_report.html', {'total': total, 'date': date})

def top_product_report(request):
    product = Sale.objects.values('product__name').annotate(total_quantity=Sum('quantity')).order_by('-total_quantity').first()
    return render(request, 'dfgkkla/top_product_report.html', {'product': product})

def top_seller_report(request):
    seller = Sale.objects.values('seller__name').annotate(total_sales=Sum('total_price')).order_by('-total_sales').first()
    return render(request, 'dfgkkla/top_seller_report.html', {'seller': seller})

def top_buyer_report(request):
    buyer = Sale.objects.values('buyer__name').annotate(total_purchases=Sum('total_price')).order_by('-total_purchases').first()
    return render(request, 'dfgkkla/top_buyer_report.html', {'buyer': buyer})

def top_product_period_report(request):
    start_date = request.GET.get('start_date')
    end_date = request.GET.get('end_date')
    if start_date and end_date:
        product = Sale.objects.filter(sale_date__range=[start_date, end_date]).values('product__name').annotate(total_quantity=Sum('quantity')).order_by('-total_quantity').first()
    else:
        product = None
    return render(request, 'dfgkkla/top_product_period_report.html', {'product': product, 'start_date': start_date, 'end_date': end_date})

def top_seller_period_report(request):
    start_date = request.GET.get('start_date')
    end_date = request.GET.get('end_date')
    if start_date and end_date:
        seller = Sale.objects.filter(sale_date__range=[start_date, end_date]).values('seller__name').annotate(total_sales=Sum('total_price')).order_by('-total_sales').first()
    else:
        seller = None
    return render(request, 'dfgkkla/top_seller_period_report.html', {'seller': seller, 'start_date': start_date, 'end_date': end_date})

def top_buyer_period_report(request):
    start_date = request.GET.get('start_date')
    end_date = request.GET.get('end_date')
    if start_date and end_date:
        buyer = Sale.objects.filter(sale_date__range=[start_date, end_date]).values('buyer__name').annotate(total_purchases=Sum('total_price')).order_by('-total_purchases').first()
    else:
        buyer = None
    return render(request, 'dfgkkla/top_buyer_period_report.html', {'buyer': buyer, 'start_date': start_date, 'end_date': end_date})