def metade(n=0, form=False):
    if form == False:
        return n/2
    elif form == True:
        return moeda(n/2)

def dobro(n=0, form=False):
    if form == False:
        return n * 2
    elif form == True:
        return moeda(n * 2)

def aumentar(n=0, p=0, form=False):
    if form == False:
        return n + ((p/100) * n)
    elif form == True:
        return moeda(n + ((p/100) * n))

def diminuir(n=0, p=0, form=False):
    if form == False:
        return n - ((p/100) * n)
    elif form == True:
        return moeda(n - ((p/100) * n))

def moeda(x=0):
    x = f'R${x:.2f}'
    y = x.replace('.', ',')
    return y

def resumo(n=0, x=10, y=5):
    print('-' * 30)
    print(f'{'RESUMO DO VALOR':^30}')
    print('-' * 30)
    print(f'{'Preço analisado:':<20}{moeda(n):>10}')
    print(f'{'Dobro do preço:':<20}{str(dobro(n, True)):>10}')
    print(f'{'Metade do preço:':<20}{str(metade(n, True)):>10}')
    print(f'{x:<2}{'% de aumento:':<18}{str(aumentar(n, x,True)):>10}')
    print(f'{y:<2}{'% de redução:':<18}{str(diminuir(n, y, True)):>10}')
    print('-' * 30)