# ==========================================
# Exercício 1: Números Pares até N
# ==========================================
# Objetivo: Retornar uma lista contendo todos os números pares de 2 até N (inclusive).d

def pares_ate_n(n): # n representa até onde queremos contar.
    resultado = [] # criar uma lista vazia, onde guardaremos cada número encontrado
    for x in range(2, n + 2, 2): # primeiro numero 2 (par), n + 1 como o range do python ignora o ultimo valor somamos + 1
        # para garantir que se o proprio n não for par, ele também entre na contagem
        resultado.append(x) # pega o valor atual de x e coloca dentro da lista resultado
    return resultado # retorna resultado

print(pares_ate_n(10)) # print basicamente 


# aprox. 15 a 20 minutos 