from datetime import time, timedelta
from unittest.mock import patch
from django.core import mail
from django.core.management import call_command
from django.test import TestCase, override_settings
from django.utils import timezone
from accounts.models import User
from .models import Appointment, Doctor, Slot
from .services import book_slot

# 1. Use a temporary memory cache, not your real Redis
@override_settings(CACHES={"default": {"BACKEND": "django.core.cache.backends.locmem.LocMemCache"}})
class BookingTests(TestCase):

    # 2. Fresh sample data for every test
    def setUp(self):
        doctor_user = User.objects.create_user("doc", password="pass12345", role="doctor")
        self.doctor_user = doctor_user
        self.patient = User.objects.create_user("p1", "p1@test.com", "pass12345")
        self.other = User.objects.create_user("p2", "p2@test.com", "pass12345")
        self.slot = Slot.objects.create(
            doctor=Doctor.objects.get(user=doctor_user),
            date=timezone.localdate() + timedelta(days=1),
            start_time=time(10, 0),
        )

    def test_double_booking_blocked(self):
        book_slot(self.slot.id, self.patient)
        self.assertIsNone(book_slot(self.slot.id, self.other))
        self.assertEqual(Appointment.objects.count(), 1)

    def test_rebook_after_cancel(self):
        item = book_slot(self.slot.id, self.patient)
        item.status = "cancelled"
        item.save()
        self.assertIsNotNone(book_slot(self.slot.id, self.other))

    def test_patient_sees_only_own_bookings(self):
        book_slot(self.slot.id, self.patient)
        self.client.force_login(self.other)
        response = self.client.get("/api/appointments/")
        self.assertEqual(response.json()["count"], 0)

    def test_doctor_cannot_use_booking_api(self):
        self.client.force_login(self.doctor_user)
        response = self.client.get("/api/appointments/")
        self.assertEqual(response.status_code, 403)

    # 3. Replace the real Celery call with a fake one
    @patch("appointments.signals.send_booking_email.delay")
    def test_booking_queues_email(self, fake_delay):
        with self.captureOnCommitCallbacks(execute=True):
            item = book_slot(self.slot.id, self.patient)
        fake_delay.assert_called_once_with(item.id)

    def test_reminder_command(self):
        book_slot(self.slot.id, self.patient)
        call_command("send_reminders")
        self.assertEqual(len(mail.outbox), 1)