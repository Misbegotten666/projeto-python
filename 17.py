ca=float(input('Qual o valor do cateto adjacente?\n'))

co=float(input('Qual o valor do cateto oposto?\n'))

hi=(ca**2+co**2)**(1/2)

print(f'O valor da hipotenusa usando soma é: {hi:.2f}')

from math import hypot

hi2=hypot(ca,co)

print(f'\nO valor da hipotenusa usando o hypot(importando) é: {hi2:.2f}')