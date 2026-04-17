#Gerando um número real aleatório e o mostrando inteiro.

from random import uniform

from math import trunc

num=uniform(1,20)

print(f'Seu número gerado é: {num:.2f}')

print(f'A parte inteira dele é: {trunc(num)}')