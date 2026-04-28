#1. Pregunta al usuario cuántos platos desea pedir (cantidad).
#2. Usa un ciclo while y un contador para pedir el precio de CADA plato.
#3. Usa un ACUMULADOR para ir sumando todos los precios en un "subtotal".
#4. Una vez terminado el ciclo, evalúa el subtotal con un if:
#   - Si el subtotal es mayor a $15.000, aplica un 10% de descuento y muestra el detalle: "Subtotal: $X, Descuento: $Y, Total pagar: $Z".
#   - Si no supera los $15.000, cobra un costo de envío fijo de $2.000 y muestra: "Subtotal: $X, Envío: $2000, Total a pagar: $Z".#

print("bienvenido al resaturante de comida")
print("cuantos platos desea pedir")

cantidad = int(input("ingresa la cantida d de platos que desea pedir :"))
contador = 1
subtotal = 0

while contador <= cantidad:
    precio = int(input("ingresa el precio del plato :"))
    subtotal += precio
    contador += 1
    if subtotal > 15000:
        descuento = subtotal * 0.1
        total_pagar = subtotal - descuento
        print(f"{subtotal}, descuento: {descuento}, total a pagar: {total_pagar}")
    else:
        envio = 2000
        total_pagar = subtotal + envio 
        print(f"{subtotal }, envio: {envio}, total a pagar :{ total_pagar}")

