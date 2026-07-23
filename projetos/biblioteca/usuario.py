from database import conn, cursor

def cadastro():
    op = 0
    while True:
        print('''          [ 1 ] criar conta
          [ 2 ] entrar
          [ 3 ] sair''')
        op = int(input('qual é a sua opção? '))
        if op == 1:
            nome = str(input('qual é o seu nome? '))
            senha = str(input('qual é a sua senha? '))

            cursor.execute('''INSERT INTO usuario (nome, senha) VALUES (?, ?)''', (nome, senha))
            conn.commit()
            id_usuario = cursor.lastrowid
            return id_usuario, nome, senha
        elif op == 2:
            nome = str(input('qual é o nome da conta? '))
            senha = str(input('qual é a senha da conta? '))
            cursor.execute('''SELECT * FROM usuario WHERE nome = ? AND senha = ?''',
                            (nome, senha))
            conta = cursor.fetchone()

            if conta:
                print('login feito!')
                id_usuario = conta[0]
                nome = conta[1]
                senha = conta[2]
                return id_usuario, nome, senha
            else:
                print('conta invalida!')
        elif op == 3:
            print('saindo da biblioteca')
            return None, None, None
        
id_usuario, nome, senha = cadastro()