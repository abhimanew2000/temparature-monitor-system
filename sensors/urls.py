from django.urls import path
from .views import temperature_readings

urlpatterns = [
    path('api/temperature/', temperature_readings, name='temperature_readings'),
]

