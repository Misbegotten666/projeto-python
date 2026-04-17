lista=list()
while True:
    lista.append(int(input('Dgitie um valor: ')))
    r=str(input('Quer continuar?[s/n] '))
    if r in 'Nn':
        break
print(f'Existem {len(lista)} elementos.')
lista.sort(reverse=True)
print(f'Os números em ordem decrescente: {lista}')
if 5 in lista:
    print('Temos o cincão sim!!')
else:
    print('Nun tem cinco, né? kk')