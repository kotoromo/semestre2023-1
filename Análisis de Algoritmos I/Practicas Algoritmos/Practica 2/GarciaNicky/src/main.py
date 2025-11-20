from Practica2 import BBC, generarEjemplarAleatorio

flag = False
while not flag:

    print("tamano del ejemplar? (mayor a 0):")
    try:
        n = int(input())

        if n > 0:
            flag = True
    except:
        print("Entrada incorrecta. Debe ser un entero positivo.")


# Impresion del ejemplar
X = generarEjemplarAleatorio(n)

print("El ejemplar generado es:")
print(X)

print(f"El indice del menor elemento en el ejemplar es: {BBC(X, n)}")


dic = {x : None for x in range(5, 100)}

for key in dic.keys():
    data = []
    for i in range(0, 100):
        E = generarEjemplarAleatorio(key)
        data.append(encuentraIndice(E, 0, key-1, 0)[1])
    dic[key] = data