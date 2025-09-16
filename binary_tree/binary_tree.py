from random import randint

class raizBinaria():
    def __init__(self, valor=None):
        self.valor = valor
        self.filhoEsq = None
        self.filhoDir = None

    def insere(self, valor):
        if self.valor == None:
            self.valor = valor
        elif valor < self.valor:
            if self.filhoEsq == None:
                self.filhoEsq = raizBinaria(valor)  
            else: 
                self.filhoEsq.insere(valor)
        elif valor > self.valor:
            if self.filhoDir == None:
                self.filhoDir = raizBinaria(valor)  
            else: 
                self.filhoDir.insere(valor)

    def preencheArray(self, arr):
        if self.valor != None:
            if self.filhoEsq != None:
                self.filhoEsq.preencheArray(arr)

            arr.append(self.valor)

            if self.filhoDir != None:
                self.filhoDir.preencheArray(arr)
        return arr
            

    
a = raizBinaria()
for _ in range(30):
    a.insere(randint(0,1000))

array = a.preencheArray([])
print(array)
