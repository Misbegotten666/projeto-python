from random import choice

nome1=input('Qual o 1° nome: ')
nome2=input('Qual o 2° nome: ')
nome3=input('Qual o 3° nome: ')
lista=[nome1,nome2,nome3]
sort=choice(lista)

print(f'O sortude foi: {sort}')