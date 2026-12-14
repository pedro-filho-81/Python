'''
Do ponto de vista de uma função:

Um PARÂMETRO é a variável listada dentro dos 
parênteses na definição da função.

Um ARGUMENTO é o valor real que é enviado à função 
quando ela é chamada
'''

# Exemplo de função com parâmetro.:
print("Exemplo de função com parâmetros.")
def my_function(nome): # (nome) é o parâmetro
# imprime uma mensagem de saudação usando o parâmetro nome
  print(f"Hello {nome}, você é bem-vindo(a)!  ")

print('''def my_function(nome, idade): # (nome e idade) são os parâmetros
# imprime uma mensagem de saudação usando os parâmetros nome e idade
  print(f"Hello {nome}, você tem {idade} anos")''')

# Chamando a função com um argumento
# Um ARGUMENTO é o valor real que é enviado à função quando ela é chamada
print("Chamando a função com um argumento:")
print("my_function('Emil', 25) # 'Emil' e 25 são os argumentos")

my_function("Emil", 25) # "Emil" e 25 são os argumentos
my_function("Tobias", 30) # "Tobias" e 30 são os argumentos
my_function("Linus", 35) # "Linus" e 35 são os argumentos
my_function("Alice", 40) # "Alice" e 40 são os argumentos 
