def metade(n, form=False):
    if form == False:
        return n/2
    elif form == True:
        return moeda(n/2)

def dobro(n, form=False):
    if form == False:
        return n * 2
    elif form == True:
        return moeda(n * 2)

def aumentar(n, p, form=False):
    if form == False:
        return n + ((p/100) * n)
    elif form == True:
        return moeda(n + ((p/100) * n))

def diminuir(n, p, form=False):
    if form == False:
        return n - ((p/100) * n)
    elif form == True:
        return moeda(n - ((p/100) * n))

def moeda(x):
    x = f'R${x:.2f}'
    y = x.replace('.', ',')
    return y
