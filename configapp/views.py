from django.shortcuts import render
from django.http import HttpResponse
# from django.http import JsonResponse
#
# # Create your views here.
# def get_json(request):
#     data = {1:{
#         "name" : "Ali"
#
#
#     },2:{ "phone" : "+998772944384"
#
#     }
#     }
#     return JsonResponse(data)


def salom(request):
    return HttpResponse("salom")

def dunyo(request):
    return HttpResponse("dunyo")
def brauzer(request):
    return HttpResponse("brauzerda ish boshlandi")