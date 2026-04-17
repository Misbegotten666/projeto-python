def escreva(msgm):
    tam=len(msgm)+4
    print('-'*tam)
    print(f'{msgm:^{tam}}')
    print('-'*tam)


#Programa principal
escreva('Luana eu te amo')