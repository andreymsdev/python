'''
Interpolação básica de strings (.format = f basicamente é isso)
s - string
d e i - int
f - float
x e X - Hexadecimal (ABCDEF0123456789) numero formados de A-F-0-9
'''

nome = 'Luiz'
preco = 1000.95897643
variavel = '%s, o preço total foi R$%.2f ' % (nome, preco)
print(variavel)
print('O hexadecimal de %d é %x' % (1500, 1500))


'''
nome = 'Andrey'
sobrenome = 'Moraes'
variavel = '%s de %s' % (nome, sobrenome)
print(variavel)
'''