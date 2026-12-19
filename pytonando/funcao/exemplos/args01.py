'''
*args e **kwargs
Por padrão, uma função deve ser chamada com o número correto de argumentos.

No entanto, às vezes você pode não saber quantos argumentos isso será aplicado à sua função.

*args e **kwargs permitem que funções aceitem um número desconhecido de argumentos.
'''

# Exemplo: 
# Usando *args para aceitar qualquer número de argumentos:
# *args é usado para enviar uma lista de argumentos para uma função.
def my_function(*args):
#   Imprime o nome do filho mais novo
  print("O filho mais novo é " + args[2])

print('''criando uma função que aceita qualquer número de argumentos:
*args é usado para enviar uma lista de argumentos para uma função.
def my_function(*args):
    # Imprime o nome do filho mais novo
    args[2] indica o terceiro elemento de uma (lista, tupla, dicionário, etc)
    print("O filho mais novo é " + args[2])''')

print('''\nChamando a função criando uma tupla com varios (elementos) argumentos:
my_function("Emil", "Tobias", "Linus", "Pedro")''')

print("\nImprime o nome do filho mais novo (Linus),\nque é o terceiro argumento indicado pelo índice 2 em args[2]:")

# Chamando a função com três argumentos
# E imprime o nome do filho mais novo (Linus), 
# que é o terceiro argumento
# indicado pelo índice 2 em args [2]
my_function("Emil", "Tobias", "Linus", "Pedro")

