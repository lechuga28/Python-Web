"""
URL configuration for pruebas project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from personas.views import agregarPersona, detalle, editarPersona, eliminarPersona
from webapp.views import bienvenido, contacto

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', bienvenido, name='index'), # aqui no se pone ninguna url para que desde el inicio aparezca
    path ('detalle/<int:id>', detalle), #aqui se crea el path y se pasa a traves del link el id, se pone el tipo de dato y el nombre de la variable
    path('bienvenido/', bienvenido), 
    path('contacto', contacto), 
    path('nuevo/', agregarPersona),
    path('editar/<int:id>', editarPersona),
    path('eliminar/<int:id>', eliminarPersona),
]
