# arduino_project/arduino_app/views.py

import json
from django.shortcuts import render
from django.http import HttpResponse, JsonResponse
from django.views.decorators.csrf import csrf_exempt

from .models import ArduinoEvent

# IMPORTANTE: Deshabilita la protección CSRF para esta vista,
# ya que el Arduino no puede enviar un token.
@csrf_exempt
def receive_data(request):
    """
    Vista para recibir datos del Arduino.
    El Arduino enviará un POST a esta URL.
    """
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            status = data.get('status')
            if status:
                ArduinoEvent.objects.create(status=status)
                return JsonResponse({'message': 'Data received successfully'}, status=200)
        except json.JSONDecodeError:
            return JsonResponse({'error': 'Invalid JSON'}, status=400)
    
    return JsonResponse({'error': 'Invalid method'}, status=405)

def display_status(request):
    """
    Vista para mostrar el último evento del Arduino.
    """
    try:
        latest_event = ArduinoEvent.objects.latest('timestamp')
    except ArduinoEvent.DoesNotExist:
        latest_event = None
    
    context = {
        'latest_event': latest_event
    }
    return render(request, 'arduino_app/status.html', context)