from django.shortcuts import render,redirect
from .forms import RentalForm
from .models import Book

# Create your views here.
# library/views.py

def rent_book(request):
    if request.method == 'POST':
        form = RentalForm(request.POST)
        if form.is_valid():
            rental = form.save()
            # mark book as unavailable
            rental.book.available = False
            rental.book.save()
            return render(request, 'success.html', {'rental': rental})
    else:
        form = RentalForm()
    return render(request, 'rent.html', {'form': form})

def home(request):
    return render(request, 'index.html')


def available_books(request):
    books = Book.objects.filter(available=True)  # only show available books
    return render(request, 'available_books.html', {'books': books})