class Node:
    def __init__(self,val,pr):
        self.val = val
        self.pr = pr
        self.next = None

class pr:
    def __init__(self):
        self.head = None


    def enqueue(self, value, pr):
        new_node = Node(value, pr)

        # Insert at front if queue is empty or new node has higher priority (smaller number)
        if not self.front or pr < self.front.priority:
            new_node.next = self.front
            self.front = new_node
            return

        # Find the right spot in the chain
        temp = self.front
        while temp.next and temp.next.priority < pr:
            temp = temp.next

        new_node.next = temp.next
        temp.next = new_node


    def enq(self, val ,pr):
        new_node = Node(val,pr)

        if self.head is None or self.head.pr > pr:
            new_node.next = 

