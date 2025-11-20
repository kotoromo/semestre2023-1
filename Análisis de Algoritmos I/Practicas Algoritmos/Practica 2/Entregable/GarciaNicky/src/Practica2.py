from typing import *
from random import randint, random

def BBC(X : list[int], n : int) -> int:
    res = encuentraIndice(X, 0, n-1, 0)

    print(f"Operaciones elementales hechas (sin contar asignaciones de ops): {res[1]}")
    return res[0]

def encuentraIndice(X : list[int], i_izq : int, i_der : int, num_op : int) -> tuple[int,int]:
    ops = num_op

    ops = ops + 1 # comparacion del if
    if i_izq == i_der:
        return (i_izq, ops)
    else:
        ops = ops + 3 # 3 operaciones elementales en la def de mitad (contando la asignacion)

        mitad = (i_izq + i_der) // 2

        ops = ops + 1 # 1 operacion elemental de comparacion
        if (X[mitad] < X[i_der]):
            return encuentraIndice(X, i_izq, mitad, ops)
        else:
            ops = ops + 1 # 1 operacion elemental en mitad + 1
            return encuentraIndice(X, mitad + 1, i_der, ops)

def generarEjemplarAleatorio(n : int) -> list[int]:
    i0 = randint(0, n-1)
    X0 = randint(0, n-1)
    rand_offset = randint(2, 10)

    X = n*[0]
    X[i0] = X0

    if i0 + 1 != n:
        for i in range(i0 + 1, n):
            X[i] = randint(X[i-1] + 1, X[i-1] + 1 + rand_offset)
    
    if i0 != 0:
        for i in range(0, i0):
            if i == 0:
                X[i] = randint(X[n-1] + 1, X[n-1] + 1 + rand_offset)
            
            X[i] = randint(X[i-1] + 1, X[i-1] + rand_offset)
    
    return X