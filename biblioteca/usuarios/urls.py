from django.urls import path
from . import views

# urlpatterns é uma lista que contém as rotas do projeto. 
# Cada rota é definida usando a função path(), que mapeia 
urlpatterns = [
    # uma URL para uma view específica. No exemplo temos duas rotas definidas:
    # A primeira rota é para a view cadastrar_usuario, que é acessível 
    # através da URL /usuarios/cadastrar/ do projeto principal.
    path('cadastrar/', views.cadastrar_usuario, name='cadastrar_usuario'),
    # A segunda rota é para a view login_usuario, que é acessível
    # através da URL /usuarios/login/ do projeto principal.
    path('login/', views.login_usuario, name='login_usuario'),
]