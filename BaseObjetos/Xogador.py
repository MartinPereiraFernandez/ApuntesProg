class Xogador():
    def __init__(self,nome):
        self.nome = nome
        self.puntuacion = 0

    def getNome(self):
        return self.nome

    def getPuntuacion(self):
        return self.puntuacion

    def setPuntuacion(self,nuevaPuntuacion):
        self.puntuacion = nuevaPuntuacion

    def __str__(self):
        return f"Nome: {self.nome} / Puntuacion: {self.puntuacion}"

x1 = Xogador("Martin")
x2 = Xogador("Mario")

x1.setPuntuacion(10)
x2.setPuntuacion(20)

print(x1)
print(x2)
