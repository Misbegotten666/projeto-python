#Soma dos multiplos de 3 imparess que estão entre 1 e 500
soma=0
cont=0
for contagem in range (1,501,2):
    if contagem %3==0:
        soma+=contagem
        cont+=1
print(f'A soma dos {cont} números múltiplos de 3 é {soma}')
