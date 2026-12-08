from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def cadastrar_livro(request):
    # Esta função é responsável por lidar com a lógica de cadastro de livros.
    # Ela recebe uma solicitação HTTP (request) e retorna uma resposta HTTP.
    # No momento, ela apenas retorna uma mensagem simples indicando que 
    # a página de cadastro de livros foi acessada.
    return HttpResponse("<h1>Página de cadastro de livros</h1>")

def listar_livros(request):
    # Esta função é responsável por lidar com a lógica de listagem de livros.
    # Ela recebe uma solicitação HTTP (request) e retorna uma resposta HTTP.
    # No momento, ela apenas retorna uma mensagem simples indicando que 
    # a página de listagem de livros foi acessada.
    return HttpResponse("<h1>Página de listagem de livros</h1>")