from django.http import HttpResponse
# Create your views here.
from django.http import JsonResponse
import json
import os
from django.conf import settings

def add_numbers(request):
    # URL dan ?a=5&b=3 shaklida sonlar olinadi
    a = request.GET.get('a')
    b = request.GET.get('b')

    # agar ikkisi ham berilgan bo‘lsa
    if a is not None and b is not None:
        try:
            result = int(a) + int(b)
            return HttpResponse(f"{a} + {b} = {result}")
        except ValueError:
            return HttpResponse("Iltimos, faqat raqam kiriting.")
    else:
        return HttpResponse("Iltimos, URL ga ?a=5&b=3 shaklida kiriting.")



def json_data(request):
    file_path = os.path.join(settings.BASE_DIR, 'data.json')
    with open(file_path, 'r', encoding='utf-8') as file:
        data = json.load(file)
    return JsonResponse(data)

def tugadi(request):
    return HttpResponse ("Tugadi!")

