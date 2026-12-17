class Partida:
    def __init__(self,numMaxXogadores):
        self.__numMaxXogadores = numMaxXogadores
        self.__xogadores = []
        self.__numXugadores = 0

    def getXogador(self,nome):
        for x in self.__xogadores:
            if x.getNome() == nome:
                return x
        return None

    def addXogador(self,xogador):

        if xogador in self.__xogadores:
            return -1

        if len(self.__xogadores)>= self.__numMaxXogadores:
            return -1

        self.__xogadores.append(xogador)
        self.__numXugadores +=1
        return len(self.__xogadores)-1

    def getXogadores(self):
        return self.__xogadores

    def addPuntosAXogador(self,nomeEPuntos):
        partes = nomeEPuntos.split("-")
        nome = partes[0]
        puntos = int(partes[1])

        xogador = self.getXogador(nome)
        xogador.setPuntos(puntos)
        return xogador.getPuntuacion()

    def xogadorConMinPuntos(self,numero):
        for x in self.__xogadores:
            if x.getPuntuacion() >= numero:
                return x
        return None





