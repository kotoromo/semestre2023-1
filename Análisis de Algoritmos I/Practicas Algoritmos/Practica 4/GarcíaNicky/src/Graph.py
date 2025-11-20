from typing import List, Tuple
from DisjointSet import *

class Graph:
    def __init__(self, V : List[str]) -> None:
        self.V = V
        self.E = []

    # Arista: src --- w ---> tgt, donde w es el peso.
    def agregarArista(self, src : str, tgt : str, w : int):
        self.E.append((src, tgt, w))
    
    # kruskal
    def kruskalMST(self) -> List[Tuple]:
        out = []
        ds = DisjointSet()
        for v in self.V:
            ds.makeSet(v)
        
        # ordenar por peso la lista de aristas en orden 
        # ascendente
        self.E = sorted(self.E, key = lambda e : e[2])

        for e in self.E:
            u,v,w = e
            if ds.findSet(u) != ds.findSet(v):
                out = out + [e]
                ds.union(u, v)
        return out