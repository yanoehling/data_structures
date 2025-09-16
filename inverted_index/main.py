from estrutura import *
from diretorios import *
from pessoas import cargaDeDados

#Cria a estrutura que irá guardar as pessoas, e todos os diretórios
lista = Estrutura()
dir_nome = Diretorio()
dir_idade = Diretorio()
dir_estado = Diretorio()
dir_genero = Diretorio()
all_dirs = [dir_nome, dir_idade, dir_estado, dir_genero] #lista com todos diretorios para facilitação


#Pega pessoa por id e adiciona id em todos os diretorios que a pessoa deve estar presente om base no valor de seus atributos
def addInDirs(p_id):
    pessoa = lista.pessoas[p_id]
    atribs = [pessoa.nome, pessoa.idade, pessoa.estado, pessoa.genero_fav]
    for c in range(4):
        dir = all_dirs[c].dados
        if atribs[c] in dir:
            dir[atribs[c]].append(p_id)
        else:
            dir[atribs[c]] = [p_id]

#Joga a carga de dados de pessoas na "lista" criada
carga = cargaDeDados()
for p_id in carga:
    lista.pessoas[p_id] = carga[p_id]
    addInDirs(p_id)
    #Joga os ids das pessoas da carga de dados nos diretórios


#funcao para facilitar prints
def stringPessoa(p_id, p_obj):
    return f'id: {p_id} | nome: {p_obj.nome} | idade: {p_obj.idade} | estado: {p_obj.estado} | genero_favorito: {p_obj.genero_fav}'

#Apaga um id de todos diretorios
def delInDirs(p_id):
    pessoa = lista.pessoas[p_id]
    atribs = [pessoa.nome, pessoa.idade, pessoa.estado, pessoa.genero_fav]
    for c in range(4):
        dir_vals = all_dirs[c].dados
        dir_vals[atribs[c]].remove(p_id)

#Consultas simples
def consultaSimples(crit):
    dir = all_dirs[crit-1]
    titulo = ["Nome", "Idade", "Estado (UF)", "Gênero Musical Favorito"][crit-1]

    #Se for idade, a consulta é por range por ser dado contínuo
    if crit == 2:
        idade_min = input(f"Digite uma Idade Mínima a qual deseja ver as Pessoas: ")  
        idade_max = input(f"Digite uma Idade Mínima a qual deseja ver as Pessoas: ") 
        try:
            idade_min, idade_max = int(idade_min), int(idade_max)
            achado = False
            for chave_idade in dir.dados:
                if chave_idade >= idade_min and chave_idade <= idade_max:
                    achado = True
                    res = dir.getChaveSec(chave_idade)
                    for p_id in res:
                        p = lista.buscaPorId(p_id)
                        print(stringPessoa(p_id, p))
            if not achado:
                print("Não foi achada pessoa neste range de idade.")
        except Exception as e:
            print("Digite números inteiros pra idade: ", e)

    #Consulta normal se forem dados discretos
    else:
        c_sec = input(f"Digite '{titulo}' a qual deseja ver as Pessoas: ")  
        if c_sec in dir.dados:
            res = dir.getChaveSec(c_sec)
            for p_id in res:
                p = lista.buscaPorId(p_id)
                print(stringPessoa(p_id, p))
        else:
            print(f"Não foi encontrado valor '{c_sec}' em '{titulo}'")

# consulta por critérios
def consultaCrits(crit1, crit2):
    titulos = ["Nome", "Idade", "Estado (UF)", "Gênero Musical Favorito"]
    dir1, dir2 = all_dirs[crit1-1], all_dirs[crit2-1]
    tit1, tit2 = titulos[crit1-1], titulos[crit2-1]
    
    c_sec_1 = input(f"Digite o critério de '{tit1}' a qual deseja ver as Pessoas: ")  
    if crit1 == 2:
        try:
            c_sec_1 = int(c_sec_1)  #tem que ser um inteiro quando se trata de idade
        except:
            print("Digite um inteiro pra idade")
            return
        
    c_sec_2 = input(f"Digite o critério de '{tit2}' a qual deseja ver as Pessoas: ")  
    if crit2 == 2:
        try:
            c_sec_2 = int(c_sec_2)
        except:
            print("Digite um inteiro pra idade")
            return

    if c_sec_1 == c_sec_2:
        print("As chaves tem que ser diferentes")

    #Se chaves secundarias desejadas existirem
    elif c_sec_1 in dir1.dados and c_sec_2 in dir2.dados:
        res1, res2 = dir1.getChaveSec(c_sec_1), dir2.getChaveSec(c_sec_2)
        if res1 != None and res2 != None:
            match = set(res1) & set(res2)
            if len(match) == 0:
                print("Não foi econtrada pessoa que possui os 2 critérios.")
            else:
                
                for p_id in match:
                    p = lista.buscaPorId(p_id)
                    print(stringPessoa(p_id, p))
    else:
        print(f"Não foi encontrado critério desejado em algum dos Diretórios.")


