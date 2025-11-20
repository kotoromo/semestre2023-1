from typing import List, Tuple

###############################################################
##
##                CLASES
##
###############################################################

class Nodo:

    """
          ant <-> self <-> sig
    """
    def __init__(self, dato = None):
        self.dato = dato
        self.sig = None
        self.ant = None      
    
class ListaDL:

    def __init__(self, lista = None) -> None:
        
        # Crear ListaDL vacía
        if not lista:
            self.head = None
            return
        
        n = len(lista)

        if n == 0:
            self.head = None
            return
        
        self.head = Nodo(lista[0])
        
        tmp = self.head

        for i in range(1, n):
            tmp.sig = Nodo(lista[i])
            tmp.sig.ant = tmp
            tmp = tmp.sig

        """Inserta al inicio. Regresa la referencia del nodo insertado.
        """
    def push(self, dato):

        # creacion
        nuevo =  Nodo(dato)

        nuevo.sig = self.head

        if self.head:
            self.head.ant = nuevo
        
        self.head = nuevo

        return self.head

    def insertarDespuesDe(self, anterior, dato):

        try: 
            if not anterior:
                raise Exception("argumento de insertarDespuesDe no puede ser None")
        except Exception as inst:
            print(inst.args)
        
        nuevo = Nodo(dato)
        
        nuevo.ant = anterior
        nuevo.sig = anterior.sig
        if anterior.sig:
            (anterior.sig).ant = nuevo
        anterior.sig = nuevo

        return nuevo
        
    
    def insertarAntesDe(self, siguiente, dato):
        try: 
            if not siguiente:
                raise Exception("argumento de insertarAntesDe no puede ser None")
        except Exception as inst:
            print(inst.args)

        # es cabeza siguiente?
        if not siguiente.ant:
            self.push(dato)
        
        # en otro caso

        return self.insertarDespuesDe(siguiente.ant, dato)

        
    
        """Inserta al final. Regresa la referencia del nodo insertado.
        """
    def append(self, dato):

        nuevo = Nodo(dato)

        tmp = self.head

        if not self.head:
            self.head = nuevo
            return
        
        while tmp.sig:
            tmp = tmp.sig
        
        tmp.sig = nuevo

        nuevo.ant = tmp

        return nuevo

    def pop(self):
        
        if self.head:
            out = self.head
            self.head = self.head.sig
            self.head.ant = None

            return out
    
    def deque(self):

        try:
            if not self.head:
                raise Exception("Lista no tiene nada a desencolar")
        except Exception as e:
            print(e.args)
            return
        
        tmp = self.head
        
        while tmp.sig:
            tmp = tmp.sig
        
        tmp.ant.sig = None

        tmp = None
    
    def __str__(self):
        
        tmp = self.head
        s = ''
        
        if tmp:
            s = s + f'{tmp.dato}'

        while tmp.sig:
            tmp = tmp.sig
            s = s + f' {tmp.dato}'
        #print(s)
        return s
    
    def asList(self):
        out = []

        if not self.head:
            return out
        
        tmp = self.head

        out.append(tmp.dato)
        
        while tmp.sig:
            tmp = tmp.sig
            out.append(tmp.dato)
        
        return out

    """
    Suponiendo que los elementos son comparables y la lista ya está ordenada, 
    inserta el elemento en su lugar de menor a mayor. Regresa la referencia.
    """
    def insertarOrdenado(self, dato):
        nuevo = Nodo(dato)

        # lista vacia
        if not self.head:
            self.head = nuevo
            return nuevo
        
        tmp = self.head

        # si es menor o igual a la cabeza
        if tmp.dato >= dato:
            self.push(dato)
            return self.head
        
        # en otro caso, buscamos su lugar
        while tmp.sig and tmp.dato < dato:
            tmp = tmp.sig
        
        # vamos a insertar al final?
        if not tmp.sig and tmp.dato < dato:
            tmp.sig = nuevo
            nuevo.ant = tmp
            
            return nuevo
        
        # si insertamos entre nodos:
        # tmp.ant -> nuevo -> tmp.dato
        ant = tmp.ant
        ant.sig = nuevo
        nuevo.ant = ant
        nuevo.sig = tmp
        tmp.ant = nuevo
        
        return nuevo
    
    def insertarOrdenadoDesde(self, u, dato):
        num_op = 0

        num_op = num_op + 1
        tmp = u

        # buscar a la derecha si u.dato < dato
        if u.dato < dato:
            num_op = num_op + 1 # comparacion

            num_op = num_op + 2 # comparaciones
            while tmp.dato < dato and tmp.sig:
                num_op = num_op + 1 # asignacion
                tmp = tmp.sig
            
            # si dato es mayor a la cola
            num_op = num_op + 2 # comparacion
            if (not tmp.sig) and tmp.dato <= dato:

                num_op = num_op + 6 # insertarDespuesDe toma 6 op
                return (self.insertarDespuesDe(tmp, dato), num_op)
            
            num_op = num_op + 7 # insertar antes toma 7
            return (self.insertarAntesDe(tmp, dato), num_op)
        else:
            # buscar a la izquierda si u.dato >= dato

            num_op = num_op + 2 # comparaciones
            while tmp.dato >= dato and tmp.ant:
                num_op = num_op + 1 # asignacion
                tmp = tmp.ant
            
            # si dato es menor que la cabeza

            num_op = num_op + 2 # comparaciones
            if not tmp.ant and tmp.dato > dato:
                
                num_op = num_op + 5 # push toma 5
                return (self.push(dato), num_op)
            
            num_op = num_op + 6 # toma 6 op
            return (self.insertarDespuesDe(tmp, dato), num_op)
        

