import os, time

def adicionar_dados():
    nome_f = input("Introduza o nome do ficheiro: ")
    
    if nome_f == "agentes":
        Nome= input("\nIntroduza o seu Nome: ")
        Idade= input("Introduza a sua Idade: ")
        conteudo = Nome + "\n" + Idade + "\n"

    else:
        conteudo = input("O que queres escrever no ficheiro: ")

    with open(nome_f, "a") as file:
        file.append(conteudo)


        

def pesquisar_dados():
    file_name = input("Em que ficheiro que fazer a pesquisa: ")
    
    if not os.path.exists(file_name):
        return
    
    pesquisa = input("O que queres pesquisar:")
    ficheiro_agentes = False
    linha_conteudo = 0
    with open(file_name, "r") as file:
                if file_name == "agentes.txt":
                    for num_linha, conteudo in enumerate(f, 1):
                        if pesquisa.lower() in conteudo.lower:
                            linha_conteudo = num_linha
                    entrada = True

                    if ficheiro_agentes:
                        for num_linha, conteudo in enumerate(f, 1):
                            if(num_linha == linha_conteudo and entrada = True):
                                nome = file.readline()
                                linha_conteudo += 1
                                entrada = False

                            if(num_linha == linha_conteudo):
                                idade = conteudo
                                print(f"{nome}, {idade}")
                    else:
                        print("Essa palavra, encontra-se na linha {linha_conteudo}")

        



def menu():
    print()
