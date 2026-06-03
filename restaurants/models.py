from django.db import models
from django.contrib.auth.models import User

class Specialization(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Restaurant(models.Model):
    name = models.CharField(max_length=100)

    specializations = models.ManyToManyField(
        Specialization
    )

    address = models.CharField(max_length=200)

    website = models.URLField(
        blank=True
    )

    phone = models.CharField(max_length=20)

    def __str__(self):
        return self.name


class RestaurantImage(models.Model):
    restaurant = models.ForeignKey(
        Restaurant,
        on_delete=models.CASCADE,
        related_name='images'
    )

    image = models.ImageField(
        upload_to='restaurants/'
    )

    def __str__(self):
        return f"Фото для {self.restaurant.name}"


class Review(models.Model):

    restaurant = models.ForeignKey(
        Restaurant,
        on_delete=models.CASCADE,
        related_name='reviews'
    )

    author = models.CharField(max_length=100)

    text = models.TextField()

    user = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    is_approved = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)

    author = models.CharField(max_length=100)

    text = models.TextField()
    is_approved = models.BooleanField(default=False)
    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"Відгук від {self.author}"