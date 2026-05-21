from django.shortcuts import render, redirect

from django.urls import reverse_lazy

from django.contrib.auth.views import LoginView

from django.contrib.auth import login

from django.views.generic import (
    ListView,
    CreateView,
    UpdateView,
    DeleteView
)

from django.contrib.auth.mixins import LoginRequiredMixin

from .models import Delivery

from .forms import DeliveryForm, RegisterForm

from django.http import JsonResponse

from rest_framework.generics import ListCreateAPIView
from .serializers import DeliverySerializer

from django.http import JsonResponse


def register(request):

    form = RegisterForm()

    if request.method == 'POST':

        form = RegisterForm(request.POST)

        if form.is_valid():

            user = form.save()

            login(request, user)

            return redirect('delivery_list')

    return render(request, 'register.html', {'form': form})


class UserLoginView(LoginView):

    template_name = 'login.html'


class DeliveryListView(LoginRequiredMixin, ListView):

    model = Delivery

    template_name = 'delivery_list.html'

    context_object_name = 'deliveries'


class DeliveryCreateView(LoginRequiredMixin, CreateView):

    model = Delivery
    form_class = DeliveryForm
    template_name = 'delivery_form.html'
    success_url = reverse_lazy('delivery_list')


class DeliveryUpdateView(LoginRequiredMixin, UpdateView):

    model = Delivery
    form_class = DeliveryForm
    template_name = 'delivery_form.html'
    success_url = reverse_lazy('delivery_list')


class DeliveryDeleteView(LoginRequiredMixin, DeleteView):

    model = Delivery
    template_name = 'delivery_delete.html'
    success_url = reverse_lazy('delivery_list')

def delivery_api(request):
    
    data = list(
        Delivery.objects.values()
    )

    return JsonResponse(data, safe=False)

class DeliveryListCreateAPI(ListCreateAPIView):
    queryset =Delivery.objects.all()
    
    serializer_class = DeliverySerializer