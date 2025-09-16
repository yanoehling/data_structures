class Pessoa:   #Define a Classe e atributos presentes nas pessoas
    def __init__(self, nome, idade, estado, genero_fav):
        self.nome = nome
        self.idade = idade
        self.estado = estado
        self.genero_fav = genero_fav


def cargaDeDados():   #Retorna dados de várias pessoas 
    pessoas = {
        "1": Pessoa("Yan", 20, "SC", "Metal"),
        "2": Pessoa("João", 24, "SP", "Rock"),
        "3": Pessoa("Hélio", 26, "RJ", "MPB"),
        "4": Pessoa("De Lucca", 45, "SC", "Rock"),
        "5": Pessoa("Sofia", 19, "SC", "Rock"),
        "6": Pessoa("Irineu", 12, "SP", "MPB"),
        "7": Pessoa("Raiden", 17, "AM", "MPB"),
        "8": Pessoa("Patrick", 18, "RJ", "Metal"),
        "9": Pessoa("Júlio", 50, "BA", "MPB"),
        "10": Pessoa("Reni", 30, "RJ", "Metal"),
        "11": Pessoa("Tito", 102, "SP", "Rock"),
        "12": Pessoa("Vitor", 20, "MG", "Metal"),
        "13": Pessoa("Cristiano", 37, "SC", "Rock"),
        "14": Pessoa("Abgosmedoleudo", 48, "SP", "MPB"),
        "15": Pessoa("Fazuellen", 5, "PR", "Rock")
    }
    return pessoas