###############################################################
##
##                FUNCIONES
##
###############################################################

# en i-esimo paso lista dividida en dos partes: 
# L_O ordenada con (i-1) elem 
# L_R resto de la lista con (n - i + 1) elem
# En este paso, tomar primer elemento de L_R 
# (i-esimo elem de lista original) y se busca la pos correcta
# de dicho elem en L_O

def insertionSort(A : list[int]) -> list[int]:
    num_op = 0
    out = A.copy()
    n = len(A)

    # copias y calculo tamaño
    num_op = num_op + 2*n

    for i in range(0, n):


        a_i = out[i]
        num_op = num_op + 1 # asignacion

        j = i-1 # inicio de L_R
        num_op = num_op + 2 # asignacion y resta


        # recorremos L_O buscando la pos de a_i mientras
        # movemos los ejem mayores a este una pos adelante
        while j >= 0 and a_i < out[j]:
            # comparaciones 
            num_op = num_op + 2

            # suma mas asignacion
            num_op = num_op + 2
            out[j+1] = out[j]
            
            # suma mas asignacion
            num_op = num_op + 2
            j = j-1
        # ya que encontramos la pos correcta de a_i lo colocamos
        
        # suma mas asignacion
        num_op = num_op + 2
        out[j+1] = a_i
    
    return (out, num_op)

def localInsertionSort(L_R : list[int]):

    num_op = 0

    # asignacion
    L_O = ListaDL()

    num_op = num_op + 1
    
    n = len(L_R)

    #asignacion mas recorrido para longitud
    num_op = num_op + n + 1

    num_op = num_op + 5 + 1
    L_O.push(L_R[0]) # push toma 5 op

    # asignacion
    num_op = num_op + 1
    tmp = L_O.head

    # comparacion
    num_op = num_op + 2
    if not L_R or n == 0:
        print("Nada qué ordenar")
        return
    
    for i in range(1, n):
        res  = L_O.insertarOrdenadoDesde(tmp, L_R[i])
        num_op = num_op + res[1]
        tmp = res[0]
    
    
    return (L_O.asList(), num_op)

def genKZigZag(k : int, n : int) -> list[int]:

    lista = [x for x in range(1, n+1)]

    num_part_k = n // k
    num_part_res = n % k
    particiones = [0]*(num_part_k + num_part_res)

    if num_part_res > 0:
        for i in range(0, num_part_k+1):
            particiones[i] = lista[k*i:k*(i+1)]
        particiones[len(particiones)-1] = lista[n-num_part_res:]
    
    else:
        for i in range(0, num_part_k):
            particiones[i] = lista[k*i:k*(i+1)]
    
    listadl = ListaDL()
    switch = True
    
    if num_part_res > 0:
        s = num_part_k+1
    else:
        s = num_part_k

    for i in range(0, s):#range(0, num_part_k+1):
        for j in range(0, len(particiones[i])):
            if switch:
                # insertar secuencialmente
                listadl.append(particiones[i][j])
            else:
                listadl.push(particiones[i][j])
        switch = not switch


    return listadl.asList()