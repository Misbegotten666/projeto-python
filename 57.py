
sexo=str(input('Digite seu sexo [F/M]: ')).upper().strip()[0]
while sexo not in 'FM':
    sexo=str(input('Sexo Invalido! Digite novamente, por gentileza: ')).upper().strip()[0]

print(f'Sexo {sexo} registrado com sucesso.')        