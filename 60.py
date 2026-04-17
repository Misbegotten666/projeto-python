#Calculo fatorial

'''from math import factorial
n=int(input('Digite o número que calculeramos o Fatorial: '))
f=factorial(n)
print(f'O Fatorial de {n} é {f}')'''

n=int(input('Digite o número que calculeramos o Fatorial: '))
c=n
f=1
print(f'{n}! = ', end='')
while c>0:
    print(f'{c}', end='')
    print('x' if c>1 else '=', end='')
    f*=c
    c-=1
print(f'{f}')