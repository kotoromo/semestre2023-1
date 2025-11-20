from typing import List
from Vertex import *
from Edge import *

class Graph:
    V : List[Vertex] = []
    E : List[Edge] = []

    def __init__(self, vert : List[Vertex], aris : List[Edge]):
        self.V =  vert
        self.E = aris
    
    def getEdgesWithTarget(self, v : Vertex) -> List[Edge]:
        if not v:
            return []
        
        res : List[Edge] = []
        for e in self.E:
            if v is e.tgt:
                res.append(e)
        
        return res
    
    def getEdgesWithSource(self, v : Vertex) -> List[Edge]:
        if not v:
            return []
        
        res : List[Edge] = []
        for e in self.E:
            if v is e.src:
                res.append(e)

        return res
    
    def getEdgesWhichInvolve(self, v : Vertex) -> List[Edge]:
        if not v:
            return []
        
        res = []

        res.append(self.getEdgesWithSource(v))
        res.append(self.getEdgesWithTarget(v))

        return res
    
    def getEdge(self, src: Vertex, tgt: Vertex) -> Edge:
        if src and tgt:
            for e in self.E:
                if (e.src is src) and (e.tgt is tgt):
                    return e
            return None
        return None
    
    def getVertexByValue(self, val) -> Vertex:
        for v in self.V:
            if v.val == val:
                return v
        
        return None

    def addVertex(self, val = None, v : Vertex = None) -> Vertex:
        
        # Si el parametro v esta especificado...
        if v:
            if v in self.V:
                return None # return v?
            else:
                self.V.append(v)
                return v
        
        # Si el parametro val esta especificado...
        elif val:
            v = self.getVertexByValue(val)

            # Si v no es None, es porque ya esta en self.V
            # En otro caso, v es None y por lo tanto no esta en self.V y procedemos a crearlo
            # y agregarlo a self.V
            if v:
                return None
            else:
                v = Vertex(val)
                self.V.append(v)
                return v
        return None
    
    def addEdge(self, src: Vertex = None, tgt: Vertex = None, e : Edge = None) -> Edge:
        
        # Si el parametro e esta especificado, 
        if e:
            if e in self.E:
                return None
            else:
                self.E.append(e)
                return e
        
        # Si los parametros src y tgt son especificados
        elif src and tgt:
            e = self.getEdge(src, tgt)

            # Si e no es None, entonces es porque esta en self.E
            if e:
                return None
            else:
                e = Edge(src, tgt)
                self.E.append(e)
                return e
        return None

    def removeEdge(self, src: Vertex, tgt : Vertex) -> Edge:
        if src and tgt:
            for e in self.E:
                if e.src is src and e.tgt is tgt:
                    self.E.remove(e)
                    return e
            return None
        else:
            return None
    
    def removeEdgesWhichInvolve(self, v : Vertex) -> List[Edge]:
        if not v:
            return []
        
        edges_to_remove = self.getEdgesWhichInvolve(v)

        for e in edges_to_remove:
            self.removeEdge(e)
        
        return edges_to_remove
    
    def removeVertex(self, val = None, v : Vertex = None) -> Vertex:
        if val:
            w = self.getVertexByValue(val)
            if w:
                self.removeEdgesWhichInvolve(w)
                self.V.remove(w)
            return v
        elif v:
            if v in self.V:
                self.removeEdgesWhichInvolve(v)
                self.V.remove(v)
                return v
        
        return None
    
    def getInducedGraph(self, vertices : List[Vertex]):

        VG = list(set(self.V) - set(vertices))
        EG : List[Edge] = []
        
        for v in vertices:
            for w in vertices:
                e = self.getEdge(v, w)
                if e and e not in EG:
                    EG.append(e)
                e = self.getEdge(w, v)
                if e and e not in EG:
                    EG.append(e)
        
        return Graph(vertices, EG)
    
    def getAdyacentTo(self, v : Vertex) -> List[Vertex]:
        out = [e.tgt for e in self.getEdgesWithSource(v)]
        out = out + [e.src for e in self.getEdgesWithTarget(v)]

        return out
    
    def getGrado(self, v : Vertex) -> int:
        return len(self.getEdgesWithSource(v))
    
    def getVecinos(self, v : Vertex) -> List[Vertex]:
        return [e.tgt for e in self.getEdgesWithSource(v)]

    def getVecindad(self, v : Vertex) -> List[Vertex]:
        return self.getVecinos(v) + [v]

    def getConjuntoIndep(self) -> List[Vertex]:
        n : int = len(self.V)
        m : int = len(self.E)
        # base:

        # tiene 0 o 1 vertice
        if n == 0 or n == 1:
           return self.V
        elif n == 2:
            if m == 1:
                return [(self.E[0]).src]
            else:
                return self.V
        elif n == 3:
            if m == 0:
                return self.V
            elif m == 1:
                distinguido : Vertex = None
                for v in self.V:
                    if len(self.getEdgesWhichInvolve(v)) == 0:
                        distinguido = v
                        break
                H = self.getInducedGraph(set(self.V) - {distinguido})
                out = [distinguido] + H.getConjuntoIndep()
                return out
            elif m == 2:
                for x in self.V:
                    grado_x = self.getGrado(x)
                    if  grado_x == 2:
                        return [x]
                    elif grado_x == 0:
                        return [e.src for e in self.getEdgesWithTarget(x)]
                    elif grado_x == 1 and len([e.src for e in self.getEdgesWithTarget(x)]) == 1:
                        return list(set(self.V) - set(x))
            elif m == 3:
                for x in self.V:
                    if self.getGrado(v) == 2:
                        return [x]
                
                return [self.V[0]]
            

        # procedemos segun algoritmo

        # tomamos un vertice

        #opciones = self.V.copy()
        #v = opciones[0]
        v = self.V[0]

        vecindad_v = self.getVecindad(v)

        # H la grafica inducida por V(G)\N(v)
        H = self.getInducedGraph(list(set(self.V) - set(vecindad_v)))

        # Por HI H tiene un conjunto independiente
        
        S_H = H.getConjuntoIndep()

        # caso 1. S(H) U {v} es independiente
        # Si la grafica inducida por S(H) U {v} no tiene vertices que involucren a v
        # entonces S(H) U {v} es independiente.

        # c1.

        ady_v = self.getAdyacentTo(v)
        w : Vertex = None
        for x in S_H:
            if x in ady_v:
                w = x
                break
        if not w:
            return S_H+[v]
        else:
            return S_H


