import json
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import TemperatureReading


@csrf_exempt
def temperature_readings(request):
    """POST to save a new temperature reading; GET to list recent readings."""
    if request.method == 'POST':
        try:
            data = json.loads(request.body or '{}')
        except json.JSONDecodeError:
            return JsonResponse({'error': 'Invalid JSON'}, status=400)

        if 'celsius' not in data:
            return JsonResponse({'error': 'Missing required field: celsius'}, status=400)

        try:
            celsius = float(data['celsius'])
            fahrenheit = float(data['fahrenheit']) if 'fahrenheit' in data else (celsius * 9 / 5 + 32)
        except (TypeError, ValueError):
            return JsonResponse({'error': 'Invalid numeric temperature value'}, status=400)

        reading = TemperatureReading.objects.create(
            celsius=round(celsius, 2),
            fahrenheit=round(fahrenheit, 2),
        )
        return JsonResponse(
            {
                'status': 'ok',
                'id': reading.id,
                'celsius': reading.celsius,
                'fahrenheit': reading.fahrenheit,
                'recorded_at': reading.recorded_at.isoformat(),
            },
            status=201,
        )

    if request.method == 'GET':
        try:
            limit = max(1, min(1000, int(request.GET.get('limit', 100))))
        except ValueError:
            limit = 100

        items = [
            {
                'id': r.id,
                'celsius': r.celsius,
                'fahrenheit': r.fahrenheit,
                'recorded_at': r.recorded_at.isoformat(),
            }
            for r in TemperatureReading.objects.all()[:limit]
        ]
        return JsonResponse({'items': items, 'total': len(items)})

    return JsonResponse({'error': 'Method not allowed'}, status=405)