#Programa principal (interfacezinha)
escolha = -1
while escolha != 0:   #Fica rodando até o user escolher 0
    print("\n" + "-"*20 + "\n")
    print("1 - Buscar pessoa por ID")
    print("2 - Adicionar pessoa")
    print("3 - Remover pessoa por ID")
    print("4 - Consulta simples")
    print("5 - Consulta por critérios")
    print("6 - Ver todas as pessoas")
    print("0 - Finalizar programa")

    escolha = input("\nDigite sua opção: ")
    print()
    try:
        escolha = int(escolha)
    except:
        escolha = -1

    match escolha:
        case 1:
            id_desejado = input("Digite o id desejado: ")
            p = lista.buscaPorId(id_desejado)   #Busca na "lista"
            if p == None:
                print("Pessoa não encontrada.")
            else:
                print(f'PESSOA BUSCADA - {stringPessoa(id_desejado, p)}')

        case 2:
            novo_id = input("Digite o id da nova pessoa: ")
            if lista.buscaPorId(novo_id) != None:
                print("Id já adicionado.")
            else:
                try:
                    nome = input("Digite o nome da nova pessoa: ")
                    idade = int(input("Digite a idade da nova pessoa: "))
                    estado = input("Digite o estado (UF) da nova pessoa: ")
                    genero = input("Digite o genêro musical favorito da nova pessoa: ")
                    ad = lista.addPessoa(novo_id, nome, idade, estado, genero)  #Adiciona pessoa na "lista"
                    addInDirs(novo_id)  #Adiciona id da pessoa nos diretorios
                    print(f'PESSOA ADICIONADA - {stringPessoa(novo_id, ad)}') 
                except:
                    print("Digite um inteiro pra idade")

                 

        case 3:
            id_desejado = input("Digite o id desejado: ")
            dlt = lista.buscaPorId(id_desejado)   #Busca na "lista"
            if p == None:
                print("Pessoa não encontrada.")
            else:
                delInDirs(id_desejado) #Deleta id pessoa nos diretórios
                dlt = lista.delPessoaPorId(id_desejado)  #Deleta pessoa na "lista"
                print(f'PESSOA REMOVIDA - {stringPessoa(id_desejado, dlt)}')

        case 4:
            print("1 - Consultar por Nome")
            print("2 - Consultar por Idade")
            print("3 - Consultar por Estado (UF)")
            print("4 - Consultar por Gênero Musical Favorito")
            print("0 - Voltar")
            try:
                crit = int(input("\nDigite o número da consulta desejada: "))
                if crit > 4 or crit < 0:
                    print("Digite uma opção válida")
                elif crit != 0:
                    consultaSimples(crit)  # Prossegue com a consulta
            except:
                print("Digite um inteiro")

        case 5:
            print("1 - Consultar por Nome")
            print("2 - Consultar por Idade")
            print("3 - Consultar por Estado (UF)")
            print("4 - Consultar por Gênero Musical Favorito")
            print("0 - Voltar")
            try:
                crit1 = int(input("\nDigite o número do critério 1: "))
                crit2 = int(input("Digite o número do critério 2: "))
                if crit1 > 4 or crit1 < 0 or crit2 > 4 or crit2 < 0:
                    print("Digite uma opção válida")
                elif crit1 != 0 or crit2 != 0:
                    consultaCrits(crit1, crit2)  # Prossegue com a consulta
            except:
                print("Digite um inteiro")

            
        case 6:
            print("PESSOAS:")
            lista.printPessoas() # Mostra todas as pessoas

        case 0:
            print("tchau tchau")
        
        case _:
            print("Digite uma opção válida.")
