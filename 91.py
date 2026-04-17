from random import randint
from time import sleep
from operator import itemgetter
jogo={'Cleiton': randint(1,6),
      'Namaria': randint(1,6),
      'Cleide': randint(1,6),
      'Jeremias': randint(1,6),
      'Aristoteles': randint(1,6),
      'Persephone': randint(1,6)}
print(' ~~ Valores Sorteados ~~ ')
ranking=[]
for k,v in jogo.items():
    print(f' {k} tirou {v} no dado.')
    sleep(1)
print('~ '*25)
ranking=sorted(jogo.items(), key=itemgetter(1), reverse=True)
for i,v in enumerate(ranking):
    print(f'{i+1}º, ficou {v[0]} com seus fodendos {v[1]} no dado!')