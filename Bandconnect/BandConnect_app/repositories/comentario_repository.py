from typing import List, Optional
from BandConnect_app.models import Comentario
from BandConnect_app.forms import ComentarioForm
from django.shortcuts import render, redirect

class ComentarioRepository:
    
    def get_all(self) -> List[Comentario]:
        return Comentario.objects.all()

    def filter_by_id(self, id: int) -> Optional[Comentario]:
        try:
            return Comentario.objects.get(id=id)
        except Comentario.DoesNotExist:
            return None

    def delete(self, id: int):
        comentario = Comentario.objects.get(id=id)
        comentario.delete()

    def get_by_evento(self, evento_id):
        return Comentario.objects.filter(evento_id=evento_id)


def cometario_create(request):
    if request.method == "POST":
        form = ComentarioForm(request.POST)
        if form.is_valid():
            comentario_repository = ComentarioRepository()

            comentario_repository.create(
                evento=form.cleaned_data['evento'],
                autor=form.cleaned_data['autor'],
                texto=form.cleaned_data['texto'],
            )

            return redirect('evento_list')
    else:
        form = ComentarioForm()

    return render(
        request,
        'comentario_form.html',
        {"form": form, "titulo": "Crear Comentario"}
    )


    def update(
            self,
            comentario: Comentario,
            texto: str,
        ):
            comentario.texto = texto
            comentario.save()
