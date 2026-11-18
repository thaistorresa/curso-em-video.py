# Faça um programa que mostre a tabuada de vários
# números, um de cada vez, para cada valor digitado
# pelo usuário. O programa será interrompido quando
# o número solicitado for negativo.
while True:
    n = int(input('Quer ver a tabuada de qual valor? '))
    print('-' * 50)
    if n == -n:
        break
    for c in range(1, 11):
            print(f'{n:2} x {c:2} = {n * c:2}')
    print('-' * 50)
print('PROGRAMA TABUADA ENCERRADO. Volte sempre!')