'''
Número de parâmetros e argumentos

Por padrão, se sua  função tem 2 parâmetros, 
ela deve ser chamada com 2 argumentos.

Se sua função tem 2 argumentos, é porque ela deve 
ter 2 parâmetros, caso contrário, o Python 
retornará um erro.

'''
# Exemplo de função com parâmetro e argumento:
print("Exemplo de função com 2 parâmetros.")
def my_function(nome, idade): # (nome e idade) são os parâmetros
# imprime uma mensagem de saudação usando os parâmetros nome e idade
  print(f"Hello {nome}, você tem {idade} anos")

print('''def my_function(nome, idade): # (nome e idade) são os parâmetros
# imprime uma mensagem de saudação usando os parâmetros nome e idade
  print(f"Hello {nome}, você tem {idade} anos")''')

# Chamando a função com um argumento
# Um ARGUMENTO é o valor real que é enviado à função quando ela é chamada
print("Chamando a função com vários argumentos:")
print("my_function('Emil', 25) # 'Emil' e 25 são os argumentos")


'''
Número de argumentos
Por padrão, uma função deve ser chamada com o número correto de argumentos.
Se sua função espera 2 argumentos, é porque ela tem 2 parâmetros, 
e você deve chamá-la passando exatamente 2 argumentos.

Se você tentar chamar a função com o número errado de argumentos, receberá um erro:
Chamando a função my_function('Emil') com um argumento para nome, mas sem o argumento para idade, resultará em um erro TypeError:
my_function("Emil") # TypeError: my_function() faltando 1 argumento posicional obrigatório: 'idade'
Ou seja, a função my_function() espera 2 argumentos, mas você forneceu apenas 1.
'''

my_function("Emil", 25) # "Emil" e 25 são os argumentos
my_function("Tobias", 30) # "Tobias" e 30 são os argumentos
my_function("Linus", 35) # "Linus" e 35 são os argumentos
my_function("Alice", 40) # "Alice" e 40 são os argumentos

'''
Valores padrão de parâmetros, 
é quando você define um valor padrão para um parâmetro na definição da função.
'''
def my_function(nome, idade=0): # 'idade' tem um valor padrão de 0
  # imprime uma mensagem de saudação usando os parâmetros nome e idade
  print(f"Hello {nome}, você tem {idade} anos")

# Chamando a função de dois parâmetros, 
# um parâmetro com valor padrão (idade=0) 
# e o outro recendo um argumento quando a função é chamada (nome="Emil").
my_function("Emil") # "Emil" é o argumento, idade usa o valor padrão de 0

# será exibido: 
# Hello Emil, você tem 0 anos, 
# isso porque não foi passado um argumento para o parâmetro idade
# a função my_function() foi chamada e para ela foi passado apenas um argumento,
# então ela usou o valor padrão definido na criação da função.

# Chamando a função my_function e passando dois argumentos,
my_function("Tobias", 30) # "Tobias" e 30 são os argumentos