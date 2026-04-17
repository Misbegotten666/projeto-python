def valorint(msg):
    while True:
        try:
            n=int(input(msg))
            return n
        except(ValueError,TypeError):
            print('\033[31mFORMATO NÃO ACEITO!\033[m')
            continue
        except(KeyboardInterrupt):
            print('\n\033[31mO ZÉ MANÉ TA METENDO O PÉ SEM DIGITAR NADA KK\033[m')
            return 'valor inexistente...'
def valorfloat(msg):
    while True:
        try:
            n=float(input(msg))
            return n
        except(ValueError,TypeError):
            print('\033[31mFORMATO NÃO ACEITO!\033[m')
            continue
        except(KeyboardInterrupt):
            print('\n\033[31mO ZÉ MANÉ TA METENDO O PÉ SEM DIGITAR NADA KK\033[m')
            return 'valor inexistente...'  

n1=valorint('DIGITE UM VALOR INTEIRO: ')
n2=valorfloat('DIGITE UM VALOR REAL: ')
print(f'INTEIRO: {n1}. REAL: {n2}')