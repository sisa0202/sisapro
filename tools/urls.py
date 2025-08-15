from django.urls import path
from . import views

app_name = 'tools'

urlpatterns = [
    path('', views.select_tools, name='select_tools'),
    path('currency/', views.currency_view, name='currency'),
    path('grades/', views.grades_view, name='grades'),
    path('calendar/', views.calendar_view, name='calendar'),
    path('vehicles/', views.vehicles_view, name='vehicles'),
    path('vehicles/add/', views.add_vehicle_view, name='add_vehicle'),
    path('vehicles/<int:vehicle_id>/', views.vehicle_detail_view, name='vehicle_detail'),
    path('vehicles/sell/<int:vehicle_id>/', views.sell_vehicle_view, name='sell_vehicle'),
]
