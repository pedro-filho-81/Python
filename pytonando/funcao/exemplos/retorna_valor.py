'''
Valores de retorno
As funções podem retornar valores usando a instrução:
return
'''
# Exemplo de função que retorna um valor
# x e y são parâmetros da função
def minha_funcao(x, y):
#   Retorna a soma de x e y
  return x + y

print("Exemplo de função que retorna um valor:")
print('''def minha_funcao(x, y):
    # Retorna a soma de x e y
    return x + y''')

# Chamando a função e armazenando o valor retornado em uma variável
resultado = minha_funcao(5, 3)
print("\nChamando a função e armazenando o valor retornado em uma variável:")
print("resultado = minha_funcao(5, 3) # 5 e 3 são os argumentos")

# Imprimindo o valor retornado
print(f"\nExibe o valor retornado:\nresultado: {resultado}" )

