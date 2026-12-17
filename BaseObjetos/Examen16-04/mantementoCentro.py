from equipo import Equipo
from aula import Aula

class MantementoCentro:
    def __init__(self,nome):
        self.__nomeCentro = nome
        self.__aulas = []

    def getNome(self):
        return self.__nomeCentro

    def mostrarAulas(self):
        print(self.__aulas)

    def buscarAula(self,nomeAula):
        for a in self.__aulas:
            if a.getNome() == nomeAula:
                return a
        return None

    def menu(self):
        while(True):
            print("Opcións:")
            print("1. Crear Aula")
            print("2. Crear Equipo")
            print("3. Eliminar Equipo")
            print("4. Cambiar estado")
            print("5. Importar os equipos dunha aula")
            print("0. Saír")
            numero = int(input("Introduce opción: "))
            if numero == 0:
                print("Saliendo...")
                break
            elif numero == 1:
                nomeAula = input("Introduce o nome da aula: ")
                maxEquiposAula = int(input("Introduce o numero maximo de equipos: "))
                a = Aula(nomeAula,maxEquiposAula)
                self.__aulas.append(a)
                print("Aula creada e insertada en el centro")
            elif numero == 2:
                nomeAula = input("Introduce o nome da aula á que queiras agregar o equipo: ")
                codigoEquipo = input("Introduce codigo de equipo: ")
                procesadorEquipo = input("Introduce o procesador de equipo: ")
                ramEquipo = int(input("Introduce a cantidade de ram do equipo: "))
                discoEquipo = int(input("Introduce o disco do equipo: "))
                e = Equipo(codigoEquipo,procesadorEquipo,ramEquipo,discoEquipo)
                a = self.buscarAula(nomeAula)
                a.addEquipo(e)

                print("Equipo creado e importado ao aula")
            elif numero == 3:
                nomeAula = input("Introduce o nome da aula do que queiras eliminar o equipo: ")
                codigoEquipo = input("Introduce o codigo do equipo que queiras eliminar: ")
                a = self.buscarAula(nomeAula)
                a.eliminarEquipo(codigoEquipo)
            elif numero == 4:
                nomeAula = input("Introduce o nome da aula do que queiras eliminar o equipo: ")
                codigoEquipo = input("Introduce o codigo do equipo que queiras modificar: ")
                novoEstado = input("Introduce o novo estado do equipo (operativo/avariado/mantemento): ")
                a = self.buscarAula(nomeAula)
                a.cambiarEstadoEquipo(codigoEquipo,novoEstado)
            elif numero == 5:
                print("Queda por hacer")

DanielCastelao = MantementoCentro("Daniel Castelao")
DanielCastelao.menu()


