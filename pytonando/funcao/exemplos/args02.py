# Exemplo:
# Usando *args para aceitar qualquer número de argumentos:
# criando uma função que aceita qualquer número de argumentos e imprime o tipo de args, o primeiro, segundo e terceiro argumento, e todos os argumentos.
def my_function(*args):
  print("\nTipo(args):", type(args))
  print("Primeiro argumento args[0]:", args[0])
  print("Segundo argumento args[1]:", args[1])
  print("Terceiro argumento args[2]:", args[2])
  print("Todos os argumentos args:", args)

print('''\ncriando uma função que aceita qualquer número de argumentos 
e imprime o tipo de args, o primeiro, segundo e terceiro argumento, 
e todos os argumentos,
*args é usado para enviar uma lista de argumentos para uma função.:
def my_function(*args): 
  print("Tipo(args):", type(args))
  print("Primeiro argumento args[0]:", args[0])
  print("Segundo argumento args[1]:", args[1])
  print("Terceiro argumento args[2]:", args[2])
  print("Todos os argumentos args:", args)''')

print('''\nChamando a função e passa quatro argumentos:
my_function("Emil", "Tobias", "Linus", "Pedro")''')


# Chamando a função e passa quatro argumentos
my_function("Emil", "Tobias", "Linus", "Pedro")