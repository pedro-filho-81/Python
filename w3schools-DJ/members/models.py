from django.db import models

# cria a classe Member que representa um membro do site
class Member(models.Model):

    '''Representa um membro do site com informações básicas 
    como nome, sobrenome, email e data de entrada.'''
    
    # first_name, last_name são campos de texto com tamanho máximo de 255 caracteres
    first_name = models.CharField(max_length=255)
    last_name = models.CharField(max_length=255)

    # adicionando um campo de número de telefone como IntegerField
    # phone_number é um campo para número de telefone
    phone_number = models.IntegerField(null=True, blank=True)

    # email é um campo de email único
    # null=True significa que o campo pode ser nulo
    # blank=True significa que o campo pode ser deixado em branco.
    email = models.EmailField(unique=True, null=True, blank=True)
    
    # join_date é um campo de data e hora que é preenchido automaticamente 
    # com a data e hora atual quando o membro é criado
    join_date = models.DateTimeField(auto_now_add=True, null=True, blank=True)

    # define o método __str__ para retornar uma representação legível 
    # do objeto Member para o usuário.
    def __str__(self):
        # retorna o nome completo do membro concatenando first_name e last_name
        return f"{self.first_name} {self.last_name} {self.join_date}"    


class Detail(models.Model):
    '''
        detalhe do membro    
    '''
    pass
