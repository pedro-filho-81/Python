# As funções podem retornar qualquer tipo de dado, 
# incluindo listas, tuplas, dicionários e muito mais.
def retorna_lista():
    # Retorna uma lista de números
    return [1, 2, 3, 4, 5]

print('''criando uma função que retorna uma lista:
def retorna_lista():
    # Retorna uma lista de números
    return [1, 2, 3, 4, 5]''')

# Chamando a função e armazenando o valor retornado em uma variável
print("\nChamando a função e armazenando o valor retornado em uma variável:")
lista = retorna_lista()

print("lista = retorna_lista() # Armazena a lista retornada pela função")

# Imprimindo o valor retornado
print(f"Imprime a lista: {lista}\n")

# Uma função que retorna uma tupla:
def retorna_tupla():
    # Retorna uma tupla com três valores
  return (10, 20, 30)

print('''criando uma função que retorna uma tupla:
def retorna_tupla():
    # Retorna uma tupla com três valores
  return (10, 20, 30)''')   

# Chamando a função e armazenando os valores retornados em variáveis
x, y, z = retorna_tupla ()
print("x, y, z = retorna_tupla() # Armazena os valores retornados pela função em variáveis")

# Imprimindo os valores retornados
print(f"Imprime os valores retornados:")
print(f"x: {x}")
print(f"y: {y}")
print(f"z: {z}")