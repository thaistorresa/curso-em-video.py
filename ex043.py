# Desenvolva uma lógica que leia o peso e a altura de uma pessoa, calcule seu IMC e mostre seu status de acordo com a tabela abaixo:
# - abaixo de 18.5: abaixo do peso
# - entre 18.5 e 25: peso ideal
# - 25 até 30: sobrepeso
# - 30 até 40: obesidade
# - acima de 40: obesidade mórbida
peso = float(input('Qual o seu peso (kg)? '))
altura = float(input('Qual a sua altura (m)? '))
imc = peso / (altura * altura)
print('Seu IMC é {:.1f}, sendo assim classificado como:'.format(imc))
if imc < 18.5:
    print('\033[31mABAIXO DO PESO\033[m')
elif imc < 25:
    print('\033[32mPESSO IDEAL\033[m')
elif imc < 30:
    print('\033[33mSOBREPESO\033[m')
elif imc < 40:
    print('\033[31mOBESIDADE\033[m')
elif imc >= 40:
    print('\033[31mOBESIDADE MÓRBIDA\033[m')