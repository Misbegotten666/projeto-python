print('Pare quando quiser basta digitar 999!\n')
cont=soma=0
while True:
    n=int(input('DIGITE UM NÚMERO: '))
    if n==999:
        break
    cont+=1
    soma+=n
print(f'Vc digitou {cont} números e sua soma é {soma}.')