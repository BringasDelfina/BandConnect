from django.shortcuts import render, redirect
from ..repositories.comentario_repository import ComentarioRepository
from ..forms import ComentarioForm

def cometario_create(request):
    if request.method == "POST":
        form=ComentarioForm(request.POST)
        if form.is_valid():
            comentario_repository = ComentarioRepository()
            comentario_repository.create(form.cleaned_data)
            return redirect('evento_list')
    else:
        form=ComentarioForm()
    return render(
        request,
        'comentario_form.html',
        {"form": form, "titulo": "Crear Comentario"}
    )

def comentario_delete(request, id):
    comentario_repository = ComentarioRepository()
    comentario_repository.delete(id)
    return redirect("evento_list")


def comentario_list(request):
    comentario_repository = ComentarioRepository()
    comentarios = comentario_repository.get_all()

    return render(
        request,
        'comentario_list.html',
        {"comentarios": comentarios}
    )