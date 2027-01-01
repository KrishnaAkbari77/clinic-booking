from django.urls import path
from . import views 

urlpatterns =[
    path("health/",views.health,name="health"),
    path("doctors/", views.doctor_list, name="doctor_list"),
    path("slots/", views.slot_list, name="slot_list"),
    path("slots/<int:slot_id>/book/", views.book, name="book"),
    path("my/", views.my_appointments, name="my_appointments"),
    path("my/<int:pk>/cancel/", views.cancel, name="cancel"),
    path("today/", views.doctor_today, name="doctor_today"),
]