print("JUEGO PIEDRA, PAPEL O TIJERA")
print("1 = Piedra")
print("2 = Papel")
print("3 = Tijera")

jugador1 = int(input("Jugador 1, elija: "))
jugador2 = int(input("Jugador 2, elija: "))

if jugador1 == jugador2:
    print("EMPATE")
elif (jugador1 == 1 and jugador2 == 3) or \
     (jugador1 == 2 and jugador2 == 1) or \
     (jugador1 == 3 and jugador2 == 2):
    print("GANA JUGADOR 1")
else:
    print("GANA JUGADOR 2")
