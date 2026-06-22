from .models import Favorito
from django.shortcuts import redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Avaliacao
from django.db.models import Avg

from .models import Favorito

from django.shortcuts import (
    render,
    get_object_or_404
)

from .models import (
    Produto,
    Categoria
)


def home(request):

    print("HOME FUNCIONANDO")

    pesquisa = request.GET.get(
        'pesquisa'
    )

    categoria_id = request.GET.get(
        'categoria'
    )

    produtos = Produto.objects.all()

    if pesquisa:

        produtos = produtos.filter(
            nome__icontains=pesquisa
        )

    if categoria_id:

        produtos = produtos.filter(
            categoria_id=categoria_id
        )

    categorias = Categoria.objects.all()

    return render(
        request,
        'produtos/home.html',
        {
            'produtos': produtos,
            'categorias': categorias,
        }
    )


def ver_produto(request, id):

    produto = get_object_or_404(
        Produto,
        id=id
    )

    favoritado = False

    if request.user.is_authenticated:

        favoritado = Favorito.objects.filter(
            usuario=request.user,
            produto=produto
        ).exists()

    media_avaliacoes = produto.avaliacoes.aggregate(
        Avg('nota')
    )['nota__avg']

    total_avaliacoes = produto.avaliacoes.count()

    return render(
        request,
        'produtos/produto.html',
        {
            'produto': produto,
            'favoritado': favoritado,
            'media_avaliacoes': media_avaliacoes,
            'total_avaliacoes': total_avaliacoes
        }
    )


@login_required
def favoritar(request, id):

    produto = get_object_or_404(
        Produto,
        id=id
    )

    favorito, criado = Favorito.objects.get_or_create(
        usuario=request.user,
        produto=produto
    )

    if not criado:

        favorito.delete()

    return redirect('ver_produto', id=id)


@login_required
def avaliar_produto(request, id):

    produto = get_object_or_404(
        Produto,
        id=id
    )

    if request.method == 'POST':

        nota = request.POST.get('nota')
        comentario = request.POST.get('comentario')

        Avaliacao.objects.create(
            produto=produto,
            usuario=request.user,
            nota=nota,
            comentario=comentario
        )

        messages.success(
            request,
            'Avaliação enviada!'
        )

    return redirect(
        'ver_produto',
        id=produto.id
    )