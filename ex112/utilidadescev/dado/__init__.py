def leiaDinheiro(msg):
    while True:
        var = input(msg) # ou var = input(msg).replace(',', '.')
        x = var.replace(',', '.')
        y = x.replace('.', '')
        if y.isnumeric() and x.count('.') <= 1:
                return float(x)
        else:
            print(f'\033[31mErro: "{var}" é um preço inválido!\033[m')

