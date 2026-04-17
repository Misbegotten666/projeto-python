from random import randint

from time import sleep

comp=randint(0, 5)

print('<><>'*10)

print('VOU "PENSAR" EM UM NÚMERO ENTRE 0 E 5.')

print('<><>'*10)

jgdr=int(input('Tenta a sorte kk\n'))

print('PROCESSANDO...')

sleep(2)

print('...')

sleep(2)

print('foi mal, brisei kk')

sleep(1)

if jgdr==comp:
    print('CARAI MENÓ TU É PIKA, FOI ISSO MEMO!')
else:
    print(f'KK TOMA LIXO KK GANHEI KK "PENSEI" NO: {comp}')
