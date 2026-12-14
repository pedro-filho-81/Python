'''
Usar um módulo
Agora podemos usar o módulo que acabamos de criar, 
utilizando a seguinte instrução: (import nome_do_modulo)
'''

import mymodule

print("\nUsando o módulo mymodule:")
print('Primeiro, importamos o módulo mymodule.')
print("Segundo, chamamos a função saudacoes usando o módulo mymodule:")
print("Exemplo:mymodule.saudacoes e passamos o argumento 'João':")
print("Ao executar o código, teremos a saída:")
print("Olá, João! Bem-vindo ao meu módulo.\n")

mymodule.saudacoes("João")

'''
Nota: Ao usar uma função de um módulo, use a sintaxe: ]
nome_do_módulo.nome_da_função .
'''