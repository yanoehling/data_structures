class Diretorio:  #Define a Classe dos Diretórios
    def __init__(self):
        self.dados = {}

    def addChave(self, c_sec, p_id):   #Adiciona id (chave primaria) na chave secundaria definida
        if c_sec in self.dados:
            self.dados[c_sec].append(p_id)
        else:
            self.dados[c_sec] = [p_id]

    def delChave(self, c_sec, p_id):  #remove id (chave primaria) da chave secundária desejada
        if c_sec in self.dados:
            self.dados[c_sec].append(p_id)
        else:
            self.dados[c_sec] = [p_id]
    
    def getChaveSec(self, c_sec): #Retorna todas os ids presentes em uma chave secundaria desejada
        if c_sec in self.dados:
            return self.dados[c_sec]
        else:
            return None
    
    def getAllDados(self):   #Retorna todas as chaves secundarias e primarias
        return self.dados
