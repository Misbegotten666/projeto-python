import pygame
from random import randint
from time import sleep

pygame.init()
pygame.mixer.init()

som1=pygame.mixer.Sound('acertou.wav')

som2=pygame.mixer.Sound('erou.wav')

lista=('PEDRA','PAPEL','TESOURA')

computador=randint(0,2)

print('''SUAS OPÇÕES SÃO:
[0]PEDRA
[1]PAPEL
[2]TESOURA''')

jogador=int(input('\nQual sua jogada?\n'))

print('\nJO')
sleep(0.5)
print('\nKEN')
sleep(0.5)
print('\nPO!')
print(f'''\nMÁQUINA jogou: {lista[computador]}
VOCÊ jogou: {lista[jogador]}\n''')



if computador==0: #ele jogando pedra
    if jogador==0:
        print('EMPATARO!')
    elif jogador==1:
        som1.play()
        print('YOU WINS!')
        sleep(4)
    elif jogador==2:
        som2.play()
        print('PERDEU PRA UMA MÁQUINA! KKKKKKKKKKKKKKKKKKKKK')
        sleep(4)
elif computador==1: #ele jogando papel
    if jogador==0:
        som2.play()
        print('PERDEU PRA UMA MÁQUINA! KKKKKKKKKKKKKKKKKKKKK')
        sleep(4)
    elif jogador==1:
        print('EMPATARO!')
    elif jogador==2:
        som1.play()
        print('YOU WINS!')
        sleep(4)
elif computador==2: #ele jogando tesoura
    if jogador==0:
        som1.play()
        print('YOU WINS!')
        sleep(4)
    elif jogador==1:
        som2.play()
        print('PERDEU PRA MÁQUINA! KKKKKKKKKKKKKKKKKKKKK')
        sleep(4)
    elif jogador==2:
        print('EMPATARO!')


    

    