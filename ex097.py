# Faça um programa que tenha uma função chamada
# escreva(), que receba um texto qualquer como
# parâmetro e mostre uma mensagem com tamanho
# adaptável.
# Ex.: escreva('Olá, Mundo!)
# saída:
# ------------
# Olá, Mundo!
# ------------
def escreva(esc):
    print('~' * len(esc))
    print(esc)
    print('~' * len(esc))


escreva('   Thaís Torres    ')
escreva('   Curso de Python no Youtube    ')
escreva('   Cev    ')