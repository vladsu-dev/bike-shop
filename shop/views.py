from django.db import transaction
from django.http import Http404
from django.shortcuts import get_object_or_404, redirect, render

from .models import Basket, Bike, Order


def home(request):
    return redirect('bike_list')


def bike_list(request):
    bikes = Bike.objects.select_related('frame', 'tire', 'seat').all()
    return render(request, 'shop/bikes_list.html', {'bikes': bikes})


def _parts_available(bike):
    basket = Basket.objects.first()
    basket_quantity = basket.quantity if basket else 0
    if bike.frame.quantity < 1:
        return False
    if bike.seat.quantity < 1:
        return False
    if bike.tire.quantity < 2:
        return False
    if bike.has_basket and basket_quantity < 1:
        return False
    return True


def bike_detail(request, pk):
    bike = Bike.objects.select_related('frame', 'tire', 'seat').filter(pk=pk).first()
    if bike is None:
        raise Http404('Bike not found')

    available = _parts_available(bike)

    if request.method == 'POST':
        if not available:
            return render(request, 'shop/bike_detail.html', {'bike': bike, 'available': False})
        with transaction.atomic():
            bike = Bike.objects.select_related('frame', 'tire', 'seat').get(pk=pk)
            if not _parts_available(bike):
                return render(request, 'shop/bike_detail.html', {'bike': bike, 'available': False})
            order = Order.objects.create(
                bike=bike,
                name=request.POST.get('name', '').strip(),
                surname=request.POST.get('surname', '').strip(),
                phone_number=request.POST.get('phone_number', '').strip(),
                status=Order.PENDING,
            )
            frame = bike.frame
            frame.quantity -= 1
            frame.save(update_fields=['quantity'])
            seat = bike.seat
            seat.quantity -= 1
            seat.save(update_fields=['quantity'])
            tire = bike.tire
            tire.quantity -= 2
            tire.save(update_fields=['quantity'])
            if bike.has_basket:
                basket = Basket.objects.first()
                if basket is not None:
                    basket.quantity -= 1
                    basket.save(update_fields=['quantity'])
        return redirect('order_page', order_no=order.id)

    return render(request, 'shop/bike_detail.html', {'bike': bike, 'available': available})


def order_page(request, order_no):
    order = get_object_or_404(Order, pk=order_no)
    return render(request, 'shop/order_page.html', {'order': order})
