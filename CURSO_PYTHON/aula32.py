"""
Faça um programa que peça ao usuário para digitar um número inteiro,
informe se este número é par ou ímpar. Caso o usuário não digite um número
inteiro, informe que não é um número inteiro.
"""

'''numero = input('Digite um número inteiro: ')

if numero.isdigit():
    numero_int = int(numero)
    if numero_int % 2 == 0:
        print(f'O número {numero_int} é par.')
    else:
        print(f'O número {numero_int} é ímpar.')
else:
    print('Você não digitou um número inteiro.')
'''

"""
Faça um programa que pergunte a hora ao usuário e, baseando-se no horário 
descrito, exiba a saudação apropriada. Ex. 
Bom dia 0-11, Boa tarde 12-17 e Boa noite 18-23.
"""

hora = int(input('Que horas são? '))

if 0 <= hora <= 11: # mesma coisa que: hora >= 0 and hora <= 11
    print('Bom dia')
elif 12 <= hora <= 17: # mesma coisa que: hora >= 12 and hora <= 17
    print('Boa tarde')
elif 18 <= hora <= 23: # mesma coisa que: hora >= 18 and hora <= 23
    print('Boa noite')
else:
    print('Digite novamente')

"""
Faça um programa que peça o primeiro nome do usuário. Se o nome tiver 4 letras ou 
menos escreva "Seu nome é curto"; se tiver entre 5 e 6 letras, escreva 
"Seu nome é normal"; maior que 6 escreva "Seu nome é muito grande". 
""" 

'''nome = input('Digite seu nome: ').lower()

if len(nome) >= 6:
    print(f'Olá {nome}! Seu nome é grande')
elif len(nome) <= 4:
    print(f'Olá {nome}! Seu nome é curto')
else:
    print('Digite novamente')
'''