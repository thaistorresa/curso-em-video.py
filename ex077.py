# Crie um programa que tenha uma tupla com várias
# palavras (não usar acentos). Depois disso, você
# deve mostrar para cada palavra, quais são as suas
# vogais.
palavras = ('aprender', 'programar', 'linguagem', 'pyhton'
            'curso', 'gratis', 'estudar', 'praticar',
            'trabalhar', 'mercado', 'programador', 'futuro')
a = e = i = o = u = 0
for c in palavras:
    var = c.split()

    if c in 'a':
        a = c.index('a')
    if c in 'e':
        e = c.index('e')
    if c in 'i':
        i = c.index('i')
    if c in 'o':
        o = c.index('o')
    if c in 'u':
        u = c.index('u')
    vogal = (a, e, i, o, u)
    print(f'Na palavra {c.upper()} temos {vogal.}')