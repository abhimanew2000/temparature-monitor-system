from django.db import models


class TemperatureReading(models.Model):
    """Stores a temperature measurement from a thermocouple sensor."""

    celsius = models.FloatField()
    fahrenheit = models.FloatField()
    recorded_at = models.DateTimeField(auto_now_add=True, db_index=True)

    class Meta:
        ordering = ['-recorded_at']

    def __str__(self) -> str:
        return f'{self.celsius:.2f}°C ({self.fahrenheit:.2f}°F)'
