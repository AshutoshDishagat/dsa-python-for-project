#This is for my pratice and learnig Linkedlist ( singular LL)

class Node:  #Create a Node class ( treat it as train without Brain)
    def __init__(self,data):
        self.data = data
        self.next = None

class LL: # Treat it as Brain but it is not Train ( It manage Train and it coutches also its Timetable)
    def __init__(self):
        self.head = None # It definr head 

    def in_at_b(self,data): # it insert Node at start
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node


    def length(self):
        count = 0

        curr = self.head
        while curr:
            count+=1
            curr = curr.next

        return count    

    def append(self,data):# It 
        new_node = Node(data)

        if not self.head:
            self.head = new_node
            return

        current = self.head
        while current.next:
            current = current.next

        current.next = new_node


    def insert(self, data,pos):
        new_node = Node(data)  
        self.pos = pos

        if pos < 0 or pos> self.length():
             raise Exception("Ashu said it is Error")

        if pos == 0:
            self.in_at_b(data)
            return

        current = self.head

        for i in range(pos -1):
            current = current.next

        new_node.next = current.next
        current.next = new_node
            


    def middle(self):

        if not self.head:
            return None
        
        mid = self.length() // 2

        curr = self.head
        n = 0
        while n != mid:
            curr = curr.next
            n+=1

        return curr   




    def delete(self, value):
        # Case 1: If the list is empty, there is nothing to delete
        if not self.head:
            return

        # Case 2: If the head node itself holds the value to be deleted
        if self.head.data == value:
            self.head = self.head.next
            return

        # Case 3: Search for the value in the rest of the list
        current = self.head
        while current.next:
            if current.next.data == value:
                # Bypass the node to delete it
                current.next = current.next.next
                return # Exit once the first match is deleted
            current = current.next 



    def rev(self):
        curr = self.head
        prev = None

        while(curr):
            nextnode = curr.next
            curr.next = prev


    def print(self):

        print("Lenght of linkedlist is : ", self.length())
        print(ll.middle().data)
        current = self.head

        while current:
            
            print("->",current.data , end= " ")
            current = current.next

            
        return                            


ll = LL()

ll.in_at_b(1)
ll.in_at_b(2)
ll.append(3)
ll.append(4)
# ll.append(6)
ll.length()
ll.delete(3)
# ll.insert(23,7)
ll.middle()
ll.print()