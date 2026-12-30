# Reescreva a função leiaInt() que fizemos no desafio
# 104, incluindo agora a possibilidade da digitação
# de um número inválido. Aproveite e crie também uma
# função leiaFloat() com a mesma funcionalidade.
def leiaInt(digite):
    print('-' * 30)
    while True:
        try:
            num = int(input(digite))
        except KeyboardInterrupt:
            print('\033[31mUsuário preferiu não digitar esse número.\033[m')
            return 0
        except (ValueError, TypeError):
            (print(f'\033[31mERRO! Digite um número inteiro válido.\33[m'))
            continue
        else:
            return num


def leiaFloat(digite):
    while True:
        try:
            num = float(input(digite))
        except KeyboardInterrupt:
            print('\033[31mUsuário preferiu não digitar esse número.\033[m')
            return 0.0
        except (ValueError, TypeError):
            print(f'\033[31mERRO! Digite um número real válido.\33[m')
        else:
            return num

# Programa Principal
n = leiaInt('Digite um número Inteiro: ')
num = leiaFloat('Digite um número Real: ')
print(f'Você acabou de digitar o número inteiro {n} e o número real {num}')
