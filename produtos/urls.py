from django.urls import path
from . import views

urlpatterns = [

    path('', views.home, name='home'),

    path(
        'produto/<int:id>/',
        views.ver_produto,
        name='ver_produto'
    ),

    path(
        'favoritar/<int:id>/',
        views.favoritar,
        name='favoritar'
),

    path(
        'avaliar/<int:id>/',
        views.avaliar_produto,
        name='avaliar_produto'
),
]