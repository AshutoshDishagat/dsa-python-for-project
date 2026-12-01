class Node:
    def __init__(self,value):
        self.next=None
        self.data = value

class SLL:
    def __init__(self):
        self.head = None

    def add_at_B(self, value):
        new_node = Node(value)
        new_node.next = self.head
        self.head = new_node

    def insert_end(self,value):
        new_node = Node(value)
        if not self.head:
            self.head = new_node
            return
        curr = self.head
        while curr.next:
            curr = curr.next
        curr.next = new_node    

    def display(self):
        elements = []
        current = self.head

        while current:
            elements.append(str(current.data))
            current = current.next
        print(" -> ".join(elements) + " -> None")       

    def delete(self,key):
        curr = self.head

        if curr.data == key:
            self.head = curr.next
            return

        prev = None
        while curr.data != key:
            prev = curr
            curr = curr.next

        prev.next = curr.next



l1= SLL()
l1.add_at_B(2)
l1.add_at_B(1)

l1.insert_end(5)

l1.delete(2)
l1.display()
