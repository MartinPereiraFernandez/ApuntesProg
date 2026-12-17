from partida import Partida
class XogoImpostor:

    numeroXogadores = int(input("Introduce o número de xogadores: "))

    p = Partida(numeroXogadores)


    while len(p.getXogadores())<numeroXogadores:
        nome = input("Nome do xogador: ")
        p.addXogador(nome)




