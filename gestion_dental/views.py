from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, permission_required
from .models import Paciente, Cita
from .forms import PacienteForm, CitaForm

# --- Home ---
def inicio(request):
    return render(request, 'gestion_dental/inicio.html')

# --- Gestión de Pacientes ---
@login_required
def lista_pacientes(request):
    pacientes = Paciente.objects.all()
    return render(request, 'gestion_dental/pacientes.html', {'pacientes': pacientes})

@login_required
@permission_required('gestion_dental.add_paciente', raise_exception=True)
def agregar_paciente(request):
    if request.method == 'POST':
        form = PacienteForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('lista_pacientes')
    else:
        form = PacienteForm()
    return render(request, 'gestion_dental/formulario_paciente.html', {'form': form})

# --- Gestión de Citas ---
@login_required
def lista_citas(request):
    # Solo ve las citas asignadas al doctor (usuario) logueado o todas si es superusuario
    if request.user.is_superuser:
        citas = Cita.objects.all().order_by('fecha_hora')
    else:
        citas = Cita.objects.filter(odontologo=request.user).order_by('fecha_hora')
        
    return render(request, 'gestion_dental/citas.html', {'citas': citas})

@login_required
def agendar_cita(request):
    if request.method == 'POST':
        form = CitaForm(request.POST)
        if form.is_valid():
            cita = form.save(commit=False)
            cita.odontologo = request.user # Asigna al usuario actual como el doctor
            cita.save()
            return redirect('lista_citas')
    else:
        form = CitaForm()
    return render(request, 'gestion_dental/formulario_cita.html', {'form': form})