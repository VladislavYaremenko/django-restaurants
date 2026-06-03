from django.db import models
from restaurants.models import Restaurant


class Owner(models.Model):

    first_name = models.CharField(max_length=100)

    last_name = models.CharField(max_length=100)

    phone = models.CharField(max_length=20)

    email = models.EmailField(
        blank=True
    )

    restaurants = models.ManyToManyField(
        Restaurant,
        related_name='owners'
    )

    def __str__(self):

        return f'{self.first_name} {self.last_name}'


class Employee(models.Model):

    first_name = models.CharField(max_length=100)

    last_name = models.CharField(max_length=100)

    phone = models.CharField(max_length=20)

    email = models.EmailField(
        blank=True
    )

    salary = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    hire_date = models.DateField()

    restaurant = models.ForeignKey(
        Restaurant,
        on_delete=models.CASCADE,
        related_name='employees'
    )

    def __str__(self):

        return f'{self.first_name} {self.last_name}'