class Node:
    def __init__(self,data):
        self.prev = None
        self.data = data
        self.next = None

class Dcll:
    def __init__(self):
        self.head = None

    def inert_B(self, data):
        new_node = Node(data)
        if self.head == None:
            self.head = new_node  
        else:
            tail = self.head.prev
            new_node    

