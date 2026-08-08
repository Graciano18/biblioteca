print('==========Biblioteca==========')
print('1-Cadastrar')
print('2-Ver livros')
print('3-Emprestar livro')
print('4-Devolver livro')
print('5-Pesquizar livro')
print('6-Sair')
salvo=[]
def cadastrar_livro():
    titulo=str(input('Digite o titulo: '))
    Autor=str(input('Digite o nome do Autor: '))
    Ano=int(input("Digite o Ano: "))
    salvo.append(titulo,Autor,Ano)

def Ver_livros():
    pass

while True:
    op=int(input('Escolhe a fução: '))
    if op == 1:
        cadastrar_livro()
        print(salvo)
    elif op == 2:
        pass

