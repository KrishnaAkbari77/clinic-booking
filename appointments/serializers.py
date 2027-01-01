from rest_framework import serializers
from .models import Appointment, Doctor, Slot

# 1. Doctor
class DoctorSerializer(serializers.ModelSerializer):
    name = serializers.CharField(source="user.username", read_only=True)

    class Meta:
        model = Doctor
        fields = ["id", "name", "specialization"]

# 2. Slot
class SlotSerializer(serializers.ModelSerializer):
    class Meta:
        model = Slot
        fields = ["id", "doctor", "date", "start_time"]

# 3. Appointment (patient is a text box, so users are not listed)
class AppointmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Appointment
        fields = ["id", "slot", "patient", "status", "created_at"]
        read_only_fields = ["status"]
        extra_kwargs = {"patient": {"required": False, "style": {"base_template": "input.html"}}}