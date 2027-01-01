from django.conf import settings
from django.core.cache import cache
from django.db import transaction
from django.db.models.signals import post_delete, post_save
from django.dispatch import receiver
from .models import Appointment, Doctor
from .tasks import send_booking_email

# 1. Queue booking email
@receiver(post_save, sender=Appointment)
def email_on_booking(sender, instance, created, **kwargs):
    if created:
        transaction.on_commit(lambda: send_booking_email.delay(instance.id), robust=True)

# 2. Create doctor profile
@receiver(post_save, sender=settings.AUTH_USER_MODEL)
def create_doctor(sender, instance, **kwargs):
    if instance.role == "doctor":
        Doctor.objects.get_or_create(user=instance, defaults={"specialization": "General"})

# 3. Clear doctor cache
@receiver([post_save, post_delete], sender=Doctor)
def clear_doctor_cache(**kwargs):
    cache.delete("doctors")