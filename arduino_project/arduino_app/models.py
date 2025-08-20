# arduino_project/arduino_app/models.py

from django.db import models

class ArduinoEvent(models.Model):
    """
    Modelo para registrar eventos del Arduino.
    """
    status = models.CharField(max_length=100)
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'Estado: {self.status} | Fecha: {self.timestamp}'