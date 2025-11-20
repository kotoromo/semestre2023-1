El programa genera una lista con un conjunto independiente de la gráfica proporcionada en el documento de texto de nombre `input.txt`. Esta lista es mostrada en la terminal.

Para la práctica se hicieron tres clases:
* `Edge.py`
  * Esta clase modela a las aristas (dirigidas) de la gráfica.
  Se supone que toda arista consta de dos atributos: origen `src` y objetivo `tgt` de modo que una arista dirigida se puede representar por `src` → `tgt`.
* `Vertex.py`
  * Esta clase modela los vértices de la gráfica. Se supone que todo vértice posee un "valor" (atributo `val`)
* `Graph.py`
  * Esta clase encapsula el comportamiento de una gráfica y algunas operaciones utilizadas para la implementación del algoritmo entre las cuales destacan:
    * `getEdgesWhichInvolve(v : Vertex)` método que se encarga de regresar las aristas que involucran como `src` o `tgt` al vértice `v`.
    * `getInducedGraph(lst : List[Vertex])` método que se encarga de obtener la subgráfica inducida por la lista de vértices `lst`.
    * `getConjuntoIndep()` método que se encarga de obtener un conjunto independiente respetando lo que indica la práctica y cuya implementación se recarga en la demostración vista en clase.
    * `getVecindad(v : Vertex)` método que se encarga de obtener la vecindad del vértice `v`.
    * `getAdyacentTo(v : Vertex)` método que se encarga de obtener todos los vértices adyacentes a `v` sin importar si `v` es `src` o `tgt`. 

Las instrucciones para ejecutar el programa están detalladas en el fichero `readme.md`.

# Ejemplo de ejecución:

Entrada: `input.txt`

```
1,2,3,4,8,15
3,2
4,8
1,2
1,3
15,8
2,4
15,1
```
Representa la gráfica $G = (V, E)$ con vértices $V = \{1,2,3,4,8,15\}$ y aristas $E=\{(3,2),(4,8),(1,2),(1,3),(15,8),(2,4),(15,1)\}$

Salida en la terminal:
```
(base)  π ~/GarciaNicky/src
(base)  π ~/GarciaNicky/src ❯ python main.py
['15', '4', '1']
```

De acuerdo con la salida en la terminal, el conjunto independiente para la gráfica $G$ de entrada es $S(G) = \{15,4,1\}$