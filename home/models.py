from django.db import models

# Create your models here.


class Student(models.Model):
    SHIRT_SIZE = {"S": "Small", "M": "Medium", "L": "Large"}
    # id = models.AutoField()       --> This field will be automatically added by Django!!
    name = models.CharField(max_length=40)
    age = models.IntegerField(default=18)
    email = models.EmailField(null=True, blank=True, max_length=250)
    address = models.TextField(null=True, blank=True)
    # image = models.ImageField()
    file = models.FileField(null=True, blank=True)
    shirt_size = models.CharField(max_length=1, choices=SHIRT_SIZE)


class Car(models.Model):
    car_name = models.CharField(max_length=500)
    speed = models.IntegerField(default=50)

    def __str__(self):
        return self.car_name
