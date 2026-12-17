from equipoNonExisteError import EquipoNonExisteError
class Aula:
    def __init__(self,nome,numMaxEquipos):
        self.__nome = nome
        self.__equipos = []
        self.__numMaxEquipos = numMaxEquipos

    def getNome(self):
        return self.__nome

    def getNumMaxEquipos(self):
        return self.__numMaxEquipos

    def numeroEquipos(self):
        return len(self.__equipos)

    def getEquipo(self,codigo):
        for e in self.__equipos:
            if e.getCodigo() == codigo:
                return e
        return None

    def addEquipo(self,equipo):
        for e in self.__equipos:
            if e.getCodigo() == equipo.getCodigo():
                return -1

        if self.numeroEquipos()>=self.__numMaxEquipos:
            return -2

        self.__equipos.append(equipo)
        return self.numeroEquipos()-1

    def eliminarEquipo(self,codigo):
        for e in self.__equipos:
            if e.getCodigo() == codigo:
                self.__equipos.remove(e)
                return True
        return False

    def cambiarEstadoEquipo(self,codigo,novoEstado):
        for e in self.__equipos:
            if e.getCodigo() == codigo:
                e.setEstado(novoEstado)
                return
        raise EquipoNonExisteError("Este equipo non existe")

    def __str__(self):
        return f"{self.__nome} - {self.numeroEquipos()}/{self.__numMaxEquipos} equipos rexistrados"
