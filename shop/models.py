from django.db import models


class Frame(models.Model):
    color = models.CharField(max_length=50)
    quantity = models.IntegerField(default=0)

    def __str__(self):
        return f'{self.color} frame'


class Seat(models.Model):
    color = models.CharField(max_length=50)
    quantity = models.IntegerField(default=0)

    def __str__(self):
        return f'{self.color} seat'


class Tire(models.Model):
    type = models.CharField(max_length=50)
    quantity = models.IntegerField(default=0)

    def __str__(self):
        return f'{self.type} tire'


class Basket(models.Model):
    quantity = models.IntegerField(default=0)

    def __str__(self):
        return f'Basket ({self.quantity} available)'


class Bike(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    has_basket = models.BooleanField(default=False)
    frame = models.ForeignKey(Frame, on_delete=models.CASCADE)
    tire = models.ForeignKey(Tire, on_delete=models.CASCADE)
    seat = models.ForeignKey(Seat, on_delete=models.CASCADE)

    def __str__(self):
        return self.name


class Order(models.Model):
    PENDING = 'P'
    READY = 'R'
    STATUS_CHOICES = [
        (PENDING, 'pending'),
        (READY, 'ready'),
    ]

    bike = models.ForeignKey(Bike, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    surname = models.CharField(max_length=100)
    phone_number = models.CharField(max_length=50)
    status = models.CharField(max_length=1, choices=STATUS_CHOICES, default=PENDING)

    def __str__(self):
        return f'Order #{self.id} — {self.name} {self.surname} ({self.bike.name})'
