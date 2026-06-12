from django.forms import modelform_factory
from django.shortcuts import get_object_or_404, redirect, render

from personas.forms import PersonaForm
from personas.models import Persona

# Create your views here.
def detalle(request, id):
    #persona = Persona.objects.get(pk=id)
    persona = get_object_or_404(Persona, pk=id)
    return render(request, 'detalle.html', {'persona':persona})

# Clase que nos da Django para crear el formulario
# PersonaForm = modelform_factory(Persona, exclude=[]) # modelo de formulario y le pasamos como parametro el modelo que vamos a utilizar para el formulario 

def agregarPersona(request):
    if request.method == 'POST':
        formPersona = PersonaForm(request.POST)
        if formPersona.is_valid():
            formPersona.save()
            return redirect('index')
    else: 
        formPersona = PersonaForm()

    return render(request, 'nuevo.html', {'formPersona':formPersona})

def editarPersona(request, id):
    persona = get_object_or_404(Persona, pk=id)

    if request.method == 'POST':
        formPersona = PersonaForm(request.POST, instance=persona)
        if formPersona.is_valid():
            formPersona.save()
            return redirect('index')
    else: 
        formPersona = PersonaForm(instance=persona)

    return render(request, 'editar.html', {'formPersona':formPersona})

def eliminarPersona(request, id):
    persona = get_object_or_404(Persona, pk=id)
    if persona:
        persona.delete()
    return redirect('index') 