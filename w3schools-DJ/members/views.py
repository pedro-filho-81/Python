from django.shortcuts import render
from django.http import HttpResponse
from .models import Member
from django.template import loader

# Cria a função members que retorna uma resposta HTTP 
# com a mensagem "Hello, World!"
# return HttpResponse("Hello, World!")

# Cria a função members que renderiza o template 'myfirst.html'
def members(request):
    # Cria um objeto com todos os valores do modelo.mymembers Member
    mymembers = Member.objects.all().values()
    # Carrega o template.all_members.html
    template = loader.get_template('all_members.html')
    # Cria um objeto contendo o objeto. mymembers
    context = {
        # Envia o objeto para o modelo.
        'mymembers': mymembers,
    }
    # Exibe o HTML que é renderizado pelo modelo.
    return HttpResponse(template.render(context, request))