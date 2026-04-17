valores=[]
mai=men=0
for c in range(0,5):
    valores.append(input(f'O número da posição {c} é: '))
    if c==0:
        mai=men=valores[c]
    else:
        if valores[c]>mai:
            mai=valores[c]
        if valores[c]<men:
            men=valores[c]

print(f'Vc digitou estes valores, {valores}.')
print(f'O maior é: {mai}. Nas posições: ',end='')
for i,v in enumerate(valores):
    if c==mai:
        print(f'{i}. ',end='')

print(f'\nO menor é: {men}. Nas posições: ',end='')
for i,v in enumerate(valores):
    if v==men:
        print(f'{i}. ',end='')
