lista=[]
while True:
    n=int(input('Digite um valor: '))
    if n not in lista:
        lista.append(n)
        print('valor adicionado!')
    else:
        print('Já tem mongol! Digita outro.')
    r=str(input('Quer continuar? [S/N]\n'))
    if r in 'Nn':
        break
lista.sort()
print(f'Valores adicionados são: {lista}')