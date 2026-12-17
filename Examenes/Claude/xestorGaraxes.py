from garaxe import Garaxe, importarGaraxe
from vehiculo import Vehiculo
class xestorGaraxes:
    def __init__(self,nome):
        self.__nome = nome
        self.__garaxes= []

    def buscarGaraxe(self,nome):
        for i in range(len(self.__garaxes)):
            if self.__garaxes[i].getNome() == nome:
                return i
        return -1

    def menu(self):
        while(True):
            print("Opcions:")
            print("1. Crear Garaxe")
            print("2. Engadir vehículo (especificando o garaxe)")
            print("3. Eliminar vehículo (especificando o garaxe)")
            print("4. Cambiar estado dun vehículo (especificando o garaxe)")
            print("5. Sumar km a un vehículo (especificando o garaxe)")
            print("6. Importar un garaxe dende un ficheiro")
            print("0. Saír")

            numero = int(input("Introduce opción"))
            match numero:
                case 0:
                    print("Saíndo...")
                    break
                case 1:
                    nomeGaraxe = input("Introduce o nome do garaxe a crear: ")
                    posicion = self.buscarGaraxe(nomeGaraxe)
                    if posicion == -1:
                        numeroMaxVehiculos = int(input("Introduce a numero máximo de vehiculos do garaxe: "))
                        self.__garaxes.append(Garaxe(nomeGaraxe, numeroMaxVehiculos))
                        print("Garaxe creado con exito")
                    else:
                        print("Este garaxe xá existe")


                case 2:
                    nomeGaraxe = input("Introduce o nome do garaxe ao que queiras engadir o vehiculo: ")
                    posicion = self.buscarGaraxe(nomeGaraxe)
                    if posicion == -1:
                        print("Garaxe inexistente")
                    else:
                        matricula = input("Introduce matricula: ")
                        modelo = input("Introduce modelo: ")
                        km = int(input("Introduce kms: "))
                        v = Vehiculo(matricula,modelo,km)
                        resultado = self.__garaxes[posicion].addVehiculo(v)
                        if resultado == -1:
                            print("Xa existe este vehiculo neste garaxe")
                        elif resultado == -2:
                            print("Garaxe cheo")
                        else:
                            print("Vehiculo insertado no garaxe")

                case 3:
                    nomeGaraxe = input("Introduce o nome do garaxe do que queiras eliminar o vehiculo: ")
                    posicion = self.buscarGaraxe(nomeGaraxe)
                    if posicion == -1:
                        print("Garaxe inexistente")
                    else:
                        matricula = input("Introduce a matricula do coche que queiras eliminar: ")
                        resultado = self.__garaxes[posicion].eliminarVehiculo(matricula)
                        if resultado == True:
                            print("Vehiculo eliminado")
                        else:
                            print("Non existia ese vehiculo nesa garaxe")

                case 4:
                    nomeGaraxe = input("Introduce o nome do garaxe do que queiras modificar o estado do vehiculo: ")
                    posicion = self.buscarGaraxe(nomeGaraxe)
                    if posicion == -1:
                        print("Garaxe inexistente")
                    else:
                        print("Estados dispoñibles - libre, alugado, taller: ")
                        matricula = input("Introduce a matricula do vehiculo: ")
                        estado = input("Introduce novo estado,")
                        self.__garaxes[posicion].cambiarEstado(matricula,estado)

                case 5:
                    nomeGaraxe = input("Introduce o nome do garaxe do que queiras subir os kms do vehiculo: ")
                    posicion = self.buscarGaraxe(nomeGaraxe)
                    if posicion == -1:
                        print("Garaxe inexistente")
                    else:
                        print("Formato: A1-300 o A1 300")
                        texto = input("Introduce matricula e kms como no formato")
                        self.__garaxes[posicion].sumarKms(texto)
                        print("Kms sumados con exito")

                case 6:
                    ruta = input("Introduce o ficheiro txt: ")
                    nomeGaraxe, vehiculos = importarGaraxe(ruta)
                    print(nomeGaraxe)
                    for v in vehiculos:
                        print(v)
x = xestorGaraxes("x")
x.menu()

