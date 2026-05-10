from django.db import models

# Create your models here.
# library/models.py

class Book(models.Model):
    title = models.CharField(max_length=100)
    author = models.CharField(max_length=100)
    available = models.BooleanField(default=True)  # True if book is available

    def __str__(self):
        return self.title

# library/models.py (add below Book)
class Rental(models.Model):
    student_name = models.CharField(max_length=100)
    grade = models.CharField(max_length=10)
    email = models.EmailField()
    password = models.CharField(max_length=50)  # optional, just store for form
    book = models.ForeignKey(Book, on_delete=models.CASCADE)
    rent_date = models.DateField(auto_now_add=True)
    return_date = models.DateField()

    def __str__(self):
        return f"{self.student_name} - {self.book.title}"


