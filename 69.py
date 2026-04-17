tot18=toth=totm20=0
while True:
    idade=int(input('IDADE: '))
    sexo=' '
    while sexo not in 'MF':
        sexo=str(input('SEXO: ')).upper().strip()[0]
    if idade>=18:
        tot18+=1
    if sexo=='M':
        toth+=1
    if sexo=='F' and idade<20:
        totm20+=1
    resposta=' '
    while resposta not in 'SN':
        resposta=str(input('Gostaria de continuar?: ')).upper().strip()[0]
    if resposta=='N':
        break
print(f'Foram registradas {tot18} pessoas de maior.')
print(f'Foram {toth} homens cadastrados.')
print(f'{totm20} dessas mulheres tem menos de 20 anos.')