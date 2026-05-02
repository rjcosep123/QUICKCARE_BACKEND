from django.urls import path
from .views import register_user, patient_list, vital_list, device_list

urlpatterns = [
    path('register/', register_user),
    path('patients/', patient_list),
    path('vitals/', vital_list),
    path('devices/', device_list),
]