#Inicializar la lista de productos y variables de producto

product_list = []

product = ''

#Bucle para registrar productos
while True:
    product = input("Ingrese el nombre del producto: (Escriba 'Hecho para terminar: ")
    if product == "hecho":
        break
    #Agregar el producto a la lista
    product_list.append(product)
    
print("\nLista de productos")
for index, value in enumerate(product_list, start = 1):
    print(f"{index}. {value}")