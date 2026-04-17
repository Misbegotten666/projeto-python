import pygame
pygame.init()
pygame.mixer.init()
pygame.mixer.music.load('sirene.mp3')

vel=float(input('Qual a velocidade do veículo?\n'))

if vel>80:
    pygame.mixer.music.play()
    multa=(vel-80)*7
    print('Vc foi multado! excedeu o limite de 80 km/h')
    print(f'o valor é de R${multa:.2f}')


print('Tenha um bom dia!')
while pygame.mixer.music.get_busy():
    pygame.time.Clock().tick(10)
   