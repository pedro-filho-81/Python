'''
Configuração de URLs para o projeto Biblioteca.

A lista `urlpatterns` direciona URLs para views. Para mais informações, consulte:

https://docs.djangoproject.com/en/6.1/topics/http/urls/
Exemplos:
Views de função

1. Adicione uma importação: from my_app import views

2. Adicione uma URL ao urlpatterns: path('', views.home, name='home')
Views baseadas em classe

1. Adicione uma importação: from other_app.views import Home

2. Adicione uma URL ao urlpatterns: path('', Home.as_view(), name='home')
Incluindo outra configuração de URL

1. Importe a função include(): from django.urls import include, path

2. Adicione uma URL ao urlpatterns: path('blog/', include('blog.urls'))
Enviar feedback
'''

from django.contrib import admin
from django.urls import path, include

# urlpatterns é uma lista que contém as rotas do projeto. 
# Cada rota é definida usando a função path(), que mapeia 
# uma URL para uma view específica. No exemplo acima, 
# temos duas rotas definidas: A primeira rota é para o painel 
# de administração do Django, que é acessível através da
urlpatterns = [
    path('admin/', admin.site.urls),
    # A segunda rota é para o aplicativo "livro", que é incluído usando 
    # a função include(). Isso significa que todas as URLs definidas 
    # no arquivo urls.py do aplicativo "livro" serão acessíveis a partir 
    # da URL /livro/ do projeto principal.
    path('livro/', include('livro.urls')),
    # A terceira rota é para o aplicativo "usuarios", que é incluído usando
    # a função include(). Isso significa que todas as URLs definidas
    # no arquivo urls.py do aplicativo "usuarios" serão acessíveis a partir
    # da URL /usuarios/ do projeto principal.
    path('usuarios/', include('usuarios.urls')),
]
