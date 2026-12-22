class Node:
    def __init__(self,val,pr):
        self.val = val
        self.pr = pr
        self.next = None

class pr:
    def __init__(self):
        self.head = None


    # def enqueue(self, value, pr):
    #     new_node = Node(value, pr)

    #     # Insert at front if queue is empty or new node has higher priority (smaller number)
    #     if not self.front or pr < self.front.priority:
    #         new_node.next = self.front
    #         self.front = new_node
    #         return

    #     # Find the right spot in the chain
    #     temp = self.front
    #     while temp.next and temp.next.priority < pr:
    #         temp = temp.next

    #     new_node.next = temp.next
    #     temp.next = new_node


    def enq(self, val ,pr):
        new_node = Node(val,pr)

        if self.head is None or self.head.pr > pr:
            new_node.next = self.head
            self.head = new_node
            return

        temp = self.head

        while temp.next and temp.next.pr < pr:
            temp = temp.next

        new_node.next = temp.next
        temp.next = new_node     


    def deeque(self):
        if self.head:
            self.head = self.head.next


    def printdata(self):
        if not self.head:
            print("Queue is Empty!")
            return

        temp = self.head
        while temp:
            print(temp.val, end="-> ")
            temp = temp.next
        print()               


pr = pr()
pr.enq(1,2)
pr.enq(3,1)
pr.enq(5,5)

pr.printdata()
pr.deeque()

pr.printdata()