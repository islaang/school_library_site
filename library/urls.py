# library/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('rent/', views.rent_book, name='rent_book'),
    path('books/', views.available_books, name='available_books'),
]
