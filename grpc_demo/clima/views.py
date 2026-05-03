from django.shortcuts import render
from .grpc_client import consultar_clima

CIUDADES = ["San José", "Cartago", "Limón", "Guanacaste"]

def index(request):
    resultado = None
    if request.method == 'POST':
        ciudad = request.POST.get('ciudad')
        resultado = consultar_clima(ciudad)
    return render(request, 'clima/index.html', {
        'resultado': resultado,
        'ciudades': CIUDADES,
    })

# Create your views here.
