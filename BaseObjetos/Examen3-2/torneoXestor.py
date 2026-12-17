from torneo import Torneo
from equipo import Equipo

class TorneoXestor:
    def __init__(self,nome,numMaxEquipos,nomes):
        self.__torneo = Torneo(nome,numMaxEquipos)
        self.__nome = nome
        for nomeEquipo in nomes:
            self.__torneo.addEquipo(Equipo(nomeEquipo))


    def rexistrar(self,resultado):
        self.__torneo.rexistrarEncontro(resultado)

    def estadisticasTorneo(self):
        print(self.__torneo.getEquipos())

    def menu(self):
        while (True):
            numero = int(input("Escoje opción: "))
            if numero == 0:
                print("Saliendo...")
                break
            elif numero == 1:
                resultado = input("Introduce resultado: ")
                xestor.rexistrar(resultado)
            elif numero == 2:
                print("Queda por hacer")
            elif numero == 3:
                equipo = input("Introduce o nome do equipo: ")
                print(self.__torneo.getEquipo(equipo))
            elif numero == 4:
                xestor.estadisticasTorneo()
            else:
                print("Escolle entre 1,2,3 e 4...")



xestor = TorneoXestor("VCT",10,["Heretics","Fnatic"])
xestor.estadisticasTorneo()
xestor.menu()
