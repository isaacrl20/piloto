from django.shortcuts import render


def index(request):
    return render(request, 'home/index.html')


def sobre(request):
    return render(request, 'home/sobre.html')


def contato(request):
    return render(request, 'home/contato.html')


def ajuda(request):
    return render(request, 'home/ajuda.html')


def perfil(request, usuario):
    return render(request, 'home/perfil.html', {'usuario': usuario})


DIAS = {
    1: 'domingo',
    2: 'segunda-feira',
    3: 'terça-feira',
    4: 'quarta-feira',
    5: 'quinta-feira',
    6: 'sexta-feira',
    7: 'sábado',
}


def dia_semana(request, numero):
    dia = DIAS.get(numero)
    return render(request, 'home/dia_semana.html', {
        'numero': numero,
        'dia': dia,
    })