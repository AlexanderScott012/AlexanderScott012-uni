#Objetivo: Programar un juego clásico de interacción constante.

#1. Guarda en una variable un número secreto (fijo, por ejemplo el 42).
#2. Usa un while que se repita MIENTRAS la "respuesta del usuario" sea diferente (!=) al "número secreto".
#3. Dentro del while: pide un número al usuario.
#   - Si el ingresado es menor al secreto, dile "El número secreto es más ALTO".
#   - Si el ingresado es mayor al secreto, dile "El número secreto es más BAJO".
#4. Usa un contador para registrar en cuántos turnos logró adivinar.
#5. Imprime al final "¡Ganaste en X intentos!".

print("bienvenido al juego de adivinanza del numero secreto")

numero_secreto = 42 
respuesta_usuario = None
contador = 0

while respuesta_usuario != numero_secreto:
    respuesta_usuario = int(input("ingresa un numero entre el 1 al 100"))
    contador += 1
        
    if respuesta_usuario < numero_secreto:
        print("el numero secreto es mas alto")
    elif respuesta_usuario > numero_secreto:
        print("el numero secreto es mas bajo")
print(f"¡Ganaste en {contador} intentos!")
