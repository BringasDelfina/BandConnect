from django.urls import path
from .views.home_view import home
from .views.login_view import login_view
from .views.evento_view import (
    evento_list,
    evento_detail,
    evento_create
)
from .views.banda_view import (
    banda_list,
    banda_detail,
    banda_create,
    banda_update,
    banda_delete,
    banda_add_comentario
)
from .views.comentario_view import (
    comentario_list,
    cometario_create
)
from .views.entrada_view import (
    entrada_comprar,
    mis_entradas
)

urlpatterns = [
    path('', home, name='home'),
    path('', login_view, name='root'),

    # EVENTOS
    path('eventos/', evento_list, name='evento_list'),
    path('evento/create/', evento_create, name='evento_create'),
    path('evento/<int:id>/', evento_detail, name='evento_detail'),

    # ENTRADAS
    path('evento/<int:evento_id>/comprar/', entrada_comprar, name='entrada_comprar'),
    path('mis-entradas/', mis_entradas, name='mis_entradas'),

    # BANDAS
    path('bandas/', banda_list, name='banda_list'),
    path('banda/<int:id>/', banda_detail, name='banda_detail'),
    path('banda/create/', banda_create, name='banda_create'),
    path('banda/<int:id>/update/', banda_update, name='banda_update'),
    path('banda/<int:id>/delete/', banda_delete, name='banda_delete'),
    path('banda/<int:id>/add_comentario/', banda_add_comentario, name='banda_add_comentario'),

    # COMENTARIOS
    path('banda/<int:banda_id>/comentarios/', comentario_list, name='comentario_list'),
    path('banda/<int:banda_id>/comentarios/create/', cometario_create, name='comentario_create'),
]