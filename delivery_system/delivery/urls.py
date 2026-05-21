from django.urls import path

from .views import *

from django.contrib.auth.views import LogoutView

urlpatterns = [

    path('', DeliveryListView.as_view(), name='delivery_list'),

    path('add/', DeliveryCreateView.as_view(), name='delivery_add'),

    path('update/<int:pk>/',
         DeliveryUpdateView.as_view(),
         name='delivery_update'),

    path('delete/<int:pk>/',
         DeliveryDeleteView.as_view(),
         name='delivery_delete'),

    path('login/',
         UserLoginView.as_view(),
         name='login'),

    path('register/',
         register,
         name='register'),

    path('logout/', LogoutView.as_view(), name='logout'),

    path('api/', delivery_api),
    path('api/deliveries/',DeliveryListCreateAPI.as_view(), name='apideliverieds'),
]