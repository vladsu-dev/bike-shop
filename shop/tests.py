from django.test import TestCase
from django.urls import reverse

from .models import Basket, Bike, Frame, Order, Seat, Tire


class BikeShopTests(TestCase):
    def setUp(self):
        self.frame = Frame.objects.create(color='red', quantity=1)
        self.seat = Seat.objects.create(color='black', quantity=1)
        self.tire = Tire.objects.create(type='road', quantity=2)
        self.basket = Basket.objects.create(quantity=1)
        self.bike = Bike.objects.create(
            name='Roadster',
            description='Fast city bike',
            has_basket=True,
            frame=self.frame,
            tire=self.tire,
            seat=self.seat,
        )

    def test_catalog_lists_bikes(self):
        response = self.client.get(reverse('bike_list'))
        self.assertContains(response, 'Roadster')

    def test_detail_shows_order_form_when_parts_are_available(self):
        response = self.client.get(reverse('bike_detail', args=[self.bike.pk]))
        self.assertContains(response, 'Order')
        self.assertNotContains(response, 'currently not available')

    def test_order_creates_order_and_reserves_parts(self):
        response = self.client.post(
            reverse('bike_detail', args=[self.bike.pk]),
            {'name': 'Vlad', 'surname': 'Subarev', 'phone_number': '+7 900 000-00-00'},
        )
        order = Order.objects.get()
        self.assertRedirects(response, reverse('order_page', args=[order.id]))

        self.frame.refresh_from_db()
        self.seat.refresh_from_db()
        self.tire.refresh_from_db()
        self.basket.refresh_from_db()
        self.assertEqual(self.frame.quantity, 0)
        self.assertEqual(self.seat.quantity, 0)
        self.assertEqual(self.tire.quantity, 0)
        self.assertEqual(self.basket.quantity, 0)

        page = self.client.get(reverse('order_page', args=[order.id]))
        self.assertContains(page, 'Thanks for your order!')
        self.assertContains(page, f'Your order number is {order.id}')

    def test_out_of_stock_bike_cannot_be_ordered(self):
        self.frame.quantity = 0
        self.frame.save()
        response = self.client.post(
            reverse('bike_detail', args=[self.bike.pk]),
            {'name': 'Vlad', 'surname': 'Subarev', 'phone_number': '+7 900 000-00-00'},
        )
        self.assertContains(response, 'currently not available')
        self.assertEqual(Order.objects.count(), 0)

    def test_unknown_bike_returns_404(self):
        self.assertEqual(self.client.get(reverse('bike_detail', args=[999])).status_code, 404)
