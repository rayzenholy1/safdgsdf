from django.urls import path
from . import views

app_name = 'dfgkkla'

urlpatterns = [
    # CRUD URLs
    path('sellers/', views.SellerListView.as_view(), name='seller_list'),
    path('sellers/create/', views.SellerCreateView.as_view(), name='seller_create'),
    path('sellers/<int:pk>/edit/', views.SellerUpdateView.as_view(), name='seller_edit'),
    path('sellers/<int:pk>/delete/', views.SellerDeleteView.as_view(), name='seller_delete'),
    
    path('buyers/', views.BuyerListView.as_view(), name='buyer_list'),
    path('buyers/create/', views.BuyerCreateView.as_view(), name='buyer_create'),
    path('buyers/<int:pk>/edit/', views.BuyerUpdateView.as_view(), name='buyer_edit'),
    path('buyers/<int:pk>/delete/', views.BuyerDeleteView.as_view(), name='buyer_delete'),
    
    path('products/', views.ProductListView.as_view(), name='product_list'),
    path('products/create/', views.ProductCreateView.as_view(), name='product_create'),
    path('products/<int:pk>/edit/', views.ProductUpdateView.as_view(), name='product_edit'),
    path('products/<int:pk>/delete/', views.ProductDeleteView.as_view(), name='product_delete'),
    
    path('sales/', views.SaleListView.as_view(), name='sale_list'),
    path('sales/create/', views.SaleCreateView.as_view(), name='sale_create'),
    path('sales/<int:pk>/edit/', views.SaleUpdateView.as_view(), name='sale_edit'),
    path('sales/<int:pk>/delete/', views.SaleDeleteView.as_view(), name='sale_delete'),
    
    # Reports
    path('reports/', views.reports_view, name='reports'),
    path('reports/sellers-buyers/', views.sellers_buyers_report, name='sellers_buyers_report'),
    path('reports/sales-by-date/', views.sales_by_date_report, name='sales_by_date_report'),
    path('reports/sellers-by-product/', views.sellers_by_product_report, name='sellers_by_product_report'),
    path('reports/buyers-by-product/', views.buyers_by_product_report, name='buyers_by_product_report'),
    path('reports/daily-total/', views.daily_total_report, name='daily_total_report'),
    path('reports/top-product/', views.top_product_report, name='top_product_report'),
    path('reports/top-seller/', views.top_seller_report, name='top_seller_report'),
    path('reports/top-buyer/', views.top_buyer_report, name='top_buyer_report'),
    path('reports/top-product-period/', views.top_product_period_report, name='top_product_period_report'),
    path('reports/top-seller-period/', views.top_seller_period_report, name='top_seller_period_report'),
    path('reports/top-buyer-period/', views.top_buyer_period_report, name='top_buyer_period_report'),
]