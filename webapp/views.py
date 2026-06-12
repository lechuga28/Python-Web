from django.http import HttpResponse
from django.shortcuts import render

from personas.models import Persona

# Create your views here.

def bienvenido(request):
    #return HttpResponse('Hola mundo desde Django')
    # Persona.objects.count() con esta línea nos conectamos a la base de datos para que nos regres un objeto 
    personas = Persona.objects.all() #Regresa una lista de objetos del tipo modelo atraves del ORM de django
    return render(request, 'Inicio.html', {'personas':personas}) #atraves de un diccionario pasamos los objetos de tipo modelo para poder mostrarlos 

def contacto(request):
    return HttpResponse('5517569809 juanperez@gmail.com')