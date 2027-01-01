from django.contrib import admin
from django.urls import path,include


urlpatterns = [
    path('admin/', admin.site.urls),
    path("", include("appointments.urls")),
    path("accounts/", include("accounts.urls")),
    # 4. Built in login and logout
    path("accounts/", include("django.contrib.auth.urls")),
    path("api/", include("appointments.api_urls")),
]
