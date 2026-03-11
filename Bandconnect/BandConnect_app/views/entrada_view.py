from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from ..models import Evento, Entrada
from ..forms import EntradaCompraForm

@login_required
def entrada_comprar(request, evento_id):
    evento = get_object_or_404(Evento, id=evento_id)

    if request.method == 'POST':
        form = EntradaCompraForm(request.POST)
        if form.is_valid():
            entrada = form.save(commit=False)
            entrada.evento = evento
            entrada.comprador = request.user
            entrada.precio_total = entrada.cantidad * 5000  
            entrada.save()
            return redirect('mis_entradas')
    else:
        form = EntradaCompraForm()

    return render(request, 'entrada/entrada_comprar.html', {
        'form': form,
        'evento': evento
    })

@login_required
def mis_entradas(request):
    entradas = Entrada.objects.filter(comprador=request.user)

    return render(request, 'entrada/mis_entradas.html', {
        'entradas': entradas
    })

