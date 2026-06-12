from django.db import models


# Class domicilio. Siempre se definen primero las clases que no tienen relación con las demás 
class Domicilio (models.Model):
    calle = models.CharField(max_length=255)
    no_calle = models.IntegerField()
    pais = models.CharField(max_length=255)

    # Funcion que muestra los valores en la consola de Django
    def __str__(self):
        return f' Domicilio {self.id} {self.calle} {self.no_calle} {self.pais}'


class Persona(models.Model):
    nombre = models.CharField(max_length=255)
    apellido = models.CharField(max_length=255)
    email = models.CharField(max_length=255)
    domicilio = models.ForeignKey(Domicilio, on_delete=models.SET_NULL, null= True) #Linea de código de una foreig Key para relacionar dos modelos
    # domicilio = models.ForeignKey(Domicilio, on_delete=models.CASCADE, null= True) # Si se quiere eliminar todo completo con lo relacionado se pone CASCADE

    # Funcion que muestra los valores en la consola de Django
    def __str__(self):
        return f'Persona {self.id}: {self.nombre} {self.apellido}'