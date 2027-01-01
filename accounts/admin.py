from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User

# 1. Show our User with the extra fields
@admin.register(User)
class ClinicUserAdmin(UserAdmin):
    list_display = ["username", "email", "role", "is_staff"]
    list_filter = ["role", "is_staff"]
    fieldsets = UserAdmin.fieldsets + (
        ("Clinic", {"fields": ("role", "phone")}),
    )