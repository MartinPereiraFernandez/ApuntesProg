nomes = []
with open("nomes.txt","r") as ficheiro:
    for linea in ficheiro:
        nomes.append(linea.strip())
print(nomes)
print(len(nomes))

suma = 0
with open("notas.txt") as ficheiro:
    for linea in ficheiro:
        partes = linea.strip().split(",")
        nome = partes[0]
        nota = int(partes[1])
        suma+=nota
        print()
        if nota>=5:
            with open("aprobados.txt","a") as ficheiro:
                ficheiro.write(f"{nome} - {nota}\n")
print(suma/3)

class Ferreteria:
    def __init__(self,nome,prezo,unidades):
        self.nome = nome
        self.prezo = prezo
        self.unidades = unidades

    def __str__(self):
        return f"{self.nome} - {self.prezo} - {self.unidades}"

with open("tenda.txt","r") as ficheiro:
    productos = []
    nomeFicheiro = ficheiro.readline().strip()
    for linea in ficheiro:
        partes = linea.strip().split(",")
        nome = partes[0]
        prezo = partes[1]
        unidades = partes[2]
        productos.append(Ferreteria(nome,prezo,unidades))
for p in productos:
    print(p)


