from aula import Aula
from equipo import Equipo
class MantementoCentro:
    def __init__(self,nomeCentro):
        self.__nomeCentro= nomeCentro
        self.__aulas = []

    def getNome(self):
        return self.__nomeCentro

    def mostrarAulas(self):
        return self.__aulas

    def buscarAula(self,nome):
        for i in range(len(self.__aulas)):
            if self.__aulas[i].getNome() == nome:
                return i
        return -1

    def menu(self):
        while(True):
            print("Opcions: ")
            print("1. Crear aula")
            print("2. Crear equipo (asignando aula)")
            print("3. Eliminar equipo (asignando aula)")
            print("4. Cambiar estado (asignando aula)")
            print("5. Importar os equipos dunha aula")
            print("0. Saír")
            numero = int(input("Introduce opción: "))
            if numero == 1:
                nomeAula = input("Introduce o nome da aula: ")
                numeroMaxAula = int(input("Introduce o número máximo de equipos desta aula: "))
                a = Aula(nomeAula,numeroMaxAula)
                self.__aulas.append(a)

            if numero == 2:
                nomeAula = input("Introduce o nome da aula á que queiras engadir o equipo: ")
                posicion = self.buscarAula(nomeAula)
                if posicion == -1:
                    print("Aula inexistente")
                else:
                    codigoEquipo = input("Introduce o codigo do equipo: ")
                    procesadorEquipo = input("Introduce o procesador do equipo: ")
                    ramEquipo = int(input("Introduce a cantidade de ram do equipo: "))
                    discoEquipo = int(input("Introduce a cantidade de disco de equipo: "))
                    e = Equipo(codigoEquipo,procesadorEquipo,ramEquipo,discoEquipo)
                    for a in self.__aulas:
                        if a.getNome() == nomeAula:
                            a.addEquipo(e)

            if numero == 3:
                nomeAula = input("Introduce o nome da aula á que queiras eliminar o equipo: ")
                posicion = self.buscarAula(nomeAula)
                if posicion == -1:
                    print("Aula inexistente")
                else:
                    codigoEquipo = input("Introduce o codigo do equpo que queiras eliminar: ")
                    for a in self.__aulas:
                        if a.getNome() == nomeAula:
                            a.eliminarEquipo(codigoEquipo)
                        else:
                            print("Equipo inexistente")

            if numero == 4:
                nomeAula = input("Introduce o nome da aula á que queiras modificar o estado do equipo: ")
                posicion = self.buscarAula(nomeAula)
                if posicion == -1:
                    print("Aula inexistente")
                else:
                    codigoEquipo = input("Introduce o codigo do equipo que queiras actualizar o estado: ")
                    novoEstado = input("Introduce o novo estado do equipo - Dispoñibles: operativo, avariado, mantemento: ")
                    for a in self.__aulas:
                        if a.getNome() == nomeAula:
                            a.cambiarEstadoEquipo(codigoEquipo,novoEstado)
                        else:
                            print("Aula inexistente")

            if numero == 5:
                with open("aula8.txt","r") as ficheiro:
                    nomeAula = ficheiro.readline().strip()
                    a = Aula(nomeAula,4)

                    for linha in ficheiro:
                        equipos = []
                        partes = linha.strip().split(",")
                        codigoEquipo = partes[0]
                        procesadorEquipo = partes[1]
                        ramEquipo = int(partes[2])
                        discoEquipo = int(partes[3])
                        estadoEquipo = partes[4]
                        equipo = Equipo(codigoEquipo,procesadorEquipo,ramEquipo,discoEquipo)
                        equipo.setEstado(estadoEquipo)
                        equipos.append(equipo)
                    print(a.getEquipo("PC1A8"))

            if numero == 0:
                print("Saliendo...")
                break

DanielCastelao = MantementoCentro("Daniel Castelao")
DanielCastelao.menu()




