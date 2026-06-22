def total_carrinho(request):

    carrinho = request.session.get(
        'carrinho',
        {}
    )

    quantidade_total = sum(
        carrinho.values()
    )

    return {
        'quantidade_carrinho': quantidade_total
    }