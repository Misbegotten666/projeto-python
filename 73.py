times=('Corinthians','Palmeiras','Santos','Gremio',
       'Cruzeiro','Flamengo','Vasco','Chapecoense',
       'Atletico-MG','Botafogo','Atletico-PR','Bahia',
       'Sao Paulo','Fluminense','Sport Recife',
       'EC Vitoria','Coritiba','Avai','Ponte Preta',
       'Atletico-GO')

print(f'Lista de times do Brasileirão 20??:\n{times}')

print(f'\nOs 5 primeiros times são:\n{times[0:5]}')

print(f'\nOs 4 últimos times são:\n{times[-4:]}')

print(f'\nTimes em ordem alfabética:\n{sorted(times)}')

print(f'\nO Chapeco ta na {times.index("Chapecoense")+1}ª posição.')