def fatorial(n, show=False):
    """Calculo de fatorial...
parametro n: Número a ser calculado o Fatorial.
parametro show: (Opicional) Mostra os números calculados.
return: Retorna o valor Fatorial de n."""


    f=1
    for c in range (n,0,-1):
        if show:
            print(f'{c}', end='')
            if c>1:
                print(' x ', end='')
            else:
                print(' = ', end='')
        f*=c
    return f

print(help(fatorial))