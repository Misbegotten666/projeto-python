
a=float(input('\nQual a altura da parede?\n'))

l=float(input('\nQual a largura da parede?\n'))

area=a*l

tinta=(area/2)*1.15 #Cada litro pinta 2m², acrescido de 15%(como é recomendado)

print(f'\nSe a parede tem {a:.2f}m de altura e {l:.2f}m de largura, sua área é de {area:.2f}m².')

print(f'\nPara pinta-la, vc precisará de {tinta:.1f}l de tinta.')