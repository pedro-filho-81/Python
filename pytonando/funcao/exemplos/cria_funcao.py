'''
Criando uma Função
Em Python, uma função é definida usando a palavra-chave DEF, 
seguida de um nome de função e parênteses:
'''

# Exemplo de uma função simples que imprime uma mensagem:
def minha_funcao():
    # O corpo da função contém o código que será executado 
    # quando a função for chamada.
    print("Olá, esta é a minha função!")    

minha_funcao()  # Chamando a função para executá-la
print("Esta linha será executada após a função ser chamada.\n")

# Pode-se chamar a mesma função várias vezes:
minha_funcao()
minha_funcao()  
minha_funcao()

# Com as funções, pode-se escrever o código uma vez e o reutilizar
# Isso é útil para evitar a repetição de código 
# e tornar o programa mais organizado e fácil de manter.
# com funções, pode-se passar informações para dentro delas usando parâmetros.
def fahrenheit_para_celsius(fahrenheit):
#  O parâmetro 'fahrenheit' é uma variável que recebe o valor passado para a função.
# return é usado para enviar o resultado de volta para quem chamou a função.
  return (fahrenheit - 32) * 5 / 9


# Chamando a função com diferentes valores de entrada 
# 77, 95 e 50 são os valores de entrada (argumentos) 
# passados para a função.
print(f'\n77 graus Fahrenheit equivalem a {fahrenheit_para_celsius(77):.2f} graus Celsius.')
print(f'95 graus Fahrenheit equivalem a {fahrenheit_para_celsius(95):.2f} graus Celsius.')
print(f'50 graus Fahrenheit equivalem a {fahrenheit_para_celsius(50):.2f} graus Celsius.')
