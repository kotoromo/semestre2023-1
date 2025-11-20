from typing import List

def shellSort(A : List[int], n : int) -> List[int]:
    v = 0
    h = len(A)//2
    R = A.copy()

    while (h > 0):
        for i in range(h, n):
            v = R[i]
            j = i
            while (j >= h and R[j-h]>v):
                R[j] = R[j-h]
                j = j-h
            R[j] = v
        h = h/2
