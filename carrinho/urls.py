from django.urls import path
from . import views

urlpatterns = [

    path(
        '',
        views.ver_carrinho,
        name='ver_carrinho'
    ),

    path(
        'adicionar/<int:produto_id>/',
        views.adicionar_carrinho,
        name='adicionar_carrinho'
    ),

    path(
        'remover/<int:produto_id>/',
        views.remover_carrinho,
        name='remover_carrinho'
    ),

    path(
        'aumentar/<int:produto_id>/',
        views.aumentar_quantidade,
        name='aumentar_quantidade'
    ),

    path(
        'diminuir/<int:produto_id>/',
        views.diminuir_quantidade,
        name='diminuir_quantidade'
    ),

    path(
        'limpar/',
        views.limpar_carrinho,
        name='limpar_carrinho'
    ),
]