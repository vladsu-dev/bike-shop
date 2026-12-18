from django.urls import path

from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('bikes/', views.bike_list, name='bike_list'),
    path('bikes/<int:pk>/', views.bike_detail, name='bike_detail'),
    path('order/<int:order_no>/', views.order_page, name='order_page'),
]
