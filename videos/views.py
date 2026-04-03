from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from .models import Video
from .forms import VideoForm, ComentarioForm, RegistroUsuarioForm

def home(request):
    videos = Video.objects.filter(publicado=True).order_by('-fecha_subida')
    return render(request, 'home.html', {'videos': videos})

def detalle_video(request, video_id):
    video = get_object_or_404(Video, id=video_id, publicado=True)
    comentarios = video.comentarios.all().order_by('-fecha_creacion')

    if request.method == 'POST':
        if not request.user.is_authenticated:
            return redirect('login')

        form = ComentarioForm(request.POST)
        if form.is_valid():
            comentario = form.save(commit=False)
            comentario.video = video
            comentario.nombre = request.user.username
            comentario.save()
            return redirect('detalle_video', video_id=video.id)
    else:
        form = ComentarioForm()

    context = {
        'video': video,
        'comentarios': comentarios,
        'form': form,
    }
    return render(request, 'detalle_video.html', context)

@login_required
def subir_video(request):
    if request.method == 'POST':
        form = VideoForm(request.POST, request.FILES)
        if form.is_valid():
            video = form.save(commit=False)
            video.usuario = request.user
            video.save()
            return redirect('home')
    else:
        form = VideoForm()

    return render(request, 'subir_video.html', {'form': form})

def registro(request):
    if request.method == 'POST':
        form = RegistroUsuarioForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
    else:
        form = RegistroUsuarioForm()

    return render(request, 'registro.html', {'form': form})

@login_required
def editar_video(request, video_id):
    video = get_object_or_404(Video, id=video_id, usuario=request.user)

    if request.method == 'POST':
        form = VideoForm(request.POST, request.FILES, instance=video)
        if form.is_valid():
            video_editado = form.save(commit=False)
            video_editado.usuario = request.user
            video_editado.save()
            return redirect('detalle_video', video_id=video.id)
    else:
        form = VideoForm(instance=video)

    return render(request, 'editar_video.html', {'form': form, 'video': video})

@login_required
def eliminar_video(request, video_id):
    video = get_object_or_404(Video, id=video_id, usuario=request.user)

    if request.method == 'POST':
        video.delete()
        return redirect('home')

    return render(request, 'eliminar_video.html', {'video': video})
