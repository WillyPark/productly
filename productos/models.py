from django.db import models
from django.utils import timezone

# Create your models here.


class Categoria(models.Model):
    nombre = models.CharField(max_length=255)  # cadena de texto límitada

    def __str__(self):
        return self.nombre


class Producto(models.Model):
    nombre = models.CharField(max_length=255)
    stock = models.IntegerField()
    puntaje = models.FloatField()
    categoria = models.ForeignKey(Categoria, on_delete=models.CASCADE)
    creado_en = models.DateTimeField(default=timezone.now)
    # CASCADE: elimina el producto si se elimina la categoría.
    # PROTECT: lanza un error.
    # RESTRICT: solo elimina si no hay productos asociados.
    # SET_NULL: establece el campo a NULL (requiere null=True).
    # SET_DEFAULT: establece el campo a un valor por defecto (requiere default=valor)

    def __str__(self):
        return self.nombre
