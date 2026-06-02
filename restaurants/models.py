from django.db import models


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

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"Відгук від {self.author}"