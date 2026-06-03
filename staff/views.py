from django.shortcuts import render
from django.shortcuts import redirect

from .models import Owner
from .models import Employee

from .forms import OwnerForm
from .forms import EmployeeForm


def owners_list(request):

    owners = Owner.objects.all()

    return render(
        request,
        'staff/owners_list.html',
        {
            'owners': owners
        }
    )


def add_owner(request):

    if request.method == 'POST':

        form = OwnerForm(request.POST)

        if form.is_valid():

            form.save()

            return redirect('/owners/')

    else:

        form = OwnerForm()

    return render(
        request,
        'staff/form.html',
        {
            'form': form
        }
    )


def employees_list(request):

    restaurant_name = request.GET.get('restaurant')

    employees = Employee.objects.all()

    if restaurant_name:

        employees = employees.filter(
            restaurant__name__icontains=restaurant_name
        )

    return render(
        request,
        'staff/employees_list.html',
        {
            'employees': employees
        }
    )


def add_employee(request):

    if request.method == 'POST':

        form = EmployeeForm(request.POST)

        if form.is_valid():

            form.save()

            return redirect('/employees/')

    else:

        form = EmployeeForm()

    return render(
        request,
        'staff/form.html',
        {
            'form': form
        }
    )