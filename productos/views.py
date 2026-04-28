from django.shortcuts import render, get_object_or_404
from django.http import HttpResponse, Http404, HttpResponseRedirect

from .forms import ProductoForm
from .models import Producto


# Create your views here.


# def index(request):
#     productos = Producto.objects.all()  # Devuelve todos los registros
#     # productos = Producto.objects.filter(puntaje=3)  # Selecciona un rango
#     # productos = Producto.object.get(pk=1) # Devuelve 1 por su primary key

#     print(productos)
#     return HttpResponse("Hola mundo")

def index(request):
    productos = Producto.objects.all()

    return render(
        request,
        'index.html',
        context={'productos': productos}
    )


def detalle(request, producto_id):
    producto = get_object_or_404(Producto, id=producto_id)

    # producto = Producto.objects.get(id=producto_id)
    return render(request, 'detalle.html', context={'producto': producto, })


def formulario(request):
    if request.method == 'POST':
        form = ProductoForm(request.POST)

        if form.is_valid():
            form.save()
            return HttpResponseRedirect('/productos')
    else:
        form = ProductoForm()

    return render(
        request,
        'producto_form.html',
        {'form': form}
    )
