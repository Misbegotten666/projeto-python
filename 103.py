def ficha(jog='<Desconhecido>', gol=0):
    print(f'o Jogador {jog}, fez {gol} gol(s)')

n=input('Digite o Jogador: ')
g=input('Quantos gols ele fez: ')
if g.isnumeric():
    g=int(g)
else:
    g=0
if n.strip()=='':
    ficha(gol=g)
else:
    ficha(n,g)
