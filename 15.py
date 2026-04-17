#Aluguel de carro

km=float(input('Quantos Km rodados: '))

dias=int(input('Quantos dias alugado: '))

conta=(60*dias)+(0.15*km)

print(f'O valor total é de: R${conta:.2f}')
