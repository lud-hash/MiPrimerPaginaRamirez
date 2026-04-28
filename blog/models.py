from django.db import models
class Autor(models.Model):
    nombre, apellido, email = models.CharField(max_length=30), models.CharField(max_length=30), models.EmailField()
    def __str__(self): return f"{self.nombre} {self.apellido}"
class Categoria(models.Model):
    nombre = models.CharField(max_length=30)
    def __str__(self): return self.nombre
class Post(models.Model):
    titulo, contenido, fecha = models.CharField(max_length=100), models.TextField(), models.DateField()
    def __str__(self): return self.titulo