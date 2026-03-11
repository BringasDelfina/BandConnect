from django.shortcuts import render, redirect, get_object_or_404
from ..repositories.banda_repository import BandaRepository
from ..repositories.comentario_repository import ComentarioRepository
from ..forms import BandaForm
from BandConnect_app.models import Evento
from django.utils import timezone
from ..models import Banda


def banda_list(request):
    bandas = Banda.objects.all()
    return render(request, 'evento/evento_list.html', {
        'eventos': bandas
    })

def banda_detail(request, id):
    banda_repository = BandaRepository()
    banda = banda_repository.get_by_id(id)
    from BandConnect_app.models import Evento
    eventos = Evento.objects.filter(banda=banda)
    return render(
        request,
        'banda/banda_detail.html',
        {"banda": banda, "eventos": eventos}
    )


def banda_create(request):
    if request.method == "POST":
        form = BandaForm(request.POST, request.FILES)
        if form.is_valid():
            data = form.cleaned_data

            banda_repository = BandaRepository()
            banda_repository.create(
                nombre=data["nombre"],
                genero=data["genero"],
                integrantes=data["integrantes"],
                imagen=data.get("imagen")
            )
            return redirect('evento_list')
    else:
        form = BandaForm()

    return render(
        request,
        'banda_form.html',
        {"form": form, "titulo": "Crear Banda"}
    )


def banda_update(request, id):
    repo = BandaRepository()
    banda = repo.get_by_id(id)

    if request.method == "POST":
        form = BandaForm(request.POST, request.FILES)
        if form.is_valid():
            data = form.cleaned_data
            repo.update(
                banda=banda,
                nombre=data["nombre"],
                genero=data["genero"],
                integrantes=data["integrantes"],
                imagen=data.get("imagen")
            )
            return redirect("evento_list")
    else:
        form = BandaForm(instance=banda)

    return render(
        request,
        "banda/banda_form.html",
        {"form": form, "titulo": "Editar Banda"}
    )


def banda_delete(request, id):
    repo = BandaRepository()
    banda = repo.get_by_id(id)

    if request.method == "POST":
        repo.delete(banda)
        return redirect("evento_list")

    return render(
        request,
        "banda/banda_delete.html",
        {"banda": banda}
    )


def banda_add_comentario(request, id):
    from BandConnect_app.models import Evento, Comentario
    if request.method == "POST" and request.user.is_authenticated:
        texto = request.POST.get("texto")
        eventos = Evento.objects.filter(banda_id=id)
        if eventos.exists() and texto:
            evento = eventos.first()
            comentario = Comentario(texto=texto, autor=request.user, evento=evento)
            comentario.save()
        else:
            print('No se pudo crear el comentario:', texto, eventos)
    return redirect('banda_detail', id=id)

