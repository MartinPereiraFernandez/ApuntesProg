from equipo import Equipo
from equipoNonExisteError import EquipoNonExisteError
class Torneo:
    def __init__(self,nome,numMaxEquipos):
        self.__nome = nome
        self.__equipos = []
        self.__numMaxEquipos = numMaxEquipos
        self.__numEquipos = 0



    def getNome(self):
        return self.__nome

    def getEquipo(self,nome):
        for equipo in self.__equipos:
            if equipo.getNome() == nome:
                return equipo
        return None


    def addEquipo(self,equipo):
        if len(self.__equipos)<self.__numMaxEquipos:
            if equipo not in self.__equipos:
                self.__equipos.append(equipo)
                return len(self.__equipos)-1
            return None
        return None


    def getEquipos(self):
        return self.__equipos

    def rexistrarEncontro(self,resultado):
        partes = resultado.split()
        nomes = partes[0].split("-")
        goles = partes[1].split("-")

        equipo1 = self.getEquipo(nomes[0])
        equipo2 = self.getEquipo(nomes[1])

        if equipo1 is None or equipo2 is None:
            raise EquipoNonExisteError("O equipo non existe")

        g1 = int(goles[0])
        g2 = int(goles[1])

        if g1>g2:
            equipo1.addVictoria()
            equipo2.addPerdido()

        elif g1 == g2:
            equipo1.addEmpatado()
            equipo2.addEmpatado()

        else:
            equipo1.addPerdido()
            equipo2.addVictoria()


    def numeroEquipos(self):
        return len(self.__equipos)








