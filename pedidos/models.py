from django.db import models

from django.contrib.auth.models import User

from produtos.models import Produto


class Pedido(models.Model):

    usuario = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    criado_em = models.DateTimeField(
        auto_now_add=True
    )

    finalizado = models.BooleanField(
        default=False
    )

    def __str__(self):

        return f'Pedido {self.id}'


class ItemPedido(models.Model):

    pedido = models.ForeignKey(
        Pedido,
        on_delete=models.CASCADE
    )

    produto = models.ForeignKey(
        Produto,
        on_delete=models.CASCADE
    )

    quantidade = models.PositiveIntegerField()

    preco = models.DecimalField(
        max_digits=8,
        decimal_places=2
    )

    def __str__(self):

        return self.produto.nome