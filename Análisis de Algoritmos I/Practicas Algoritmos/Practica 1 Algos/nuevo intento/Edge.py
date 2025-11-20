from Vertex import *

class Edge:

    src : Vertex = None
    tgt : Vertex = None

    def __init__(self, src : Vertex, tgt : Vertex):
        self.src = src
        self.tgt = tgt

    def __str__(self):
        return str((self.src, self.tgt))