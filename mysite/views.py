from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import User, ZipCode
import requests

# Dummy API key for OpenWeather API - replace it with your actual API key
API_KEY = 'REDACTED'


@csrf_exempt
def user_data(request):
  if request.method == 'POST':
    username = request.POST.get('username')
    user, created = User.objects.get_or_create(username=username)
    zip_codes = [{
        'zip_code': z.zip_code,
        'last_temp': z.last_temp
    } for z in user.zipcodes.all()]
    return JsonResponse({'zip_codes': zip_codes})


@csrf_exempt
def add_zip(request):
  if request.method == 'POST':
    username = request.POST.get('username')
    zip_code = request.POST.get('zip')
    user, _ = User.objects.get_or_create(username=username)
    if not ZipCode.objects.filter(user=user, zip_code=zip_code).exists():
      # Fetch weather data from the OpenWeather API
      url = f'http://api.openweathermap.org/data/2.5/weather?zip={zip_code},us&appid={API_KEY}&units=imperial'
      response = requests.get(url)
      if response.status_code == 200:
        data = response.json()
        temp = data['main']['temp']
        # Create ZipCode instance if valid response
        ZipCode.objects.create(user=user,
                               zip_code=zip_code,
                               last_temp=str(temp))
        return JsonResponse({
            'success': True,
            'zip_code': zip_code,
            'temp': temp
        })
      else:
        return JsonResponse({'success': False, 'error': 'Invalid ZIP code'})
    else:
      return JsonResponse({
          'success': False,
          'error': 'ZIP code already exists'
      })
