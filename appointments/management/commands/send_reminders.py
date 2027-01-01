from datetime import timedelta
from django.core.mail import send_mail
from django.core.management.base import BaseCommand
from django.utils import timezone
from appointments.models import Appointment

# 5. The file name becomes the command name
class Command(BaseCommand):
    help = "Send reminders for tomorrow's appointments"

    def handle(self, *args, **options):
        tomorrow = timezone.localdate() + timedelta(days=1)
        items = (Appointment.objects.filter(slot__date=tomorrow, status="booked")
                 .select_related("patient", "slot__doctor__user"))

        # 6. One email per booking
        for item in items:
            send_mail("Reminder", f"Tomorrow: {item.slot}", None, [item.patient.email])

        self.stdout.write(self.style.SUCCESS(f"Processed {len(items)} bookings"))