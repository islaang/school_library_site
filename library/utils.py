from django.core.mail import send_mail
from django.conf import settings

def send_return_email(rental):
    subject = 'Library Book Return Reminder'
    message = f'Hello {rental.student_name},\n\n' \
              f'This is a reminder to return the book "{rental.book.title}" by {rental.return_date}.\n\n' \
              'Thank you!'
    recipient = [rental.email]

    send_mail(subject, message, settings.EMAIL_HOST_USER, recipient)