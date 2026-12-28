# Crie um programa que tenha uma função chamada voto()
# que vai receber como parâmetro o ano de nascimento
# de uma pessoa, retornando um valor literal indicando
# se uma pessoa tem voto NEGADO, OPCIONAL ou
# OBRIGATÓRIO nas eleições.
def voto(nasc):
    from datetime import date
    idade = date.today().year - nasc
    if 65 > idade >= 18:
        return f'Com {idade} anos: VOTO OBRIGATÓRIO.'
    elif idade >= 65 or idade in (16, 17):
        return f'Com {idade} anos: VOTO OPCIONAL.'
    else:
        return f'Com {idade} anos: NÃO VOTA.'


# Programa Principal
print('-' * 30)
ano = int(input('Em que ano você nasceu? '))
print(voto(ano))