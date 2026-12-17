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

    def setCodigo(self,codigo):
        self.__codigo=codigo
    def setProcesador(self,procesador):
        self.__procesador=procesador
    def setRam(self,ram):
        self.__ram = ram
    def setDisco(self,disco):
        self.__disco=disco
    def setEstado(self,estado):
        if estado in self.__estadosDisponibles:
            self.__estado = estado
            print(f"Novo estado: {self.__estado}")
        else:
            raise ValueError("Estado invalido")






