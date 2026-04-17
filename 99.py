from time import sleep

def maior(*numero):
    contador=mai=0
    print('-'*35)
    print(f'Analisando valores passados...')
    sleep(1.5)
    print('pi pii piii....')
    sleep(2)
    for valor in numero:
        print(f'{valor} ',end='')
        if contador==0:
            mai=valor
        else:
            if valor>mai:
                mai=valor        
        contador+=1
    sleep(0.5)
    print(f'\nForam informados {contador}, números...')
    sleep(0.5)

    print(f'E o maior número é {mai}')

#Programa principal
maior(5,6,7,8)
