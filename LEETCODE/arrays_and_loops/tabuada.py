# append() serve para adicionar 
# um único elemento ao final de uma lista 


# ==========================================
# Exercício 2: Tabuada do N
# ==========================================
# Objetivo: Retornar os 10 primeiros resultados da tabuada de um número N.

def tabuada(n): # n representa até onde queremos contar
    resultado = [] # array
    for x in range(1, 11): # para x in range 1, 11 (1 a 10)
        resultado.append(x * n) # resultado vezes n
    return resultado # retorna resultado

print(tabuada(10))

# aprox. 10 a 15 minutos