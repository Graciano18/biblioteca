import json
import os
print('========== Biblioteca ==========')
print('1-Cadastrar')
print('2-Ver livros')
print('3-Emprestar livro')
print('4-Pesquizar livro')
print('5-Sair')
def cadastrar_livro():
    if os.path.exists("livros.json"):
        with open("livros.json","r") as arquivo:
            try:
                livros=json.load(arquivo)
            except:
                livros=[]    
    else:
        livros=[]
    id = len(livros)+1        

    titulo=str(input('Qual é o titulo do livro: '))
    autor=str(input('Quem é o autor: '))
    ano=str(input('qual é o ano: '))    
    livro={
        "ID":id,
        "Titulo":titulo,
        "Autor":autor,
        "Ano":ano,
        "Status":"Disponivel",
    }
    livros.append(livro)

    with open('livros.json','w') as arquivo:
        json.dump(livros,arquivo,indent=4)                                    
    print('==== Dados do livro salvos com sucesso ====')
def Ver_livros():
    with open('livros.json','r') as arquivo:
        ver_livro=json.load(arquivo)
        print(ver_livro)
def pesquizar():
    pesquiza=input("Que livro quer encontrar: ").upper()
    with open ("livros.json","r") as arquivo:
        ler=json.load(arquivo)
    encontrado = False
    
    for livro in ler:
        if pesquiza in livro["Titulo"].upper():
            print("ID=",livro["ID"])
            print("Titulo=",livro["Titulo"])
            print("Autor=",livro["Autor"])
            print("Ano=",livro["Ano"])
            encontrado=True
def emprestar_ou_devolver_livro():
    print("Digite [1] para emprestar livro")
    print("Digite [2] para devolver devolver")
    
    Accao_emprestar_ou_devolver=int(input("Digite uma das opções: "))
    Accao_IDS=int(input('Digite o ID do livro: '))

    
    with open("livros.json","r") as arquivo:
        ler=json.load(arquivo)
    encontrado=False

    for livro in ler:
        if livro["ID"] == Accao_IDS:
            encontrado=True
            if Accao_emprestar_ou_devolver == 1:
                if livro["Status"] == "Disponivel":
                    livro["Status"] = "Emprestado"
                    print("Livro emprestado com sucesso")
                    print('Titulo:',livro["Titulo"])
                    print("Status:",livro["Status"])
                else:
                    print("Este livro já está emprestado")
                    print('Titulo:',livro["Titulo"])
                    print("Status:",livro["Status"])

            elif Accao_emprestar_ou_devolver == 2:
                if livro["Status"] == "Emprestado":
                    livro["Status"] = "Disponivel"
                    print("O livro foi devolvido com sucesso")
                    print('Titulo:',livro["Titulo"])
                    print("Status:",livro["Status"])


                else:
                    print("O livro já está disponiel")
                    print('Titulo:',livro["Titulo"])
                    print("Status:",livro["Status"])
                    break
    with open("livros.json","w") as arquivo:

            
        json.dump(ler,arquivo,indent=4)
        if not encontrado :
            print('Livro não encontrado')

def Sair_do_programa():
    exit()


while True :
    op=int(input('Qual opção escolhes: '))
    if op == 1:
        cadastrar_livro()
    elif op == 2:
        Ver_livros()
    elif op == 3:
        emprestar_ou_devolver_livro()
    elif op == 4:
        pesquizar()
    elif op == 5:
        Sair_do_programa()