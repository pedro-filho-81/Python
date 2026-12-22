from django.urls import path
# Importa a view members do arquivo views.py
from . import views

urlpatterns = [

    path('testing/', views.testing, name='testing'),
    path('', views.main, name='main'),    
    # Adicionar URLs
    # Agora precisamos garantir que a URL aponte para 
    # a visualização correta, com como parâmetro./details/id
    path('members/details/<int:id>', views.details, name='details'),

    # adicionado o path(caminho) para a views members
    # o caminho 'members/' será associado à função members na views.py
    path('members/', views.members, name='members'),
]
