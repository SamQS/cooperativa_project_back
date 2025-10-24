from django.db import models
from cloudinary.models import CloudinaryField


class AdminUser(models.Model):
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=255)

    def __str__(self):
        return str(self.email)

class EFAuditado(models.Model):
    nombre = models.CharField(max_length=200)
    descripcion = models.TextField(blank=True)
    archivo = CloudinaryField(resource_type='raw', type='upload', folder='ef_auditados',)
    fecha_subida = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return str(self.nombre)
    
    
class EFTrimestrales(models.Model):
    nombre = models.CharField(max_length=200)
    descripcion = models.TextField(blank=True)
    archivo = CloudinaryField(resource_type='raw', type='upload', folder='ef_trimestrales')
    fecha_subida = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return str(self.nombre)
    
class EFClasiRiesgos(models.Model):
    nombre = models.CharField(max_length=200)
    descripcion = models.TextField(blank=True)
    archivo = CloudinaryField(resource_type='raw', type='upload', folder='ef_clasificacion_de_riesgos')
    fecha_subida = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return str(self.nombre)

class EFMemoriaAnual(models.Model):
    nombre = models.CharField(max_length=200)
    archivo = CloudinaryField(resource_type='raw', type='upload', folder='ef_memoria_anual')
    fecha_subida = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return str(self.nombre)

class RequisitoPlazoFijo(models.Model):
    texto = models.CharField(max_length=255)

    def __str__(self):
        return str(self.texto)
    

class RequisitoMovible(models.Model):
    texto = models.CharField(max_length=255)

    def __str__(self):
        return str(self.texto)
    


class GuiaFinanzas(models.Model):
    titulo = models.CharField(max_length=255)
    paginas = models.IntegerField(blank=True, null=True) 
    link = models.URLField(blank=True, null=True)
    imagen = CloudinaryField(resource_type='image', type='upload', folder="guias_finanzas/imagenes/", blank=True, null=True)
    archivo = CloudinaryField(resource_type='image', type='upload', folder="guias_finanzas/archivos/", blank=True, null=True)

    def __str__(self):
        return str(self.titulo)


class NuestrasVoces(models.Model):
    titulo = models.CharField(max_length=255)
    fecha = models.DateField()
    link = models.URLField(blank=True, null=True)
    imagen = CloudinaryField(resource_type='image', type='upload', folder="docu_nvoces/imagenes/", blank=True, null=True)
    archivo = CloudinaryField(resource_type='image', type='upload', folder="docu_nvoces/archivos/", blank=True, null=True)

    def __str__(self):
        return str(self.titulo)
    
class CarruselHome(models.Model):
    titulo = models.CharField(max_length=255)
    imagen = CloudinaryField(resource_type='image', type='upload', folder="carrusel_home/")

    def __str__(self):
        return str(self.titulo)