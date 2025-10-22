from django.db import models
from cloudinary.models import CloudinaryField
from cloudinary.uploader import upload

class AdminUser(models.Model):
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=255)

    def __str__(self):
        return str(self.email)

class EFAuditado(models.Model):
    nombre = models.CharField(max_length=200)
    descripcion = models.TextField(blank=True)
    archivo = CloudinaryField(resource_type='raw', folder='ef_auditados', type='upload')
    fecha_subida = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return str(self.nombre)
    
    def save(self, *args, **kwargs):
        # Si es un archivo nuevo
        if self.archivo and not self.archivo.public_id.startswith('ef_auditados/'): # pylint: disable=no-member
            resultado = upload(
                self.archivo.file, # pylint: disable=no-member
                resource_type="raw",
                folder="ef_auditados",
                upload_preset="public_upload",  # 🔹 aquí se usa el preset público
            )
            self.archivo.name = resultado["public_id"]
        super().save(*args, **kwargs)
    
    
class EFTrimestrales(models.Model):
    nombre = models.CharField(max_length=200)
    descripcion = models.TextField(blank=True)
    archivo = models.FileField(upload_to='ef_trimestrales/')
    fecha_subida = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return str(self.nombre)
    
class EFClasiRiesgos(models.Model):
    nombre = models.CharField(max_length=200)
    descripcion = models.TextField(blank=True)
    archivo = models.FileField(upload_to='ef_clasificacion_de_riesgos/')
    fecha_subida = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return str(self.nombre)

class EFMemoriaAnual(models.Model):
    nombre = models.CharField(max_length=200)
    archivo = models.FileField(upload_to='ef_memoria_anual/')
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
    paginas = models.CharField(max_length=50)
    link = models.URLField(blank=True, null=True)
    imagen = models.ImageField(upload_to="guias_finanzas/imagenes/", blank=True, null=True)
    archivo = models.FileField(upload_to="guias_finanzas/archivos/", blank=True, null=True)

    def __str__(self):
        return str(self.titulo)


class NuestrasVoces(models.Model):
    titulo = models.CharField(max_length=255)
    fecha = models.DateField()
    link = models.URLField(blank=True, null=True)
    imagen = models.ImageField(upload_to="docu_nvoces/imagenes/", blank=True, null=True)
    archivo = models.FileField(upload_to="docu_nvoces/archivos/", blank=True, null=True)

    def __str__(self):
        return str(self.titulo)