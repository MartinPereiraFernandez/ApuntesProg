class Vehiculo:
    def __init__(self,matricula,modelo,km):
        self.__matricula = matricula
        self.__modelo = modelo
        self.__km = km
        self.__estado = "libre"
        self.__estadosDisponibles = ["libre","alugado","taller"]

    def getMatricula(self):
        return self.__matricula

    def getModelo(self):
        return self.__modelo

    def getKm(self):
        return self.__km

    def getEstado(self):
        return self.__estado
    
    def setModelo(self,modelo):
        self.__modelo = modelo

    def setKm(self,km):
        self.__km = km

    def setEstado(self,estado):
        if estado in self.__estadosDisponibles:
            self.__estado = estado
        else:
            raise ValueError("Estado invalido")

    def __str__(self):
        return f"{self.__matricula} - {self.__modelo} | Km: {self.__km} | Estado: {self.__estado}"