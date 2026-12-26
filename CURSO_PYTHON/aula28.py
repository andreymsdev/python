'''

Fatiamento de Strings
012345678
-987654321
Fatiamento [i:f:p] [::]
Obs.: a função len retorna a qtd de caracteres da str
'''

# LEN CONTAGEM DE CARACTERES
# FATIAMENTO DE STRINGS
'''
variavel = 'Olá Mundo!!'
print(variavel[-5])
print(len(variavel[4:])) # Oculto o inicio 'Olá' e o Código entender q é para ir até o fim
print(len(variavel[-4:])) 
print(variavel[:5])
print(variavel[-1:-10:-2]) # Inverte a string

Peça ao usuário para digitar sua idade
Se nome e idade forem digitados:
    Exiba:
        Seu nome é {nome}
        Seu nome invertido é {nome invertido}
        Seu nome contém (ou não) espaços
        Seu nome tem {n} letras
        A primeira letra do seu nome é {letra}
        A última letra do seu nome é {letra}
Se nada for digitado em nome ou idade: 
    exiba "Desculpe, você deixou campos vazios."


Fatiamento [i:f:p] [::]
nome = input('Digite seu nome: ')
print(f'{nome}')
'''

nome = input('Digite seu nome: ')
idade = input('Digite sua idade: ')

print(f'Seu nome é {nome}')
print(f'Seu nome invertido é {nome[::-1]}')
print(f'seu nome tem {len(nome)} letras')
print((f'A ultima letra do seu nome é {nome[-1]}'))

if not nome or not idade:
    print('Erro! Nome e Idade não foram digitados. Tente Novamente.\n')
