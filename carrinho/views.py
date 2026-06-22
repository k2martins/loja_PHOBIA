from django.contrib import messages
from django.shortcuts import (
    render,
    redirect,
    get_object_or_404
)

from produtos.models import Produto


def adicionar_carrinho(request, produto_id):
    produto = get_object_or_404(
        Produto,
        id=produto_id
    )

    if produto.estoque <= 0:
        messages.error(
            request,
            'Produto sem estoque!'
        )

        return redirect(
            'ver_produto',
            id=produto.id
        )

    carrinho = request.session.get(
        'carrinho',
        {}
    )

    produto_id = str(produto_id)
    quantidade_no_carrinho = carrinho.get(
        produto_id,
        0
    )

    if quantidade_no_carrinho >= produto.estoque:
        messages.warning(
            request,
            'Você atingiu o limite de estoque.'
    )

        return redirect(
        'ver_produto',
        id=produto.id
    )

    if produto_id in carrinho:

        carrinho[produto_id] += 1

    else:

        carrinho[produto_id] = 1

    request.session['carrinho'] = carrinho

    messages.success(
        request,
        'Produto adicionado ao carrinho!'
)

    return redirect('ver_carrinho')


def remover_carrinho(request, produto_id):

    carrinho = request.session.get(
        'carrinho',
        {}
    )

    produto_id = str(produto_id)

    if produto_id in carrinho:

        del carrinho[produto_id]

    request.session['carrinho'] = carrinho

    return redirect('ver_carrinho')


def ver_carrinho(request):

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
        'carrinho/carrinho.html',
        {
            'produtos': produtos,
            'total': total
        }
    )

def aumentar_quantidade(request, produto_id):

    carrinho = request.session.get(
        'carrinho',
        {}
    )

    produto_id = str(produto_id)

    if produto_id in carrinho:

        carrinho[produto_id] += 1

    request.session['carrinho'] = carrinho

    return redirect('ver_carrinho')


def diminuir_quantidade(request, produto_id):

    carrinho = request.session.get(
        'carrinho',
        {}
    )

    produto_id = str(produto_id)

    if produto_id in carrinho:

        carrinho[produto_id] -= 1

        if carrinho[produto_id] <= 0:

            del carrinho[produto_id]

    request.session['carrinho'] = carrinho

    return redirect('ver_carrinho')


def limpar_carrinho(request):

    request.session['carrinho'] = {}

    return redirect('ver_carrinho')