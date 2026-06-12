from pyexpat import model
from django.forms import EmailInput, ModelForm
from personas.models import Persona

# Clase creada personalizada para los formularios 
class PersonaForm (ModelForm):
    class Meta: 
        model = Persona
        fields = '__all__'
        widgets = {
            'email':EmailInput(attrs= {'type':'email'})
        }