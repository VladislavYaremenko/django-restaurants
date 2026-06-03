from django.urls import path

from . import views


urlpatterns = [

    path('owners/',views.owners_list,name='owners_list'),

    path('add-owner/',views.add_owner,name='add_owner'),

    path('employees/',views.employees_list,name='employees_list'),

    path('add-employee/',views.add_employee,name='add_employee'),

]