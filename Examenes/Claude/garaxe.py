from Examenes.Claude.vehiculo import Vehiculo
from vehiculoNonExisteError import VehiculoNonExisteError


class Garaxe:
    def __init__(self,nome,numMaxVehiculos):
        self.__nome = nome
        self.__numMaxVehiculos = numMaxVehiculos
        self.__vehiculos = []

    def getNome(self):
        return self.__nome

    def addVehiculo(self,v):

        for vehiculo in self.__vehiculos:
            if vehiculo.getMatricula() == v.getMatricula():
                return -1

        if len(self.__vehiculos)>=self.__numMaxVehiculos:
            return -2

        self.__vehiculos.append(v)
        return len(self.__vehiculos)-1

    def getVehiculo(self,matricula):
        for vehiculo in self.__vehiculos:
            if vehiculo.getMatricula() == matricula:
                return vehiculo
        return None

    def eliminarVehiculo(self,matricula):
        for vehiculo in self.__vehiculos:
            if vehiculo.getMatricula() == matricula:
                self.__vehiculos.remove(vehiculo)
                return True
        return False

    def numeroVehiculos(self):
        return len(self.__vehiculos)

    def cambiarEstado(self,matricula,estado):
        for vehiculo in self.__vehiculos:
            if vehiculo.getMatricula() == matricula:
                vehiculo.setEstado(estado)
                return ##IMPORTANTE
        raise VehiculoNonExisteError


    def __str__(self):
        return f"Garaxe {self.__nome} - {self.numeroVehiculos()}/{self.__numMaxVehiculos} vehiculos rexistrados"


    def sumarKm(self,texto):
        partes = texto.replace(","," ").split()
        matricula = partes[0]
        km = int(partes[1])
        for vehiculo in self.__vehiculos:
            if vehiculo.getMatricula() == matricula:
                vehiculo.setKm(vehiculo.getKm()+km)
                return vehiculo.getKm()
        raise VehiculoNonExisteError("Vehiculo inexistente")

def importarGaraxe(ruta):
    vehiculos = []
    with open(ruta,"r") as ficheiro:
        nomeGaraxe = ficheiro.readline().strip()
        for linha in ficheiro:
            partes = linha.strip().split(",")
            matricula = partes[0].strip()
            modelo = partes[1].strip()
            km = int(partes[2].strip())
            estado = partes[3].strip()
            vehiculo = Vehiculo(matricula,modelo,km)
            vehiculo.setEstado(estado)
            vehiculos.append(vehiculo)
        return (nomeGaraxe,vehiculos)



