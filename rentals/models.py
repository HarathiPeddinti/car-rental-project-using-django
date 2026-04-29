from django.db import models



class Car(models.Model):
    name = models.CharField(max_length=100)
    price_per_day = models.IntegerField()
    image = models.ImageField(upload_to='cars/')
    available = models.BooleanField(default=True)

    def __str__(self):
        return self.name


class Booking(models.Model):
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    booking_date = models.DateField()
    car = models.ForeignKey(Car, on_delete=models.CASCADE)

    def __str__(self):
        return self.name