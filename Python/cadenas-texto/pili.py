palabra = input("Ingrese la palabra a verificar: ").lower().replace(" ","")

print(f"La palabra {palabra} es un palindromo" if palabra == palabra[::-1] else f"La palabra {palabra} no es un palindromo")
