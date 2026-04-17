from random import randint
v=0
print('Bora jogar impa, pa?\nVai rolar até vc perder pro PC kk, fechou? BORA LA!\n')
while True:
    jogado=int(input('Escolha quantos dedos jogará(de 1 a 10(OBÓVIO)): '))
    comp=randint(0,10)
    total=jogado+comp
    tipo=' '
    while tipo not in 'PI':
        tipo=str(input('Par[P] ou Ímpar[I]?\n')).upper().strip()[0]
        print(f'Vc jogou {jogado} dedos, e o computador {comp} dedos. {total} é',end=' ')
        print('PAR' if total%2==0 else 'ÍMPAR')
    if tipo=='P':
        if total%2==0:
            print('GANHOU!')
            v+=1
        else:
            print('PERDEU!')
            break
    elif tipo=='I':
        if total%2==1:
            print('GANHOU!')
            v+=1
        else:
            print('PERDEU!')
            break
    print('DE NOVO!\nDE NOVO!')
print(f'CABO O JOGO! Vc ganhou {v} vezes seguidas...')
