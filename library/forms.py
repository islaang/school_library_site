# library/forms.py
from django import forms
from .models import Rental, Book

class RentalForm(forms.ModelForm):
    class Meta:
        model = Rental
        fields = ['student_name', 'grade', 'email', 'password', 'book', 'return_date']
        widgets = {
            'return_date': forms.DateInput(attrs={'type': 'date'})
        }

    # optional: make only available books selectable
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['book'].queryset = Book.objects.filter(available=True)

