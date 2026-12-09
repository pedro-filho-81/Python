from django.db import models
from datetime import date

# Create your models here.
class Livro(models.Model):
    # O modelo Livro representa um livro na biblioteca.
    # Ele possui três campos: título, autor e ano de publicação.
    titulo = models.CharField(max_length=200)
    autor = models.CharField(max_length=100)
    co_autor = models.CharField(max_length=100, blank=True, null=True)
    # O campo 'data_cadastro' armazena a data do dia em que o livro foi cadastrado na biblioteca.
    data_cadastro = models.DateField(default=date.today)

    # O campo 'emprestado' indica se o livro está emprestado ou não.
    # default=False significa que, por padrão, o livro não está emprestado.
    emprestado = models.BooleanField(default=False, blank=True, null=True)
    # O campo 'nome_emprestado' armazena o nome da pessoa que pegou o livro emprestado.
    nome_emprestado = models.CharField(max_length=100, blank=True, null=True)
    data_emprestimo = models.DateTimeField(blank=True, null=True)
    data_devolucao = models.DateTimeField(blank=True, null=True)
    tempo_duracao = models.TimeField(blank=True, null=True)

    def __str__(self):
        # Este método retorna uma representação em string do objeto Livro.
        # Ele é útil para exibir informações sobre o livro de forma legível.
        return f"{self.titulo} - {self.autor} ({self.data_cadastro})"