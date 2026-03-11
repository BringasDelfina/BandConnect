from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from models import Banda, Valoracion
from forms import ValoracionForm

@login_required
def valoracion_create_or_update(request, banda_id):
    banda = get_object_or_404(Banda, id=banda_id)

    valoracion, creada = Valoracion.objects.get_or_create(
        banda=banda,
        usuario=request.user
    )

    if request.method == 'POST':
        form = ValoracionForm(request.POST, instance=valoracion)
        if form.is_valid():
            form.save()
            return redirect('banda_detail', banda_id=banda.id)
    else:
        form = ValoracionForm(instance=valoracion)

    return render(request, 'valoraciones/valoracion_form.html', {
        'form': form,
        'banda': banda,
        'creada': creada
    })
