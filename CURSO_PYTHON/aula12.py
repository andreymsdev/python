# indice de massa corporal (IMC)
# imc = peso(kg) / altura (m)²

peso = float(input('Digite seu peso(kg)? ')) #.replace(',', '.'))
altura = float(input('Digite sua altura(m)²:'))
imc = (peso / altura ** 2)  # Calculo de IMC

print(f'Olá! Seu IMC é {imc:.2f}')


