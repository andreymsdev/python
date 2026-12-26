# Execicio utilizar condições para saber qual é o valor mais alto 1 ou 2;

primeiro_valor = int(input('Digite um valor: '))
segundo_valor = int(input('DIgite um valor: '))

if primeiro_valor > segundo_valor:
    print(f'O primeiro valor "{primeiro_valor}" é maior que o segundo valor "{segundo_valor}".')

elif segundo_valor > primeiro_valor:
    print(f'O segundo valor "{segundo_valor}" é maior que o primeiro valor "{primeiro_valor}".')

elif primeiro_valor == segundo_valor:
    print(f'O primeiro valor "{primeiro_valor}" e o segundo valor "{segundo_valor}" são iguais.')

else: 
    print('Algo deu errado. Digite novamente um valor')