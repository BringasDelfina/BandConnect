from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from ..repositories.evento_repository import EventoRepository
from ..forms import EventoForm
from BandConnect_app.models import Evento


def evento_list(request):
    evento_repository = EventoRepository()
    eventos = evento_repository.get_all()

    return render(
        request,
        'evento/evento_list.html',
        {"eventos": eventos}
    )


def evento_detail(request, id):
    evento = get_object_or_404(Evento, id=id)

    return render(
        request,
        'evento/evento_detail.html',
        {'evento': evento}
    )


def evento_create(request):
    if request.method == "POST":
        form = EventoForm(request.POST)
        if form.is_valid():
            evento_repository = EventoRepository()
            evento_repository.create(form.cleaned_data)
            return redirect('evento_list')
    else:
        form = EventoForm()

    return render(
        request,
        'evento/evento_form.html',
        {"form": form, "titulo": "Crear Evento"}
    )


@login_required
def comprar_entrada(request, id):
    evento = get_object_or_404(Evento, id=id)

    if evento.es_gratuito:
        return redirect('evento_detail', id=evento.id)

    from django.contrib import messages
    messages.success(request, "Compra realizada con éxito 🎉")

    return redirect('evento_list')  # 👈 ESTO es lo importante