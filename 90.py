aluno=dict()
aluno['nome']=str(input('Nome do aluno: '))
aluno['média']=float(input(f'A média de {aluno["nome"]} foi: '))
if aluno['média']>=7:
    aluno['situação']='aprovado'
elif 5<=aluno['média']<7:
    aluno['situação']='recuperação'
else:
    aluno['situação']='reprovado'
print('~~'*25)
for k,v in aluno.items():
    print(f'- {k} é ingual a, {v}...')
