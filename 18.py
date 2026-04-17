from math import sin,cos,tan,radians

angulo=float(input('Digite o ângulo: '))

seno=sin(radians(angulo))

print(f'SENO: {seno:.2f}')

coss=cos(radians(angulo))

print(f'COSSENO: {coss:.2f}')

tang=tan(radians(angulo))

print(f'TANGENTE: {tang:.2f}')