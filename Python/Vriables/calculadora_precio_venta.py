#ISlocitar al usuario sus datos
valor = float(input("Ingrese el valor de venta del producto: "))

#Relizar los calculos
igv = valor * 0.18
precio_final = valor + igv

#Mostrar el resultado al usuario 
print(f'El IGV e: {igv:.2f}')
print(f'El precio de venta final es: {precio_final:.2f}')