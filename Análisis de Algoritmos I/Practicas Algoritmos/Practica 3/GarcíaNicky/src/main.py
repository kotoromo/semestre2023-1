from util import *

###############################################################
##
##                BUCLE DE EJECUCION PRINCIPAL
##
###############################################################

flag = True

while flag:
    flag2 = True

    while flag2:
        print("tamano del ejemplar? (mayor a 0):")
        try:
            n = int(input())

            if n > 0:
                flag2 = False
            else:
                raise Exception()
        
        except Exception as ex:
            print("Entrada incorrecta. Debe ser un entero positivo.")
    
    flag2 = True
    while flag2:
        print("tamano de particion k? (mayor a 1 <= k <= n div 2):")
        try:
            k = int(input())

            if k > 0 and k <= n // 2:
                flag2 = False
            else:
                raise Exception()
        
        except Exception as ex:
            print("Entrada incorrecta.")
    
    zigzag = genKZigZag(k, n)
    print(f'Arreglo zigzag:')
    print(zigzag)

    print("Resultado insertion sort:")
    res = insertionSort(zigzag)
    print(res[0])
    num_op_insertion = res[1]
    print(f'Num op insertion sort: {num_op_insertion}')
    print("Resultado insertion sort:")
    res = localInsertionSort(zigzag)
    print(res[0])
    num_op_local = res[1]
    print(f'Num op local insertion sort: {num_op_local}')

    flag = False
