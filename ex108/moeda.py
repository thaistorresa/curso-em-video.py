def metade(n):
    return n/2

def dobro(n):
    return n * 2

def aumentar(n, p):
    return n + ((p/100) * n)

def diminuir(n, p):
    return n - ((p/100) * n)

def moeda(x):
    x = f'R${x:.2f}'
    y = x.replace('.', ',')
    return y
