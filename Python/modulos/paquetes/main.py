import my_packages.aritmetica as a

def main():
    suma = a.sumar(4,4,5,8,7,9)
    resta = a.restar(10,5)
    potencia = a.portencia(3,3)

    print(f'La sunma es {suma}')
    print(f'La resta es {resta}')
    print(f'La potencia es {potencia}')

if __name__ == '__main__':
    main()