# Crie uma tupla preenchida com os 20 primeiros
# colocados da Tabela do Campeonato Brasileiro de
# Futebol, na ordem de colocação. Depois mostre:
# a) apenas os 5 primeiros colocados;
# b) os últimos 4 colocados da tabela;
# c) uma lista com os times em ordem alfabética;
# d) em que posição na tabela está o time da Chapecoense.
TCB = ('Corinthians', 'Palmeiras', 'Santos', 'Grêmio',
       'Cruzeiro', 'Flamengo', 'Vasco', 'Chapecoense',
       'Atlético', 'Botafogo', 'Atlético-PR', 'Bahia',
       'São Paulo', 'Fluminense', 'Sport Recife',
       'EC Vitória', 'Coritiba', 'Avaí', 'Ponte Preta',
       'Atlético-GO')
print('-=' * 30)
print(f'Lista de times do Brasileirão: {TCB}')
print('-=' * 30)
print(f'Os 5 primeiros são {TCB[:5]}')
print('-=' * 30)
print(f'Os 4 últimos são {TCB[16:]}')
print('-=' * 30)
print(f'Times em ordem alfabética: {sorted(TCB)}')
print('-=' * 30)
print(f'O Chapecoense está na {TCB.index('Chapecoense') + 1}ª posição')