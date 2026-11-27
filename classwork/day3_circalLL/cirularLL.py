class Node:                                   
    def __init__(self, data, next=None):
        self.data = data
        self.next = next
        
class CircularLinkedList:
    def __init__(self, head=None):
        self.head = head
        
    def append(self, data):
        temp = Node(data)
        
        if self.head is None:
            self.head = temp
            temp.next = self.head # Points to itself
            return
            
        t1 = self.head
        while t1.next != self.head:
            t1 = t1.next
            
        t1.next = temp
        temp.next = self.head # Complete the circle
        
    def insert(self, data, pos):
        if pos == 1:
            self.insertAtBeg(data)
            return
            
        temp = Node(data)
        p = 1
        t = self.head
        
        while p != pos - 1 and t.next != self.head:
            t = t.next
            p += 1

        temp.next = t.next
        t.next = temp
            
    def insertAtBeg(self, data):
        temp = Node(data)
        if self.head is None:
            self.head = temp
            temp.next = self.head
            return
            
        t1 = self.head
        while t1.next != self.head:
            t1 = t1.next
            
        temp.next = self.head
        t1.next = temp # Last node points to new head
        self.head = temp
    
    def delete(self, data):
        if self.head is None:
            return

        # If head node has to be deleted
        if self.head.data == data:

            while(temp.next != self.head): #finf last node
                temp = temp.next
            # If it's the only node
            if self.head.next == self.head:
                self.head = None
                return
            
            t1 = self.head
            while t1.next != self.head:
                t1 = t1.next
                
            t1.next = self.head.next
            self.head = self.head.next
            return

        # Search for the node
        temp = self.head
        while temp.next != self.head:
            if temp.next.data == data:
                temp.next = temp.next.next
                return
            temp = temp.next
            
        print("Not present")
        
    def reverse(self):
        if self.head is None or self.head.next == self.head:
            return
            
        prev = None
        curr = self.head
        nextnode = None
        
        # We need to remember the old head to connect the last node later
        old_head = self.head
        
        while True:
            nextnode = curr.next
            curr.next = prev
            prev = curr
            curr = nextnode
            if curr == self.head:
                break
                
        # Connect the last node (which is now old_head) to the new head (prev)
        old_head.next = prev
        self.head = prev
        
    def sum_of_node(self):
        if self.head is None:
            return
            
        temp = self.head
        if temp.next == self.head:
            print("Sum:", temp.data)
            return
            
        print("Sums:", end=" ")
        while True:
            print(temp.data + temp.next.data, end=" ")
            temp = temp.next
            if temp == self.head:
                break
        print()
    
    def search_middle_data_del(self):
        if self.head is None:
            print("Linked list is empty")
            return
        if self.head.next == self.head: # Only 1 node
            print('Find the data :- ', self.head.data)
            self.head = None
            return
            
        slow = self.head 
        fast = self.head 
        prev = None
        
        while fast.next != self.head and fast.next.next != self.head:
            prev = slow
            slow = slow.next
            fast = fast.next.next
            
        print('Find the data :- ', slow.data)
        
        # Delete middle node
        if prev:
            prev.next = slow.next
        else: # deleting head in a 2-node list
            self.head.next.next = self.head.next
            self.head = self.head.next
        
    def delete_first_last(self):
        if self.head is None or self.head.next == self.head:
            self.head = None
            return
        if self.head.next.next == self.head:
            self.head = None # Only 2 nodes, both get deleted
            return
            
        # Traverse to second-to-last node
        temp = self.head
        while temp.next.next != self.head:
            temp = temp.next
            
        # Update links: skip last node, point to new head
        temp.next = self.head.next
        self.head = self.head.next
        
    def del_alternate(self):
        if self.head is None or self.head.next == self.head:
            return
            
        prev = self.head
        temp = self.head.next
        
        while True:
            prev.next = temp.next
            prev = prev.next
            if prev == self.head or prev.next == self.head:
                break
            temp = prev.next
                
    def concatenate(self, other_list):
        if self.head is None:
            self.head = other_list.head
            return
        if other_list.head is None:
            return
            
        # Find last node of first list
        t1 = self.head
        while t1.next != self.head:
            t1 = t1.next
            
        # Find last node of second list
        t2 = other_list.head
        while t2.next != other_list.head:
            t2 = t2.next
            
        # Link them together
        t1.next = other_list.head
        t2.next = self.head
        
    def print(self):
        if self.head is None:
            print("NONE")
            return
            
        t1 = self.head
        while True:
            print(t1.data, end=" -> ")
            t1 = t1.next
            if t1 == self.head:
                break
        print(t1.data)
    
# --- Testing the code ---
obj = CircularLinkedList()
obj1 = CircularLinkedList()

obj.append(1)
obj.append(2)
obj.append(3)
obj.append(4)
obj.append(5)

obj1.append(10)
obj1.append(20)
obj1.append(30)

print("First List :- ")
obj.print()

# print("\nSum of consecutive nodes :- ")
# obj.sum_of_node()

# print('\nSecond List :- ')
# obj1.print()

# print("\nConcatenation :- ")
# obj.concatenate(obj1)
obj.delete(4)
obj.print()