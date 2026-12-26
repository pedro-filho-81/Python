from django.urls import path
# Importa a view members do arquivo views.py
from . import views

urlpatterns = [

    path('testando/', views.testando, name='testando'),
    # adiciona ao alpicativo members a função variaveis 
    # que está no arquivo views.py
    path('variaveis/', views.variaveis, name='variaveis'),
    # adiciona ao alpicativo members a função testing 
    # que está no arquivo views.py
    path('testing/', views.testing, name='testing'),
    # adiciona ao alpicativo members a função members
    # que está no arquivo views.py
    path('', views.main, name='main'),

    # Adicionar URLs
    # Agora precisamos garantir que a URL aponte para 
    # a visualização correta, com como parâmetro./details/id
    path('members/details/<int:id>', views.details, name='details'),

    # adicionado o path(caminho) para a views members
    # o caminho 'members/' será associado à função members na views.py
    path('members/', views.members, name='members'),
]
