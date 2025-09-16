from pessoas import Pessoa


class Estrutura:   #Define a Classe da Estrutura que ira guardar os dados
    def __init__(self):
        self.pessoas = {}

    def buscaPorId(self, p_id):
        try:
            p = self.pessoas[p_id]
            return p
        except:
            return None

    def addPessoa(self, p_id, nome, idade, estado, genero):
        new_p = Pessoa(nome, idade, estado, genero)
        self.pessoas[p_id] = new_p
        return new_p


    def delPessoaPorId(self, p_id):
        try:
            deleted = self.pessoas[p_id]
            del self.pessoas[p_id]
            return deleted
        except:
            return None


    def printPessoas(self):
        for p_id in self.pessoas:
            p = self.pessoas[p_id]
            print(f"id: {p_id} | nome: {p.nome} | idade: {p.idade} | estado: {p.estado} | genero_favorito: {p.genero_fav}")
