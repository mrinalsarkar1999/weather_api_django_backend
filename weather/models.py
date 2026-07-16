from django.db import models

class WeatherRecord(models.Model):
    # Identity (2 fields)
    location_name = models.CharField(max_length=100)
    last_updated = models.DateTimeField()
    
    # Core Weather (4 fields)
    temperature_c = models.FloatField()
    condition_text = models.CharField(max_length=100)
    humidity = models.IntegerField()        # Percentage
    wind_kph = models.FloatField()
    
    # Comfort & Warnings (2 fields)
    feelslike_c = models.FloatField()
    chance_of_rain = models.IntegerField()  # Percentage

    def __str__(self):
        return f"{self.location_name}: {self.temperature_c}°C ({self.condition_text})"
    
# print(WeatherRecord.objects.all())
# [o1,o2]