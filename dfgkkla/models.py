from django.db import models

class Seller(models.Model):
    name = models.CharField(max_length=100)
    contact_info = models.CharField(max_length=200, blank=True)

    def __str__(self):
        return self.name

class Buyer(models.Model):
    name = models.CharField(max_length=100)
    contact_info = models.CharField(max_length=200, blank=True)

    def __str__(self):
        return self.name

class Product(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return self.name

class Sale(models.Model):
    seller = models.ForeignKey(Seller, on_delete=models.CASCADE, related_name='sales')
    buyer = models.ForeignKey(Buyer, on_delete=models.CASCADE, related_name='sales')
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='sales')
    quantity = models.PositiveIntegerField(default=1)
    sale_date = models.DateField()
    total_price = models.DecimalField(max_digits=12, decimal_places=2, editable=False)

    def save(self, *args, **kwargs):
        self.total_price = self.product.price * self.quantity
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.product.name} - {self.quantity} шт."

class Report(models.Model):
    REPORT_TYPES = [
        ('sellers_buyers', 'Покупці вказаного продавця'),
        ('sales_by_date', 'Продажі за дату'),
        ('sellers_by_product', 'Продавці вказаного товару'),
        ('buyers_by_product', 'Покупці вказаного товару'),
        ('daily_total', 'Загальна сума продажу за день'),
        ('top_product', 'Найбільш продаваний товар'),
        ('top_seller', 'Найкращий продавець'),
        ('top_buyer', 'Найкращий покупець'),
        ('top_product_period', 'Найбільш продаваний товар за період'),
        ('top_seller_period', 'Найкращий продавець за період'),
        ('top_buyer_period', 'Найкращий покупець за період'),
    ]
    report_type = models.CharField(max_length=50, choices=REPORT_TYPES)
    created_at = models.DateTimeField(auto_now_add=True)
    parameters = models.JSONField(default=dict)
    result = models.JSONField(default=dict)

    def __str__(self):
        return f"{self.get_report_type_display()} - {self.created_at}"