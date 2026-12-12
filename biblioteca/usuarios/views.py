from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
# cria uma view chamada cadastrar_usuario 
# que recebe um objeto request como parâmetro.
def cadastrar_usuario(request):
    # a view renderiza o template 'cadastro.html'.
    return render(request, 'cadastro.html')
    # a view retorna uma resposta HTTP com o conteúdo "<h1>Página de cadastro de usuário</h1>".
    # return HttpResponse("<h1>Página de cadastro de usuário</h1>")

# cria uma view chamada login_usuario que também 
# recebe um objeto request como parâmetro.
def login_usuario(request):
    # a view renderiza o template 'login.html'.
    return render(request, 'login.html')

    # a view retorna uma resposta HTTP com o conteúdo "<h1>Página de login de usuário</h1>".
    # return HttpResponse("<h1>Página de login de usuário</h1>")
