from django.conf import settings
from django.db import models

# 1. Doctor details, linked to one user
class Doctor(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    specialization = models.CharField(max_length=100)

    def __str__(self):
        return f"Dr. {self.user.username}"

# 2. A time when a doctor is available
class Slot(models.Model):
    doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE, related_name="slots")
    date = models.DateField(db_index=True)
    start_time = models.TimeField()

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=["doctor", "date", "start_time"], name="unique_doctor_slot")
        ]

    def __str__(self):
        return f"{self.doctor} {self.date} {self.start_time}"

# 3. A patient's booking
class Appointment(models.Model):
    class Status(models.TextChoices):
        BOOKED = "booked", "Booked"
        CANCELLED = "cancelled", "Cancelled"

    slot = models.ForeignKey(Slot, on_delete=models.PROTECT, related_name="appointments")
    patient = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="appointments")
    status = models.CharField(max_length=10, choices=Status.choices, default=Status.BOOKED)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            # 4. Only one active booking per slot
            models.UniqueConstraint(
                fields=["slot"],
                condition=models.Q(status="booked"),
                name="one_booking_per_slot",
            )
        ]