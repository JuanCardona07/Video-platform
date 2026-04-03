from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Video, Comentario

class VideoForm(forms.ModelForm):
    class Meta:
        model = Video
        fields = ['titulo', 'descripcion', 'archivo_video', 'url_video', 'miniatura', 'tipo', 'publicado']

    def clean(self):
        cleaned_data = super().clean()
        archivo_video = cleaned_data.get('archivo_video')
        url_video = cleaned_data.get('url_video')

        if not archivo_video and not url_video:
            raise forms.ValidationError('Debes subir un archivo de video o proporcionar una URL.')

        if archivo_video and url_video:
            raise forms.ValidationError('Solo debes elegir una opción: archivo de video o URL.')

        return cleaned_data


class ComentarioForm(forms.ModelForm):
    class Meta:
        model = Comentario
        fields = ['texto']


class RegistroUsuarioForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']
