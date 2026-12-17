class Libro:
    def __init__(self,titulo,paxinas):
        self.titulo = titulo
        self.paxinas = paxinas
        self.lidas = 0

    def getTitulo(self):
        return self.titulo

    def getLidas(self):
        return self.lidas

    def leer(self,cantidade):
        if cantidade>0:
            self.lidas += cantidade

    def __str__(self):
        return f"{self.titulo} - {self.lidas}/{self.paxinas} paxinas"

l1 = Libro("O Hobbit",300)
l1.leer(50)
print(l1)

class Piloto:
    def __init__(self,nome):
        self.nome = nome
        self.victorias = 0
        self.podios = 0


    def addVictoria(self):
        self.victorias += 1
        self.podios += 1

    def addPodio(self):
        self.podios += 1

    def getPuntos(self):
        podios_sin_victoria = self.podios - self.victorias
        return self.victorias * 25 + podios_sin_victoria * 15


    def __str__(self):
        return f"{self.nome} - V:{self.victorias} P:{self.podios} (Puntos: {self.getPuntos()})"

p1 = Piloto("Ana")
p1.addVictoria()
p1.addVictoria()
p1.addPodio()
print(p1)



class Movil:
    def __init__(self,modelo,ram):
        self.modelo = modelo
        self.ram = ram
        self.bateria = 100

    def usar(self,minutos):
        if self.bateria>=1:
            if self.bateria-minutos<=0:
                self.bateria = 0
            else:
                self.bateria-=minutos


    def cargar(self,cantidade):
        if self.bateria+cantidade>=100:
            self.bateria = 100
        else:
            self.bateria += cantidade

    def getBateria(self):
        return self.bateria

    def __str__(self):
        return f"{self.modelo} | {self.ram} GB | Batería: {self.bateria} %"

m1 = Movil("Iphone 14","8")
m1.usar(10)
m1.usar(200)
m1.cargar(2000)
print(m1)