from django.urls import path
from . import views

# urlpatterns é uma lista que contém as rotas do projeto. 
# Cada rota é definida usando a função path(), que mapeia
urlpatterns = [
    # uma URL para uma view específica. No exemplo acima, temos duas rotas definidas:
    # A primeira rota é para a view cadastrar_usuario, que é acessível
    path('cadastrar/', views.cadastrar_usuario, name='cadastrar_usuario'),
    path('login/', views.login_usuario, name='login_usuario'),
]