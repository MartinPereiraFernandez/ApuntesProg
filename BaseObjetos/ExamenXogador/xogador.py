class Xogador:
    def __init__(self,nome):
        self.__nome = nome
        self.__puntuacion = 0

    def getNome(self):
        return self.__nome

    def getPuntuacion(self):
        return self.__puntuacion

    def setPuntos(self,puntos):
        if puntos>0:
            self.__puntuacion += puntos

    def __str__(self):
        return f"{self.__nome} - Puntos: {self.__puntuacion}"