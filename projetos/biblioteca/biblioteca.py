import sqlite3

conn = sqlite3.connect('biblioteca.db')

cursor = conn.cursor()

cursor.execute('''
    CREATE TABLE IF NOT EXISTS usuario(id INTEGER PRIMARY KEY AUTOINCREMENT,
               nome TEXT NOT NULL,
               senha TEXT NOT NULL)''')

cursor.execute('''
    CREATE TABLE IF NOT EXISTS livros(id INTEGER PRIMARY KEY AUTOINCREMENT,
               nome TEXT NOT NULL,
               autor TEXT NOT NULL,
               paginas INTEGER NOT NULL,
               quantidade INTEGER NOT NULL)''')
cursor.execute('''
    CREATE TABLE IF NOT EXISTS emprestimo(id INTEGER PRIMARY KEY AUTOINCREMENT,
               id_usuario INTEGER NOT NULL,
               id_livro INTEGER NOT NULL)''')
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

if id_usuario is None:
    print('programa encerrado')
    exit()

def cadastrar_livro ():
                nome = input('qual é o nome do livro? ')
                autor = input('qual é o autor do livro? ')
                paginas  = input('quantas páginas tem o livro? ')
                quantidade = input('qual é a quantidade de livro? ')

                cursor.execute('''INSERT INTO livros(nome, autor, paginas, quantidade) VALUES (?, ?, ?, ?)''',(nome, autor, paginas, quantidade))
                conn.commit()

                print('livro cadastrado!')

def ver_todos_os_livros ():
     cursor.execute('''SELECT * FROM livros''')
     livros = cursor.fetchall()
     for livro in livros:
        print('ID', livro[0])
        print('NOME', livro[1])
        print('AUTOR', livro[2])
        print('PÁGINA', livro[3])
        print('QUANTIDADE', livro[4])

def emprestar_livro ():
    cursor.execute('''SELECT * FROM livros''')
    livros = cursor.fetchall()
    for livro in livros:
        print('ID', livro[0])
        print('nome', livro[1])
    id_livro = int(input('qual é o id do livro que você quer? '))
    cursor.execute('''SELECT quantidade FROM livros WHERE id = ?''', (id_livro,))
    resultado = cursor.fetchone()
    if resultado:
        quantidade = resultado[0]
        if quantidade > 0:
            print('pode emprestar')
            nova_quantidade = quantidade - 1 
            cursor.execute('''UPDATE livros
                      SET quantidade = ?
                       WHERE id = ?''', (nova_quantidade, id_livro))
            cursor.execute('''INSERT INTO emprestimo(id_usuario, id_livro) VALUES ( ?, ?)''', (id_usuario, id_livro))
            print('livro emprastado')
            conn.commit()
        else:
             print('livro insuficiente')
    else:
        print('não dá para emprestar')

def ver_meus_livros():
     cursor.execute('''SELECT livros.nome FROM emprestimo JOIN livros ON emprestimo.id_livro = livros.id WHERE emprestimo.id_usuario = ?''', (id_usuario,))
     livros = cursor.fetchall()
     for livro in livros:
          print(livro[0])

def devolver_meu_livros():
    ver_meus_livros()

    id_livro = int(input('qual é o id do livro que você quer devolver? '))

    cursor.execute('''SELECT * FROM emprestimo WHERE id_usuario = ? AND id_livro = ?''', (id_usuario, id_livro,))
    resultado = cursor.fetchone()

    if resultado:
         cursor.execute('''SELECT quantidade FROM livros WHERE id = ?''', (id_livro,))
         resultado = cursor.fetchone()
         quantidade = resultado[0]
         novo_valor = quantidade + 1 
         cursor.execute('''UPDATE livros SET quantidade = ? WHERE id = ?''', (novo_valor, id_livro))
         cursor.execute('''DELETE FROM emprestimo WHERE id_usuario = ? AND id_livro = ?''', (id_usuario, id_livro))
         print('livro devolvido')
         conn.commit()
    else:
         print('você não possui esse livro emprestado')
def menu():
    op = 0
    while op != 5:
        print('''          [ 1 ] livros
          [ 2 ] ver os meus livros
          [ 3 ] emprestar
          [ 4 ] devolver meus livros
          [ 5 ] sair''')
        
        op = int(input('qual é a sua opção? '))

        if op == 1:
            op_livro = 0
            while op_livro != 3:
                print('''              [ 1 ] cadastrar livro
              [ 2 ] ver todos os livros
              [ 3 ] voltar''')
                
                op_livro = int(input('qual é a sua opção? '))
            
                if op_livro == 1:
                    cadastrar_livro()
                elif op_livro == 2:
                     ver_todos_os_livros()
        elif op == 2:
             ver_meus_livros()
        elif op == 3:
             emprestar_livro()
        elif op == 4:
             devolver_meu_livros()
        elif op == 5:
             print('saindo...')
             break
menu()
conn.close()