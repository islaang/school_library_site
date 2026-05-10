from django.core.management.base import BaseCommand
from library.models import Rental
from library.utils import send_return_email
from django.utils import timezone

class Command(BaseCommand):
    help = 'Check rentals and send return reminders'

    def handle(self, *args, **kwargs):
        today = timezone.now().date()
        rentals = Rental.objects.filter(return_date=today)
        for rental in rentals:
            send_return_email(rental)
            self.stdout.write(f'Sent reminder to {rental.student_name}')

# python manage.py check_returns