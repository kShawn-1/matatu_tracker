from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('matatus/', views.matatu_list, name='matatu_list'),
    path('matatu/<int:matatu_id>/', views.matatu_detail, name='matatu_detail'),
    path('matatu/<int:matatu_id>/book/', views.book_matatu, name='book_matatu'),
    path('my-bookings/', views.my_bookings, name='my_bookings'),
]
