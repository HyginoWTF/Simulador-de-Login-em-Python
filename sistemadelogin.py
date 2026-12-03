usuario_correto = 'Hygino'
senha_correta = 123
tentativa = 0

while True:
    usuario = input('Digite o nome do usuario: ')
    senha = int(input('Digite a senha do usuario: '))

    tentativa += 1

    if senha_correta == senha and usuario_correto == usuario:
        print('Acesso permitido')
        print(f'Tentativas: {tentativa}')
        break
    else:
        print('Acesso negado')

