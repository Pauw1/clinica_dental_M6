from django.contrib import admin
from .models import Paciente, Cita

@admin.register(Paciente)
class PacienteAdmin(admin.ModelAdmin):
    list_display = ('rut', 'nombre', 'apellido', 'telefono')
    search_fields = ('rut', 'apellido')

@admin.register(Cita)
class CitaAdmin(admin.ModelAdmin):
    list_display = ('paciente', 'fecha_hora', 'motivo', 'estado')
    list_filter = ('estado', 'fecha_hora')