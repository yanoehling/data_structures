from lista_encadeada import ListaEncadeada


class ListaEstendida:
    def __init__(self, tamanho_arrays):
        self.lista = ListaEncadeada()
        self.tamanho_arrays = tamanho_arrays

    def inserir(self, valor, posicao_nó=0):  
        if self.lista.tamanho == 0 and posicao_nó == 0:
            self.lista.inserirNoInicio([valor])
        elif posicao_nó > self.lista.tamanho-1:
            print("O nó desejado não existe ainda")
        else:
            for pos in range(self.lista.tamanho):
                if pos == posicao_nó:
                    array_atual = self.lista.acessaNaPosicao(pos).valor
                    if len(array_atual) < self.tamanho_arrays:   # se o nó tiver espaço
                        array_atual.append(valor)
                    else:   # se o nó estiver cheio
                        posicao_limpeza = (self.tamanho_arrays+1) // 2
                        array_diminuido = array_atual[ : posicao_limpeza]
                        array_novo = array_atual[posicao_limpeza : ]
                        array_novo.append(valor)
                        self.lista.inserirNaPosicao(pos, array_diminuido)
                        self.lista.removerNaPosicao(pos+1)
                        self.lista.inserirNaPosicao(pos+1, array_novo)
                break

        
    def removerNaPosicao(self, posicao):
        if posicao < 0:
            print(f"A posição {posicao} não existe")
        else:
            cont = 0
            for nó in range(self.lista.tamanho):
                array_atual = self.lista.acessaNaPosicao(nó).valor
                for i in range(len(array_atual)):
                    if cont == posicao:
                        removido = array_atual[i]
                        array_atual.pop(i)
                        array_novo = array_atual
                        if array_novo == []:
                            self.lista.removerNaPosicao(nó)
                        else:
                            self.lista.inserirNaPosicao(nó, array_novo)
                            self.lista.removerNaPosicao(nó+1)
                        return removido
                    else:
                        cont += 1
            print(f"A posição {posicao} não existe")


    def acessaNaPosicao(self, posicao):
        if posicao < 0:
            print(f"A posição {posicao} não existe")
        else:
            cont = 0
            for pos in range(self.lista.tamanho):
                array_atual = self.lista.acessaNaPosicao(pos).valor
                for elem in array_atual:
                    if cont == posicao:
                        return elem
                    else:
                        cont += 1
            print(f"A posição {posicao} não existe")
    

    def contaElementos(self):
        cont = 0
        for pos in range(self.lista.tamanho):
            array_atual = self.lista.acessaNaPosicao(pos).valor
            cont += len(array_atual)
        return cont
