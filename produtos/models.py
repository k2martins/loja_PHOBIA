from django.db import models

class Categoria(models.Model):

    nome = models.CharField(
        max_length=100
    )

    def __str__(self):

        return self.nome

class Produto(models.Model):

    categoria = models.ForeignKey(
    Categoria,
    on_delete=models.CASCADE,
    related_name='produtos'
)

    nome = models.CharField(max_length=100)

    descricao = models.TextField()

    preco = models.DecimalField(
        max_digits=8,
        decimal_places=2
    )

    imagem = models.ImageField(
        upload_to='produtos/'
    )

    estoque = models.PositiveIntegerField(
    default=0
)

    disponivel = models.BooleanField(default=True)

    def __str__(self):
        return self.nome
    
from django.contrib.auth.models import User

class Favorito(models.Model):

    usuario = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    produto = models.ForeignKey(
        Produto,
        on_delete=models.CASCADE
    )

    class Meta:

        unique_together = (
            'usuario',
            'produto'
        )

    def __str__(self):

        return f'{self.usuario} - {self.produto}'
    
    
class Avaliacao(models.Model):

    produto = models.ForeignKey(
        Produto,
        on_delete=models.CASCADE,
        related_name='avaliacoes'
    )

    usuario = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    nota = models.IntegerField()

    comentario = models.TextField()

    criado_em = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):

        return f'{self.usuario} avaliou {self.produto}'