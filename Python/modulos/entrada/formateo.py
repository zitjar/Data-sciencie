from sys import argv

if len(argv) == 4:
    nombre = argv[1]
    edad = int(argv[2])
    altura = float(argv[3])
    # print(f'Nombre: {nombre} \n Edad: {edad} \n Altura: {altura}')
    # print('Nombre: {} \n Edad: {} \n Altura: {}'.format(nombre,edad,altura))
    # print('Nombre: {n} \n Edad: {a} \n Altura: {e}'.format(n=nombre,a=edad,e=altura))
    print('Nombre: %s \nEdad: %i \nAltura: %f'%(nombre, edad, altura))
else:
    print("Erro, ingrese los argumentos")
    print('Ejemplo: formateo.py "Nombre" 25 1.67')