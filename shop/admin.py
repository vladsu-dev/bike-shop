from django.contrib import admin

from .models import Frame, Seat, Tire, Basket, Bike, Order


@admin.register(Frame)
class FrameAdmin(admin.ModelAdmin):
    list_display = ('id', 'color', 'quantity')


@admin.register(Seat)
class SeatAdmin(admin.ModelAdmin):
    list_display = ('id', 'color', 'quantity')


@admin.register(Tire)
class TireAdmin(admin.ModelAdmin):
    list_display = ('id', 'type', 'quantity')


@admin.register(Basket)
class BasketAdmin(admin.ModelAdmin):
    list_display = ('id', 'quantity')


@admin.register(Bike)
class BikeAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'frame', 'tire', 'seat', 'has_basket')


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'bike', 'name', 'surname', 'phone_number', 'status')
    list_filter = ('status',)
