#Objetivo: Monitorear tu actividad física de los últimos 7 días.

#1. Crea un ciclo while que se ejecute 7 veces (representando los 7 días de la semana).
#2. Pregunta al usuario: "¿Cuántos km corriste el día X?".
#3. Si el usuario ingresa un número negativo (ej., -1), significa que se lesionó. Muestra "Día saltado" y NO sumes esos kilómetros (pero sí cuenta el día).
#4. Acumula todos los kilómetros válidos.
#5. Al final, si el total es >= 30, muestra "¡Meta semanal cumplida! Eres un atleta".
#6. Si es menor, muestra "Sigue intentando, llevas X kilómetros, ¡tú puedes!".


print("¡bienvenido al monitor de acvidad fisica semanal!")
total_kilometros = 0
dia = 1
while dia <= 7:
    kilometros= int(input(f"cuantos kilometros corriste el dia {dia}"))
    if kilometros < 0:
        print("Día saltado")
    elif kilometros >= 30:
        print("¡Meta semanal cumplida! Eres un atleta")
    else:
        total_kilometros += kilometros
    dia += 1    
if total_kilometros < 30:
    print(f"Sigue intentando, llevas {total_kilometros} kilómetros, ¡tú puedes!")   
 