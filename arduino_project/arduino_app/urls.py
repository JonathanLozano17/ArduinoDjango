# arduino_project/arduino_app/urls.py

from django.urls import path
from . import views

urlpatterns = [
    # Ruta para que el Arduino envíe datos
    path('receive-data/', views.receive_data, name='receive_data'),
    
    # Ruta para mostrar el estado en el navegador
    path('', views.display_status, name='display_status'),
]