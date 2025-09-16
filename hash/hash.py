from lista_encadeada import *


class Hash():
    def __init__(self, tamanho):
        self.tamanho = tamanho
        self.dados = [ListaEncadeada for i in range(tamanho)]
    
    def inserir(self, elem):
        chave = self.funcao_hash(elem)
        self.dados[chave].inserirNoInicio(elem)

    def excluir(self, elem):
        chave = self.funcao_hash(elem)
        self.dados[chave].removerPrimeiro()

    def buscar(self, elem):
        chave = self.funcao_hash(elem)
        return self.dados[chave].busca(elem)
    
    def funcao_hash(self, elem):
        return elem % self.tamanho



hash = Hash(10)
ns = (1, 3, 5, 55, 66, 34, 34, 234, 11, 214, 235, 22)
for e in ns:
    hash.inserir(e) 

for l in hash.dados:
    l.prt()
