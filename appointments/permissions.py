from rest_framework.permissions import BasePermission

# 4. Only patients and receptionists
class IsPatientOrReceptionist(BasePermission):
    def has_permission(self, request, view):
        return request.user.role in ["patient", "receptionist"]