from django.urls import path
from app_two.views import *

urlpatterns = [
    path('birinchi/', birinchi),
    path('ikkinchi/', ikkinchi),
    path('uchunchi/', uchunchi),
]