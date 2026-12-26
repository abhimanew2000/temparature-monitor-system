from django.contrib import admin
from .models import TemperatureReading


@admin.register(TemperatureReading)
class TemperatureReadingAdmin(admin.ModelAdmin):
    list_display = ('id', 'celsius', 'fahrenheit', 'recorded_at')
    list_filter = ('recorded_at',)
    ordering = ('-recorded_at',)
