from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.shortcuts import render
from .models import Doctor
from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect
from django.utils import timezone
from django.views.decorators.http import require_POST
from .models import Appointment, Slot
from .services import book_slot

def health(request):
    return JsonResponse({"status": "ok"})

# 5. Only signed in users can see doctors
@login_required
def doctor_list(request):
    doctors = Doctor.objects.select_related("user")
    return render(request, "doctor_list.html", {"doctors": doctors})

# 3. Free future slots
@login_required
def slot_list(request):
    slots = (Slot.objects.filter(date__gte=timezone.localdate())
             .exclude(appointments__status="booked")
             .select_related("doctor__user")
             .order_by("date", "start_time"))
    return render(request, "slot_list.html", {"slots": slots})

# 4. Book
@login_required
@require_POST
def book(request, slot_id):
    if book_slot(slot_id, request.user):
        messages.success(request, "Appointment booked")
    else:
        messages.error(request, "Slot already taken")
    return redirect("my_appointments")

# 5. Only your own bookings
@login_required
def my_appointments(request):
    items = Appointment.objects.filter(patient=request.user).select_related("slot__doctor__user")
    return render(request, "my_appointments.html", {"items": items})

# 6. Cancel only your own booking
@login_required
@require_POST
def cancel(request, pk):
    item = get_object_or_404(Appointment, id=pk, patient=request.user)
    item.status = Appointment.Status.CANCELLED
    item.save(update_fields=["status"])
    return redirect("my_appointments")

# 7. Doctor's list for today
@login_required
def doctor_today(request):
    items = (Appointment.objects.filter(
                 slot__doctor__user=request.user,
                 slot__date=timezone.localdate(),
                 status=Appointment.Status.BOOKED)
             .select_related("slot", "patient")
             .order_by("slot__start_time"))
    return render(request, "doctor_today.html", {"items": items})