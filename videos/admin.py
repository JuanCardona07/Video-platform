from django.contrib import admin
from .models import Video, Comentario

@admin.register(Video)
class VideoAdmin(admin.ModelAdmin):
  list_display = ('titulo', 'usuario', 'tipo', 'publicado', 'fecha_subida')
  list_filter = ('tipo', 'publicado', 'fecha_subida')
  search_fields = ('titulo', 'descripcion')

@admin.register(Comentario)
class ComentarioAdmin(admin.ModelAdmin):
  list_display = ('nombre', 'video', 'fecha_creacion')
  list_filter = ('fecha_creacion',)
  search_fields = ('nombre', 'texto')
