from django.db import models

# Create your models here.
class Livro(models.Model):
    # O modelo Livro representa um livro na biblioteca.
    # Ele possui três campos: título, autor e ano de publicação.
    titulo = models.CharField(max_length=200)
    autor = models.CharField(max_length=100)
    co_autor = models.CharField(max_length=100, blank=True, null=True)
    ano_publicacao = models.IntegerField()
    data_cadastro = models.DateTimeField(auto_now_add=True)
    emprestado = models.BooleanField(default=False)
    nome_emprestado = models.CharField(max_length=100, blank=True, null=True)
    data_emprestimo = models.DateTimeField(blank=True, null=True)
    data_devolucao = models.DateTimeField(blank=True, null=True)
    tempo_duracao = models.TimeField(blank=True, null=True)

    def __str__(self):
        # Este método retorna uma representação em string do objeto Livro.
        # Ele é útil para exibir informações sobre o livro de forma legível.
        return f"{self.titulo} - {self.autor} ({self.ano_publicacao})"