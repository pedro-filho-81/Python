from django.urls import path
# Importa a view members do arquivo views.py
from . import views

urlpatterns = [
    # adicionado o path(caminho) para a views members
    # o caminho 'members/' será associado à função members na views.py
    path('members/', views.members, name='members'),
]
