# Crie um programa que tenha a função leiaInt(), que
# vai funcionar de forma semelhante à função input()
# do Python, só que fazendo a validação para aceitar
# apenas um valor numérico.
# ex.: n = leiaInt('Digite um número: ')
def leiaInt(digite):
    print('-' * 30)
    while True:
        num = str(input(digite))
        if num.isnumeric() == True:
            num = int(num)
            return num
        else:
            print(f'\033[31mERRO! Digite um número inteiro válido.\33[m')

# Programa Principal
n = leiaInt('Digite um número: ')
print(f'Você acabou de digitar o número {n}')