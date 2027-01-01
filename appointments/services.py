from django.db import IntegrityError, transaction
from django.shortcuts import get_object_or_404
from django.utils import timezone
from .models import Appointment, Slot

# 1. Book a slot safely
def book_slot(slot_id, patient):
    try:
        with transaction.atomic():
            # 2. Lock this slot until the transaction ends
            slot = get_object_or_404(
                Slot.objects.select_for_update(), id=slot_id, date__gte=timezone.localdate()
            )
            return Appointment.objects.create(slot=slot, patient=patient)
    except IntegrityError:
        return None