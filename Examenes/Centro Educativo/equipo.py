class Equipo:
    def __init__(self,codigo,procesador,ram,disco):
        self.__codigo = codigo
        self.__procesador = procesador
        self.__ram = ram
        self.__disco = disco
        self.__estado = "operativo"
        self.__estadosDisponibles = ["operativo","avariado","mantemento"]

    def getCodigo(self):
        return self.__codigo
    def getProcesador(self):
        return self.__procesador
    def getRam(self):
        return self.__ram
    def getDisco(self):
        return self.__disco
    def getEstado(self):
        return self.__estado

    def setEstado(self,estado):
        if estado in self.__estadosDisponibles:
            self.__estado = estado
        raise ValueError("Estado invalido")

    def __str__(self):
        return f"{self.__codigo} - {self.__procesador} | RAM: {self.__ram} GB | Disco: {self.__disco} GB | Estado: {self.__estado}"
