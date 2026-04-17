pessoas=[]
dados=[]
lev=pes=0
while True:
    dados.append(str(input('Nome: ')))
    dados.append(float(input('Peso: ')))
    if len(pessoas)==0:
        lev=pes=dados[1]
    else:
        if dados[1]>pes:
            pes=dados[1]
        if dados[1]<lev:
            lev=dados[1]
    pessoas.append(dados[:])
    dados.clear()
    r=str(input('Quer continuar? [s/n]\n'))
    if r in 'Nn':
        break        
print(f'Ao todo foram {len(pessoas)} registros.')
print(f'O mais pesado é {pes}Kg.')
for p in pessoas:
    if p[1]==pes:
        print(f'{p[0]}')
print(f'O mais leve é {lev}Kg.')
for p in pessoas:
    if p[1]==lev:
        print(f'{p[0]}')