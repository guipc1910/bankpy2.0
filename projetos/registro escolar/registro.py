def cadastro ():
    cargo = 0
    while cargo != 3:
        print('''   [ 1 ] aluno
    [ 2 ] professor
    [ 3 ] sair''')
        cargo = int(input('qual é o seu cargo na escola? '))
        if cargo == 1:
            print('você é um aluno')
        elif cargo == 2:
            print('você é um professor')
        else:
            print('saindo...')

cadastro()

