from django.contrib import messages
from django.shortcuts import (
    render,
    redirect
)

from produtos.models import Favorito

from django.contrib.auth.models import User

from django.contrib.auth import (
    authenticate,
    login,
    logout
)


def cadastro(request):

    if request.method == 'POST':

        username = request.POST['username']

        email = request.POST['email']

        senha = request.POST['password']

        if User.objects.filter(
            username=username
        ).exists():

            messages.error(
                request,
                'Esse nome de usuário já existe.'
            )

            return redirect('cadastro')

        usuario = User.objects.create_user(
            username=username,
            email=email,
            password=senha
        )

        login(request, usuario)

        messages.success(
            request,
            'Conta criada com sucesso!'
        )

        return redirect('home')

    return render(
        request,
        'usuarios/cadastro.html'
    )


def login_usuario(request):

    if request.method == 'POST':

        username = request.POST['username']

        senha = request.POST['password']

        usuario = authenticate(
            request,
            username=username,
            password=senha
        )

        if usuario:

            login(request, usuario)

            messages.success(
                request,
                'Login realizado com sucesso!'
)

            return redirect('home')

    return render(
        request,
        'usuarios/login.html'
    )


def logout_usuario(request):

    logout(request)

    messages.success(
        request,
        'Você saiu da conta.'
)

    return redirect('home')


from pedidos.models import Pedido


def minha_conta(request):

    pedidos = Pedido.objects.filter(
        usuario=request.user
    ).order_by('-id')

    total_pedidos = pedidos.count()

    total_gasto = sum(
        pedido.total
        for pedido in pedidos
    )

    favoritos = Favorito.objects.filter(
    usuario=request.user
)

    return render(
        request,
        'usuarios/minha_conta.html',
        {
            'pedidos': pedidos,
            'total_pedidos': total_pedidos,
            'total_gasto': total_gasto,
            'favoritos': favoritos,
        }
    )