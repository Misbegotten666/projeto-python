casa=float(input('Qual valor da casa: R$'))
salário=float(input('Qual o salário: R$'))
anos=int(input('Em quantos anos pretende pagar: '))
prestação=casa/(anos*12)
print(f'Para pagar essa casa precisa de R${prestação:.2f} por mês')
if prestação<salário*0.3:
    print('APROVADO, vc com certeza segura essa barra!')
else:
    print('NEGADO, vc não possui fundos!')