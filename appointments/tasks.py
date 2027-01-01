from celery import shared_task
from django.core.mail import send_mail
from django.core.management import call_command
from .models import Appointment

# 6. Booking email
@shared_task
def send_booking_email(appointment_id):
    item = Appointment.objects.select_related("patient", "slot__doctor__user").get(id=appointment_id)
    send_mail("Appointment booked", f"Your appointment: {item.slot}", None, [item.patient.email])

# 7. Reuse our management command
@shared_task
def send_reminders_task():
    call_command("send_reminders")