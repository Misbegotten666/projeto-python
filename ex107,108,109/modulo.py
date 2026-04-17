def aumentar(preço,taxa,f=False):
    r=preço+(preço*taxa/100)
    return r if f is False else format(r)


def diminuir(preço,taxa,f=False):
    r=preço-(preço*taxa/100)
    return r if f is False else format(r)


def dobrar(preço,f=False):
    r=preço*2
    return r if f is False else format(r)


def metade(preço,f=False):
    r=preço/2
    return r if f is False else format(r)


def format(preço,moeda='R$'):
    return f'{moeda}{preço:.2f}'.replace('.',',')