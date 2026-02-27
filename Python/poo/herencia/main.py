from persona import Cliente, Empleado

cliente1 = Cliente("Jose", 29)
cliente2 = Cliente("Marcos", 32)
cliente1.detalle_persona()
cliente2.detalle_persona()

empleado1 = Empleado("Alan",29,25000)
empleado2 = Empleado("Samuel",24,13000)

empleado1.detalle_persona()
empleado2.detalle_empleado()

print(empleado2)