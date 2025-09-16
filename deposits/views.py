# from django.shortcuts import render

# # Create your views here.

# from django.shortcuts import render

# def index(request):
#     services = [
#         {'id': 1, 'name': 'Вклад без капитализации', 'rate': 7.5, 'days': 365},
#         {'id': 2, 'name': 'Вклад с капитализацией', 'rate': 7.5, 'days': 365},
#         {'id': 3, 'name': 'Вклад с пополнением', 'rate': 7.0, 'days': 365, 'addition': 20000},
#     ]
#     return render(request, 'deposits/index.html', {'services': services})

from django.shortcuts import render

def index(request):
    services = [
        {'id': 1, 'name': 'Вклад без капитализации', 'rate': 7.5, 'days': 365},
        {'id': 2, 'name': 'Вклад с капитализацией', 'rate': 7.5, 'days': 365},
        {'id': 3, 'name': 'Вклад с пополнением', 'rate': 7.0, 'days': 365, 'addition': 20000},
    ]
    return render(request, 'deposits/index.html', {'services': services})

def detail(request, id):
    services = [
        {'id': 1, 'name': 'Вклад без капитализацией', 'rate': 7.5, 'days': 365},
        {'id': 2, 'name': 'Вклад с капитализацией', 'rate': 7.5, 'days': 365},
        {'id': 3, 'name': 'Вклад с пополнением', 'rate': 7.0, 'days': 365, 'addition': 20000},
    ]
    service = next((s for s in services if s['id'] == id), None)
    return render(request, 'deposits/detail.html', {'service': service})

def cart(request):
    cart_items = request.session.get('cart', [])
    services = [
        {'id': 1, 'name': 'Вклад без капитализацией', 'rate': 7.5, 'days': 365},
        {'id': 2, 'name': 'Вклад с капитализацией', 'rate': 7.5, 'days': 365},
        {'id': 3, 'name': 'Вклад с пополнением', 'rate': 7.0, 'days': 365, 'addition': 20000},
    ]
    cart_services = [s for s in services if s['id'] in cart_items]
    return render(request, 'deposits/cart.html', {'cart_services': cart_services})