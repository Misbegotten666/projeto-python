def area(larg,comp):
    are=larg*comp
    print(f'Um terreno de {larg} x {comp}, tem a área = {are:.2f}m².')

#Programa principal
print('Calculando Área.')
print('-'*20)
l=float(input('Digite a largura em metros: '))
c=float(input('Digite o comprimento em metros: '))
area(l,c)