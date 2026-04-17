import modulo

p=float(input('Digite o preço: R$'))
r=input('Deseja adcionar ou subtrair taxa? [s/n]\n').strip()
if r and r[0] in 'sS':
    while True:
        t=input('Aumentar ou Diminuir?\n').strip()
        if t and t[0] in 'Aa':
            q=int(input('Quanto deseja adcionar em %: '))
            print(f'Fica {modulo.aumentar(p,q,True)}')
            break
        elif t and t[0] in 'Dd':
            q=int(input('Quanto deseja diminuir em %: '))
            print(f'Fica {modulo.diminuir(p,q,True)}')
            break
        else:
            print('É um dos 2 paizão!!')
        

else:
    print('OK!')
print(f'O dobro seria {modulo.dobrar(p,True)}')
print(f'A metade seria {modulo.metade(p,True)}')