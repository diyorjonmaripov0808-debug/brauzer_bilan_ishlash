from django.urls import path
from . import views

urlpatterns = [
    path('add/', views.add_numbers),
    path('json_data/', views.json_data),
    path('tugatish/',views.tugadi),
]
