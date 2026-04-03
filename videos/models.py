from django.db import models
from django.contrib.auth.models import User

class Video(models.Model):
    TIPO_VIDEO = [
        ('normal', 'Video normal'),
        ('live', 'En vivo'),
    ]

    usuario = models.ForeignKey(User, on_delete=models.CASCADE, related_name='videos', null=True, blank=True)
    titulo = models.CharField(max_length=200)
    descripcion = models.TextField()
    archivo_video = models.FileField(upload_to='videos/', blank=True, null=True)
    url_video = models.URLField(blank=True, null=True)
    miniatura = models.ImageField(upload_to='miniaturas/', blank=True, null=True)
    tipo = models.CharField(max_length=10, choices=TIPO_VIDEO, default='normal')
    fecha_subida = models.DateTimeField(auto_now_add=True)
    publicado = models.BooleanField(default=True)

    def __str__(self):
        return self.titulo


class Comentario(models.Model):
    video = models.ForeignKey(Video, on_delete=models.CASCADE, related_name='comentarios')
    nombre = models.CharField(max_length=100)
    texto = models.TextField()
    fecha_creacion = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'Comentario de {self.nombre} en {self.video.titulo}'
