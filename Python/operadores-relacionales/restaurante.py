monto = float(input("El ingrese el monto del consumo del cliente: "))

if monto >= 50.0 and monto <= 100.0:
    porcentaje_descuento =  0.10
elif monto > 100.0 and monto <= 200.0:
    porcentaje_descuento =  0.20
elif monto > 200.0:
    porcentaje_descuento =  0.30
elif monto < 50.0:
    porcentaje_descuento =  0
else:
    print("Ingrese una numero real")

#Calcular el monto final
descuento = monto * porcentaje_descuento
total = monto - descuento

print("\n Resumen de la cuenta: ")
print(f"La cuenta es de ${monto:.2f}")
print(f"Descuento aplicado {porcentaje_descuento*100:.2f}%")
print(f'El precio a pagar es de ${total:.2f}')