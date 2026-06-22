from django.urls import path
from . import views

urlpatterns = [

    path(
        'login/',
        views.login_usuario,
        name='login'
    ),

    path(
        'cadastro/',
        views.cadastro,
        name='cadastro'
    ),

    path(
        'logout/',
        views.logout_usuario,
        name='logout'
    ),

    path(
        'minha-conta/',
        views.minha_conta,
        name='minha_conta'
    ),
]