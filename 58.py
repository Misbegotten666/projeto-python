from random import randint

computer=randint(1,10)

num=int(input('''Boa gafanhoto!
Me pergunto se um mero mortal como você seria capaz de acertar 
o número que este super robô pensa...
E em quantas tentativas Muhahaha!
    Tente adivinhar o número em que pensei: '''))

tentativas=1

while num != computer:
    if num < computer:
        num=int(input('Mais... Tente novamente: '))
    if num > computer:
        num=int(input('Menos... Tente novamente: '))
    tentativas+=1

print(f'PARABÉNS! Pensei nele memo {computer}')

print(f'E vc só precisou de {tentativas} tentativas kkk')