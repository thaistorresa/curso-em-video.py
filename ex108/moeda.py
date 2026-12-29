def metade(n = 0):
    return n/2

def dobro(n = 0):
    return n * 2

def aumentar(n = 0, p = 0):
    return n + ((p/100) * n)

def diminuir(n = 0, p = 0):
    return n - ((p/100) * n)

def moeda(x = 0, moeda = 'R$'):
    x = f'{moeda}{x:.2f}'
    y = x.replace('.', ',')
    return y
