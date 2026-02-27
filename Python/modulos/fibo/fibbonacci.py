#Modulo de numeros fibonacci
def fibo(n):
    a,b= 0,1
    while a < n:
        print(a, end=' ')
        a, b = b, a + b
        #1,1,2,3,5
    print("\n")

def fibo2(n):
    resultado = []
    a,b= 0,1
    while a < n:
        resultado.append(a)
        a, b = b, a + b
        #1,1,2,3,5
    return resultado