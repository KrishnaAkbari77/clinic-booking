from django.core.cache import cache
from django.utils import timezone
from rest_framework import mixins, serializers, viewsets
from rest_framework.decorators import action
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from .models import Appointment, Doctor, Slot
from .permissions import IsPatientOrReceptionist
from .serializers import AppointmentSerializer, DoctorSerializer, SlotSerializer
from .services import book_slot

# 5. Doctors
# 2. Doctors, cached for 5 minutes
class DoctorViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Doctor.objects.select_related("user").order_by("id")
    serializer_class = DoctorSerializer
    pagination_class = None  # a clinic has few doctors

    def list(self, request):
        data = cache.get_or_set(
            "doctors",
            lambda: self.get_serializer(self.get_queryset(), many=True).data,
            300,
        )
        return Response(data)

# 6. Free slots
class SlotViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class = SlotSerializer

    def get_queryset(self):
        slots = (Slot.objects.filter(date__gte=timezone.localdate())
                 .exclude(appointments__status="booked")
                 .order_by("date", "start_time"))
        date = self.request.query_params.get("date")
        if date:
            slots = slots.filter(date=serializers.DateField().to_internal_value(date))
        return slots

# 7. List, view, book and cancel
class AppointmentViewSet(mixins.ListModelMixin, mixins.RetrieveModelMixin,
                         mixins.CreateModelMixin, viewsets.GenericViewSet):
    serializer_class = AppointmentSerializer
    permission_classes = [IsAuthenticated, IsPatientOrReceptionist]

    def get_queryset(self):
        items = Appointment.objects.order_by("id")
        if self.request.user.role == "receptionist":
            return items
        return items.filter(patient=self.request.user)

    def perform_create(self, serializer):
        patient = self.request.user
        if patient.role == "receptionist":
            patient = serializer.validated_data.get("patient", patient)
        item = book_slot(serializer.validated_data["slot"].id, patient)
        if not item:
            raise serializers.ValidationError("Slot already taken")
        serializer.instance = item

    @action(detail=True, methods=["post"])
    def cancel(self, request, pk=None):
        item = self.get_object()
        item.status = Appointment.Status.CANCELLED
        item.save(update_fields=["status"])
        return Response(self.get_serializer(item).data)