from django.test import TestCase, Client
from django.urls import reverse
from .models import Seller, Buyer, Product, Sale

class CRUDTests(TestCase):
    def setUp(self):
        self.seller = Seller.objects.create(name="Продавець 1", contact_info="test@test.com")
        self.buyer = Buyer.objects.create(name="Покупець 1", contact_info="buyer@test.com")
        self.product = Product.objects.create(name="Товар 1", price=100)

    def test_create_seller(self):
        response = self.client.post(reverse('dfgkkla:seller_create'), {'name': 'Новий', 'contact_info': 'new@test.com'})
        self.assertEqual(response.status_code, 302)
        self.assertEqual(Seller.objects.count(), 2)

    def test_update_seller(self):
        response = self.client.post(reverse('dfgkkla:seller_edit', args=[self.seller.pk]), {'name': 'Оновлений', 'contact_info': 'new@test.com'})
        self.assertEqual(response.status_code, 302)
        self.seller.refresh_from_db()
        self.assertEqual(self.seller.name, "Оновлений")

    def test_delete_seller(self):
        response = self.client.post(reverse('dfgkkla:seller_delete', args=[self.seller.pk]))
        self.assertEqual(response.status_code, 302)
        self.assertEqual(Seller.objects.count(), 0)

    def test_delete_buyer(self):
        response = self.client.post(reverse('dfgkkla:buyer_delete', args=[self.buyer.pk]))
        self.assertEqual(response.status_code, 302)
        self.assertEqual(Buyer.objects.count(), 0)

    def test_delete_product(self):
        response = self.client.post(reverse('dfgkkla:product_delete', args=[self.product.pk]))
        self.assertEqual(response.status_code, 302)
        self.assertEqual(Product.objects.count(), 0)

class ReportsTests(TestCase):
    def setUp(self):
        self.seller = Seller.objects.create(name="Продавець 1")
        self.buyer = Buyer.objects.create(name="Покупець 1")
        self.product = Product.objects.create(name="Товар 1", price=100)
        self.sale = Sale.objects.create(seller=self.seller, buyer=self.buyer, product=self.product, quantity=5, sale_date='2025-01-15')

    def test_sellers_buyers_report(self):
        response = self.client.get(reverse('dfgkkla:sellers_buyers_report'), {'seller_id': self.seller.pk})
        self.assertContains(response, self.buyer.name)

    def test_sales_by_date_report(self):
        response = self.client.get(reverse('dfgkkla:sales_by_date_report'), {'date': '2025-01-15'})
        self.assertContains(response, self.product.name)

    def test_daily_total_report(self):
        response = self.client.get(reverse('dfgkkla:daily_total_report'), {'date': '2025-01-15'})
        self.assertContains(response, '500')

    def test_top_product_report(self):
        response = self.client.get(reverse('dfgkkla:top_product_report'))
        self.assertContains(response, self.product.name)

    def test_top_seller_report(self):
        response = self.client.get(reverse('dfgkkla:top_seller_report'))
        self.assertContains(response, self.seller.name)