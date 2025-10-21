# Juego de Adivinanza

import random


numero_secreto = random.randint(1,100)
cantidad_intentos = 0
cantidad_maxima_intentos = 5
adivinado = False

print("¡Bienvenido al juego de adivinanza!")

while not adivinado and cantidad_intentos < cantidad_maxima_intentos:
    entrada = input("Introduce un número del 1 y 100: ") 
    numero = int(entrada)

    if numero == numero_secreto:
        print("¡Felicidades! ¡Has adivinado el número!")
        adivinado = True
    elif numero < numero_secreto:
        print("El número es mayor al ingresado.")
    else:
        print("El número es menor al ingresado.")

    cantidad_intentos += 1

if not cantidad_intentos < cantidad_maxima_intentos:
    print("¡Game Over! No has podido adivinar dentro de los 5 intentos, el número era:", numero_secreto)
    print("Gracias por jugar.")
# Fin del juego
