class Node:

    def __init__(self) -> None:
        self.data = None
        self.next = None
        self.prev = None

class DoublyLinkedList:

    # next es sucesor
    # prev es antecesor

    def __init__(self) -> None:
        self.head = None
        self.tail = None
    
    def push(data):
        nuevo = Node()
        nuevo.data = data


        # head <-> nuevo <-> tail

        # si head no es None
        if self.head:
            nuevo.next = self.head.next # deberia ser tail
            nuevo.prev = self.head
            self.head.next = nuevo
            self.head = nuevo
        else:
            self.head = nuevo
            self.tail = nuevo
        

        