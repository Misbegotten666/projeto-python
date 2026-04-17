resposta='S'
soma=quantidade=media=maior=menor=0
while resposta in 'Ss':
    numero=int(input('Digite um número: '))
    soma+=numero
    quantidade+=1
    resposta=input('Quer continuar? [S/N]: ').upper().strip()[0]
    if quantidade==1:
        maior=menor=numero
    else:
        if numero>maior:
            maior=numero
        if numero<menor:
            menor=numero
media=soma/quantidade
print(f'Os {quantidade} números digitados possuem a média de: {media:.1f}')
print(f'O maior número digitado foi: {maior}. E o menor foi: {menor}')