from django.urls import path
from . import views

urlpatterns = [
  path('', views.home, name='home'),
  path('video/<int:video_id>/', views.detalle_video, name='detalle_video'),
  path('subir/', views.subir_video, name='subir_video'),
  path('registro/', views.registro, name='registro'),
  path('video/<int:video_id>/editar/', views.editar_video, name='editar_video'),
  path('video/<int:video_id>/eliminar/', views.eliminar_video, name='eliminar_video'),
]
