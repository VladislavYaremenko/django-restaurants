from django import forms
from .models import (
    Restaurant,
    Review,
    RestaurantImage,
    Specialization
)


class RestaurantForm(forms.ModelForm):

    class Meta:
        model = Restaurant

        fields = [
            'name',
            'specializations',
            'address',
            'website',
            'phone'
        ]


class ReviewForm(forms.ModelForm):

    def __init__(self, *args, **kwargs):

        user = kwargs.pop('user', None)

        super().__init__(*args, **kwargs)

        if user and user.is_authenticated:

            self.fields.pop('author')

    class Meta:

        model = Review

        fields = [
            'restaurant',
            'author',
            'text'
        ]


class RestaurantImageForm(forms.ModelForm):

    class Meta:
        model = RestaurantImage

        fields = [
            'restaurant',
            'image'
        ]

class SpecializationForm(forms.ModelForm):

    class Meta:
        model = Specialization

        fields = [
            'name'
        ]