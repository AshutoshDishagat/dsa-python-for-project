class Node:
    def __init__(self,val):
        self.next = None
        self.val = val

class Queue:
    def __init__(self):
        self.head = None
        self.rear = None

    def enque(self,val):
        new_node = Node(val)

        if self.rear is None:
            self.head = self.rear = new_node
            return
        self.rear.next = new_node
        self.rear = new_node

    def denque(self):
        if self.rear is None:
            return "Empty"
        temp = self.head
        self.head = temp.next


        
                