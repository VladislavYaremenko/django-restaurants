from django.shortcuts import render, redirect
from django.shortcuts import get_object_or_404
from django.contrib.auth.forms import UserCreationForm
from .models import (
    Restaurant,
    Specialization,
    RestaurantImage,
    Review
)
from .forms import (
    RestaurantForm,
    SpecializationForm,
    RestaurantImageForm,
    ReviewForm
)

def restaurant_list(request):

    restaurants = Restaurant.objects.all()

    return render(request, 'restaurants/restaurant_list.html', {
        'restaurants': restaurants
    })


def add_restaurant(request):

    if request.method == 'POST':
        form = RestaurantForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('restaurant_list')

    else:
        form = RestaurantForm()

    return render(request, 'restaurants/add_restaurant.html', {
        'form': form
    })


def delete_restaurant(request, pk):
    restaurant = get_object_or_404(Restaurant, pk=pk)
    restaurant.delete()
    return redirect('restaurant_list')

def edit_restaurant(request, pk):
    restaurant = get_object_or_404(Restaurant, pk=pk)

    if request.method == 'POST':
        form = RestaurantForm(request.POST, instance=restaurant)

        if form.is_valid():
            form.save()
            return redirect('restaurant_list')

    else:
        form = RestaurantForm(instance=restaurant)

    return render(request, 'restaurants/edit_restaurant.html', {
        'form': form
    })
def restaurant_list(request):

    restaurants = Restaurant.objects.all()

    query = request.GET.get('q')

    if query:

        restaurants = restaurants.filter(
            specializations__name__icontains=query
        ).distinct()

    return render(
        request,
        'restaurants/restaurant_list.html',
        {
            'restaurants': restaurants
        }
    )
def add_specialization(request):

    if request.method == 'POST':

        form = SpecializationForm(request.POST)

        if form.is_valid():

            form.save()

            return redirect('/')

    else:

        form = SpecializationForm()

    return render(
        request,
        'restaurants/form.html',
        {'form': form}
    )
def add_image(request):

    if request.method == 'POST':

        form = RestaurantImageForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():

            form.save()

            return redirect('/')

    else:

        form = RestaurantImageForm()

    return render(
        request,
        'restaurants/form.html',
        {'form': form}
    )
def add_review(request):

    if request.method == 'POST':

        form = ReviewForm(
            request.POST,
            user=request.user
        )

        if form.is_valid():

            review = form.save(commit=False)

            if request.user.is_authenticated:

                review.user = request.user

                review.author = request.user.username

                review.is_approved = True

            else:

                review.is_approved = False

            review.save()

            return redirect('/')

    else:

        form = ReviewForm(
            user=request.user
        )

    return render(
        request,
        'restaurants/form.html',
        {'form': form}
    )
def register(request):

    if request.method == 'POST':

        form = UserCreationForm(request.POST)

        if form.is_valid():

            form.save()

            return redirect('/login/')

    else:

        form = UserCreationForm()

    return render(
        request,
        'restaurants/register.html',
        {
            'form': form
        }
    )