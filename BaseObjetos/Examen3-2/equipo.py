
class Equipo:
    def __init__(self,nome):
        self.__nome = nome
        self.__ganhados = 0
        self.__perdidos = 0
        self.__empatados = 0

    def getNome(self):
        return self.__nome
    def getGanhados(self):
        return self.__ganhados
    def getEmpatados(self):
        return self.__empatados
    def getPerdidos(self):
        return self.__empatados

    def addVictoria(self):
        self.__ganhados += 1

    def addPerdido(self):
        self.__perdidos +=1

    def addEmpatado(self):
        self.__empatados +=1

    def getPuntos(self):
        return (self.__ganhados*3)+(self.__empatados*1)

    def getEncontrosXogados(self):
        print( f"Partidos xogados: {self.__perdidos+self.__empatados+self.__ganhados}")

    def __str__(self):
        return f"{self.__nome} - V:{self.__ganhados} E:{self.__empatados} D:{self.__perdidos} (Puntos: {self.getPuntos()})"

    def __repr__(self):
        return self.__str__()


