from django.db import models

class Driver(models.Model):
    name = models.CharField(max_length=100)
    license_number = models.CharField(max_length=50)
    phone = models.CharField(max_length=15)

    def __str__(self):
        return self.name


class Bus(models.Model):
    bus_number = models.CharField(max_length=20)
    capacity = models.IntegerField()
    driver = models.ForeignKey(Driver, on_delete=models.SET_NULL, null=True)

    def __str__(self):
        return self.bus_number


# Create your models here.
