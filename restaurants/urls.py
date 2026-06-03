from django.urls import path
from . import views
from django.contrib.auth import views as auth_views
urlpatterns = [
    path('', views.restaurant_list, name='restaurant_list'),
    path('add/', views.add_restaurant, name='add_restaurant'),
    path('delete/<int:pk>/', views.delete_restaurant, name='delete_restaurant'),
    path('edit/<int:pk>/', views.edit_restaurant, name='edit_restaurant'),
    path('add-specialization/',views.add_specialization),
    path('add-image/',views.add_image),
    path('add-review/',views.add_review),
    path('register/',views.register,name='register'),
    path('login/',auth_views.LoginView.as_view(template_name='restaurants/login.html'),name='login'),
    path('logout/',auth_views.LogoutView.as_view(),name='logout'),
]