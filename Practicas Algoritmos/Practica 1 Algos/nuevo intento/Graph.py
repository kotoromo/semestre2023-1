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

    def getConjuntoIndep(self) -> List[Vertex]:
        n : int = len(self.V)
        m : int = len(self.E)
        # base:

        if n < 2:
            return self.V
        elif n == 2:
            if m == 1: 
                return [self.V[0]]
            else: 
                return self.V
        elif n == 3:
            # A B C
            if m == 0:
                return self.V
            if m == 1:
                return 
