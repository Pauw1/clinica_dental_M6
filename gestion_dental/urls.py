from django.urls import path
from . import views

urlpatterns = [
    path('', views.inicio, name='inicio'),
    path('pacientes/', views.lista_pacientes, name='lista_pacientes'),
    path('pacientes/nuevo/', views.agregar_paciente, name='agregar_paciente'),
    path('citas/', views.lista_citas, name='lista_citas'),
    path('citas/nueva/', views.agendar_cita, name='agendar_cita'),
]