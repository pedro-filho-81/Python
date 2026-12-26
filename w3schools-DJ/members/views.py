from django.shortcuts import render
from django.http import HttpResponse
from .models import Member
from django.template import loader

# Cria a função members que retorna uma resposta HTTP 
# com a mensagem "Hello, World!"
# return HttpResponse("Hello, World!")
# Cria a função members que renderiza o template 'all_members.html'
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


'''
Criar nova Visualização
No arquivo, que irá lidar com as solicitações 
recebidas para a URL: /details/
'''
# Chega como parâmetro.id
def details(request, id):
    # Usa o (id) para localizar o registro correto 
    # na tabela de Membros.
    mymembers = Member.objects.get(id=id)
    # Carrega o modelo.details.html
    template = loader.get_template('details.html')
    # Cria um objeto contendo o membro.
    context = {
        # Envia o objeto para o modelo.
        'mymembers': mymembers,
    }
    # Exibe o HTML que é renderizado pelo modelo.
    return HttpResponse(template.render(context, request))


def main(request):
    # Carrega o modelo.main.html
    template = loader.get_template('main.html')
    # Exibe o HTML que é renderizado pelo modelo.
    return HttpResponse(template.render())


def testing(request):
    mymembers = Member.objects.all().values()
    context = {
        'mymembers': mymembers,
    }
    return render(request, 'template.html', context)


def variaveis(request):
    # template recebe o arquivo variáveis.html obtino da pasta templates
    # template = loader.get_template('variaveis.html')
    # cria o dicionário context
    context = {
        # cria a chave firstname que recebe o valor Pedro Filho
        # que vai aparecer no html
        'firstname': 'Pedro Filho'
    }
    return render(request, 'variaveis.html', context)

def testando(request):
    context = {
        'x': ['Maçã', 'Banana', 'Cereja'],
        'y': ['Maçã', 'Banana', 'Cereja'],
    }

    return render(request, 'is_notis_with.html', context)