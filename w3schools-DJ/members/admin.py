'''
Incluir membro na interface de administração
Para incluir o modelo Member na interface de administração, 
precisamos informar ao Django que esse modelo deve estar visível 
na interface de administração.

Isso é feito em um arquivo chamado (admin.py), 
localizado na pasta do seu aplicativo (members).
'''
from django.contrib import admin
# Primeiro devemos importar a classe Member 
# do aplicativo members. Usamos o ( . ) ponto 
# para informar que deve ser usado o aplicativo atual
from .models import Member


# administrador inclua em seu registro a classe Memder
admin.site.register(Member)