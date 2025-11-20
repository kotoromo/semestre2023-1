class DisjointSet:
    # para representar arboles, un hashmap.
    parent = {}
    # para llevar un registro del tamano
    tam = {}

    # crea un nuevo conjunto cuyo solo elemento y por lo tanto
    # representante es x 
    def makeSet(self, x : str) -> None:
        self.parent[x] = x
        self.tam[x] = 1
    
    # une dos conjuntos disjuntos que contienen a x y y en un
    # nuevo conjunto. Se destruyen los conjuntos ajenos donde 
    # estaban x y y.
    def union(self, x : str, y : str) -> None:
        # unimos por raiz (representante de clase)
        x = self.findSet(x)
        y = self.findSet(y)

        #self.parent[x] = self.parent[y]
        # hacemos union por tamano
        if x != y:
            # self.parent[y] = x # sin union por tamano
            if (self.tam[x] < self.tam[y]):
                for itm in self.parent[x]:
                    self.parent[itm] = y
            self.parent[y] = x
            self.tam[y] += self.tam[x]

    # regresa referencia al representante del unico conjunto
    # que contiene a x
    def findSet(self, x : str) -> str:
        # estamos en la raiz?
        if self.parent[x] == x:
            return x
        # en otro caso, seguimos buscando para arriba hasta
        # estar en la raiz
        return self.findSet(self.parent[x])