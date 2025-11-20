from Graph import *

with open('input.txt', 'r') as txt:
    lines = txt.readlines()

input1 = lines[0]
input1 = input1.rstrip('\n')

input2 = []

for i in range(1, len(lines)):
    s = lines[i].rstrip('\n')
    tpl = s.split(',')
    input2.append((tpl[0], tpl[1], int(tpl[2])))

G = Graph(input1.split(','))

for e in input2:
    u,v,w = e
    G.agregarArista(u,v,w)

print(G.kruskalMST())