from Edge import *
from Vertex import *
from Graph import *
import sys


with open('input.txt', 'r') as txt:
    lines = txt.readlines()

input1 = lines[0]
input1 = input1.rstrip('\n')


input2 = lines[1]

for i in range(2, len(lines)-1):
    input2 = input2+lines[i]
input2 = input2.rstrip('\n')



def leerAristas(arist_str):
    if arist_str and isinstance(arist_str, str):
        aris = [x for x in arist_str.split("\n")]
        aris = [x.split(",") for x in aris]
        aris = [(x[0], x[1]) for x in aris]

        return aris

def leerVertices(vert_str):
    if vert_str and isinstance(vert_str, str):
        res = []
        res = [Vertex(x) for x in vert_str.split(",")]
        return res

def leer(vert_str, arist_str):
    #V = leerVertices(vert_str)

    Vstr = {x for x in vert_str.split(",")}
    V : List[Vertex] = []
    A = leerAristas(arist_str)
    E : List[Edge] = []
    S = []

    hmap = {v : [] for v in V}

    for tuple in A:
        src = Vertex(tuple[0])
        tgt = Vertex(tuple[1])
        if src.val not in S:
            V = V + [src]
            S = S + [tuple[0]]
        else:
            for v in V:
                if v.val == src.val:
                    src = v
                    break

        if tgt.val not in S:
            V = V + [tgt]
            S = S + [tuple[1]]
        else:
            for v in V:
                if v.val == tgt.val:
                    tgt = v
                    break

        E.append(Edge(src, tgt))
    
    Vstr = Vstr - set(S)

    # agregamos los que no están en arista alguna
    for itm in Vstr:
        V.append(Vertex(itm))

    return (V, E)

V, E = leer(input1, input2)
G = Graph(V, E)

print([str(v) for v in G.getConjuntoIndep()])