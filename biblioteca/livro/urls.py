from django.urls import path
from . import views

# urlpatterns é uma lista que contém as rotas do projeto. 
# Cada rota é definida usando a função path(), que mapeia 
# uma URL para uma view específica.
# No exemplo acima, temos duas rotas definidas:
urlpatterns = [
    # A primeira rota é para a view cadastrar_livro, que é acessível 
    # através da URL /cadastrar/. Quando um usuário acessa essa URL, 
    # a função cadastrar_livro será chamada para processar a solicitação.
    path('cadastrar/', views.cadastrar_livro, name='cadastrar_livro'),

    # A segunda rota é para a view listar_livros, que é acessível através 
    # da URL /listar/. Quando um usuário acessa essa URL, 
    # a função listar_livros será chamada para processar a solicitação.  
    path('listar/', views.listar_livros, name='listar_livros'),
]
