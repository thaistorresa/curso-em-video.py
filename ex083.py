# Crie um programa onde o usuário digite uma expressão
# qualquer que use parênteses. Seu aplicativo deverá
# analisar se a expressão passada está com os parênteses
# abertos e fechados na ordem correta.
lista = []
exp = str(input('Digite a expressão: '))
for e in exp:
    if e == '(':
        lista.append(e)
    elif e == ')':
        if '(' in lista:
            lista.pop()
        else:
            lista.append(e)
if len(lista) == 0:
    print('Sua expressão está certa!')
else:
    print('Sua expressão não está certa!')
