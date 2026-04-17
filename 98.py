from time import sleep

def contador(i,f,p):
    
    print('-'*30)
    print(f'contando de {i} a {f}, de {p} em {p}...')
    sleep(0.7)

    if i<f:
        cont=i
        while cont<=f:
            print(f'{cont} ', end='')
            sleep(0.3)
            cont+=p
        print('\nFIM!')

    else: 
        cont=i
        while cont>=f:
            print(f'{cont} ', end='')
            sleep(0.3)
            cont-=p
        print('\nFIM!')


#Programa principal
contador(1,10,1)
contador(10,0,2)
print('-'*30)
print('Agora faça sua propria contagem!!')
inicio=int(input('Digite o Inicio: '))
fim=int(input('Digite o Fim: '))
passo=int(input('Agora os Passos que contaremos: '))
contador(inicio,fim,passo)