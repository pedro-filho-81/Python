from django.contrib import admin
# importe o modelo Livro do arquivo models.py
from .models import Livro

#  registre o modelo Livro no site de administração do Django
admin.site.register(Livro)
