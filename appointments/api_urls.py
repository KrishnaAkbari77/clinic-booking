from rest_framework.routers import DefaultRouter
from . import api_views

# 4. Router creates the URLs
router = DefaultRouter()
router.register("doctors", api_views.DoctorViewSet)
router.register("slots", api_views.SlotViewSet, basename="slot")
router.register("appointments", api_views.AppointmentViewSet, basename="appointment")


urlpatterns = router.urls