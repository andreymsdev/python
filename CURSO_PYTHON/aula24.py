# Operadores in e not in
# Strings são iteráveis (significa que podemos navegar de item por item)
#  0 1 2 3 4 5
#  O t á v i o
# -6-5-4-3-2-1

nome = 'Otávio'
# print(nome[2]) # retorna o á
# print(nome[-2])
# print('á' in nome) #Se á estive dentro de nome = True senão False
# print('vio' in nome)
# print('z' in nome)
# print(10 * '-')

nome = input('Digite seu nome: ')
encontrar = input('Digite o que deseja encontrar: ')

# se encontrar estiver dentro de 'andrey' 
if encontrar in nome:
    print(f'{encontrar} está em {nome}') #está dentro
else:
    print(f'{encontrar} não está em {nome}') #não está

'''

EXERCICIOS 

variavel_a = 1 or 0
           #  retorna o primeiro valor verdadeiro // 0 é falso
variavel_b = 0 or 1
print(variavel_a, variavel_a)


numero = 10 # numero é igual a 10
 
if numero > 1: # se numero é > que 1, 2 e 3 
    if numero > 2:
        if numero > 3:
            print('Número maior que 3') # resposta
#senão V
        else:
            print('Número menor que 3')
    else:
        print('Número menor que 2')
else:
    print('Número menor que 1')

'''
