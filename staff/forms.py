from django import forms

from .models import Owner
from .models import Employee


class OwnerForm(forms.ModelForm):

    class Meta:

        model = Owner

        fields = [
            'first_name',
            'last_name',
            'phone',
            'email',
            'restaurants'
        ]


class EmployeeForm(forms.ModelForm):

    class Meta:

        model = Employee

        fields = [
            'first_name',
            'last_name',
            'phone',
            'email',
            'salary',
            'hire_date',
            'restaurant'
        ]