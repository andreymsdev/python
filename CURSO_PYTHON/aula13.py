# Formatando Strings # f-string

peso = float(input('Digite seu peso(kg)? ')) #.replace(',', '.'))
altura = float(input('Digite sua altura(m)²:'))
imc = (peso / altura ** 2)  # Calculo de IMC

print(f'Olá! Seu IMC é {imc:.2f}') #:.2f (cada numero são casas decimais)

