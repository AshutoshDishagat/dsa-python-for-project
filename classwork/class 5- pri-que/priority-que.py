class node:
    def __init__(self, value, pr):
        self.data = value
        self.priority = pr
        self.next = None


class PriorityQueue:
    def __init__(self):
        self.front = self.rear = None

    def enqueue(self, new_node):
        if self.front is None:
            self.front = self.rear = new_node
            return

        if new_node.priority < self.front.priority:
            new_node.next = self.front
            self.front = new_node
            return

        temp = self.front

        while temp.next is not None and temp.next.priority <= new_node.priority: # to check 
            temp = temp.next

        new_node.next = temp.next
        temp.next = new_node

        if new_node.next is None:
            self.rear = new_node


#display code

    def display(self):
        if self.front is None:
            print("Priority queue is empty")
            return

        temp = self.front

        while temp is not None:
            print(f"Data: {temp.data}, Priority: {temp.priority}")
            temp = temp.next


# Create priority queue
pq = PriorityQueue()

pq.enqueue(node(100, 2))
pq.enqueue(node(200, 6))
pq.enqueue(node(300, 1))
pq.enqueue(node(400, 3))

pq.display()