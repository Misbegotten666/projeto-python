num=int(input('Digite um número:'))
while True:
    print('Agora escolha uma das opções de conversão:\n[1]BINÁRIO\n[2]OCTAL\n[3]HEXADECIMAL')
    opção=int(input('Sua opção:'))
    if opção==1:
        print(f'O número em Binário é {bin(num)[2:]}')
        break
    elif opção==2:
        print(f'O número em Octal é {oct(num)[2:]}')
        break
    elif opção==3:
        print(f'O número em Hexadecimal é {hex(num)[2:]}')
        break
    else:
        print('Para de ser doente e escolhe um dos três, ca ra lio!')