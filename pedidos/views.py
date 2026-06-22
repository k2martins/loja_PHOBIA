from django.contrib import messages
from django.shortcuts import (
    render,
    redirect
)

from .models import (
    Pedido,
    ItemPedido
)

from produtos.models import Produto


def checkout(request):

    carrinho = request.session.get(
        'carrinho',
        {}
    )

    produtos = []

    total = 0

    for produto_id, quantidade in carrinho.items():

        produto = Produto.objects.get(
            id=produto_id
        )

        subtotal = produto.preco * quantidade

        total += subtotal

        produtos.append({
            'produto': produto,
            'quantidade': quantidade,
            'subtotal': subtotal
        })

    return render(
        request,
        'pedidos/checkout.html',
        {
            'produtos': produtos,
            'total': total
        }
    )


def finalizar_pedido(request):

    if not request.user.is_authenticated:

        return redirect('login')

    carrinho = request.session.get(
        'carrinho',
        {}
    )

    pedido = Pedido.objects.create(
        usuario=request.user,
        finalizado=True
    )

    for produto_id, quantidade in carrinho.items():

        produto = Produto.objects.get(
            id=produto_id
        )

        ItemPedido.objects.create(
            pedido=pedido,
            produto=produto,
            quantidade=quantidade,
            preco=produto.preco
        )

        produto.estoque -= quantidade
        produto.save()

    request.session['carrinho'] = {}

    messages.success(
        request,
        'Pedido realizado com sucesso!'
)

    return redirect('sucesso')


def sucesso(request):

    return render(
        request,
        'pedidos/sucesso.html'
    )

def meus_pedidos(request):

    if not request.user.is_authenticated:

        return redirect('login')

    pedidos = Pedido.objects.filter(
        usuario=request.user
    ).order_by('-criado_em')

    pedidos_com_total = []

    for pedido in pedidos:

        itens = ItemPedido.objects.filter(
            pedido=pedido
        )

        total = 0

        for item in itens:

            total += item.preco * item.quantidade

        pedidos_com_total.append({
            'pedido': pedido,
            'itens': itens,
            'total': total
        })

    return render(
        request,
        'pedidos/meus_pedidos.html',
        {
            'pedidos_com_total': pedidos_com_total
        }
    )