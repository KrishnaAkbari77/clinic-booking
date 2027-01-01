from django.contrib import admin
from .models import Doctor, Slot, Appointment

# 2. Doctors
@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = ["user", "specialization"]
    search_fields = ["user__username", "specialization"]

# 3. Slots
@admin.register(Slot)
class SlotAdmin(admin.ModelAdmin):
    list_display = ["doctor", "date", "start_time"]
    list_filter = ["date", "doctor"]
    list_select_related = ["doctor__user"]

# 4. Appointments
@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ["slot", "patient", "status", "created_at"]
    list_filter = ["status", "slot__date"]
    list_select_related = ["slot__doctor__user", "patient"]