from django.contrib import admin

# Register your models here.
# library/admin.py

from .models import Book, Rental

admin.site.register(Book)
admin.site.register(Rental)