from database import conn, cursor

def cadastrar_livto():
    nome = input('qual é o nome do livro? ')
    autor = input('qual é o autor do livro? ')
    paginas  = input('quantas páginas tem o livro? ')
    quantidade = input('qual é a quantidade de livro? ')

    cursor.execute('''INSERT INTO livros(nome, autor, paginas, quantidade) VALUES (?, ?, ?, ?)''',(nome, autor, paginas, quantidade))
    conn.commit()

    print('livro cadastrado!')

def ver_todos_os_livros():
     cursor.execute('''SELECT * FROM livros''')
     livros = cursor.fetchall()
     for livro in livros:
        print('ID', livro[0])
        print('NOME', livro[1])
        print('AUTOR', livro[2])
        print('PÁGINA', livro[3])
        print('QUANTIDADE', livro[4])