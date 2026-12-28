# Faça um programa que tenha uma função notas() que
# pode receber várias notas de alunos e vai retornar
# um dicionário com as seguintes informações:
# - quantidade de notas;
# - a maior nota;
# - a menor nota;
# - a média da turma;
# - a situação (opcional).
# Adicione também as docstrings da função.
def notas(* av, sit=False):
    '''
    -> Função para analisar notas e situações de vários alunos
    :param av: uma ou mais notas dos alunos (aceita várias)
    :param sit: valor opcional, indicando se deve ou não adicionar a situação
    :return: dicionário com várias informações sobre a situação da turma.
    '''
    dic = {}
    dic['total'] = len(av)
    dic['maior'] = max(av)
    dic['menor'] = min(av)
    dic['média'] = (sum(av))/len(av)
    if sit == True:
        if dic['média'] >= 7:
            dic['situação'] = 'BOA'
        elif 6.9 > dic['média'] > 5.5:
            dic['situação'] = 'RAZOÁVEL'
        else:
            dic['situação'] = 'RUIM'
    return dic


# Programa Principal
resp = notas(5.5, 9.5, 10, 6.5, sit=True)
print(resp)