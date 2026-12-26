# Operadores Lógicos
# and (e) or (ou) not (não)
# and - Todas as condições precisam ser verdadeiras.
# se qualquer valor for considerado falso,
# a expressão inteira será avaliada naquele valor
# são considerados falsy
# 0 0.0 '' False
# Também existe o tipo none que é
# usado para representar um não valor.
'''
entrada = input('[E]ntrar [S]air ').upper() 
senha_digitada = input('Senha: ')

senha_permitida = '123456'
# Se entrada é igual a E e a senha digitada é igual a senha permitida

if entrada == 'E' or entrada == 'e' and senha_digitada == senha_permitida: 
# Permitir entrada
    print('Entrar')
# Senão Sair
else:
    print('Sair')
'''

# Avaliação de curto circurito (ele faz a checagem até a parte que precisa. Chegando ao False ele sabe o valor e para. 
# Economizando recursos;
    # Para aqui--
    #           V
senha = input('Senha: ') or 'Sem Senha'
print(True or False or 0 or 'abc' or True) # Vai retornar o valor verdadeiro primeiro #'abc'
print(senha)