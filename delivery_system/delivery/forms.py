from django import forms

from .models import Delivery

from django.contrib.auth.forms import UserCreationForm

from django.contrib.auth.models import User


class DeliveryForm(forms.ModelForm):

    class Meta:

        model = Delivery

        fields = '__all__'


class RegisterForm(UserCreationForm):

    class Meta:

        model = User

        fields = ['username', 'password1', 'password2']