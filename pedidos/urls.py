from django.urls import path

from . import views

urlpatterns = [

    path(
        'checkout/',
        views.checkout,
        name='checkout'
    ),

    path(
        'finalizar/',
        views.finalizar_pedido,
        name='finalizar_pedido'
    ),

    path(
        'sucesso/',
        views.sucesso,
        name='sucesso'
    ),

    path(
        'meus-pedidos/',
        views.meus_pedidos,
        name='meus_pedidos'
    ),
]