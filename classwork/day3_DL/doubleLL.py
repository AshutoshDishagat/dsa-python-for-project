class Node:  # The Train Coach
    def __init__(self, data):
        self.data = data
        self.next = None
        self.prev = None  # NEW: Pointer to the previous node

class LL:  # The Train Brain / Timetable
    def __init__(self):
        self.head = None

    def in_at_b(self, data):
        new_node = Node(data)
        new_node.next = self.head
        
        # NEW: If the list isn't empty, point the old head's 'prev' to the new node
        if self.head is not None:
            self.head.prev = new_node
            
        self.head = new_node

    def length(self):
        count = 0
        curr = self.head
        while curr:
            count += 1
            curr = curr.next
        return count    

    def append(self, data):
        new_node = Node(data)

        if not self.head:
            self.head = new_node
            return

        current = self.head
        while current.next:
            current = current.next

        current.next = new_node
        new_node.prev = current  # NEW: Point the new node's 'prev' back to the current last node

    def insert(self, data, pos):
        if pos < 0 or pos > self.length():
             raise Exception("Ashu said it is Error")

        if pos == 0:
            self.in_at_b(data)
            return

        new_node = Node(data)  
        current = self.head

        for i in range(pos - 1):
            current = current.next

        # NEW: Update both next and prev pointers in the gap
        new_node.next = current.next
        new_node.prev = current
        
        if current.next is not None:
            current.next.prev = new_node  # Tell the node after the gap to point back to new_node
            
        current.next = new_node

    def middle(self):
        if not self.head:
            return None
        
        mid = self.length() // 2
        curr = self.head
        n = 0
        while n != mid:
            curr = curr.next
            n += 1

        return curr   

    def delete(self, value):
        if not self.head:
            return

        # Case 2: Deleting the head node
        if self.head.data == value:
            self.head = self.head.next
            # NEW: If list isn't empty after deleting head, clear the new head's prev
            if self.head:
                self.head.prev = None
            return

        # Case 3: Search for the value
        current = self.head
        while current.next:
            if current.next.data == value:
                node_to_delete = current.next
                current.next = node_to_delete.next
                
                # NEW: If the deleted node wasn't the last node, update the next node's prev
                if node_to_delete.next:
                    node_to_delete.next.prev = current
                    
                return 
            current = current.next 

    def rev(self):
        # NEW: Reversing a DLL means swapping the next and prev pointers for EVERY node
        curr = self.head
        temp = None

        while curr:
            # Swap next and prev
            temp = curr.prev
            curr.prev = curr.next
            curr.next = temp
            
            # Move to the "next" node (which is now stored in curr.prev due to swap)
            curr = curr.prev

        # After the loop, temp points to the old head. The new head is temp.prev
        if temp:
            self.head = temp.prev

    def print(self):
        print("Length of linkedlist is : ", self.length())
        if self.head:
            print("Middle node is:", self.middle().data)
            
        current = self.head
        while current:
            print(f"<-{current.data}->", end=" ")
            current = current.next
        print("None")

    def count_occ(self,num):
        temp = self.head
        cnt = 0

        while temp:
            if temp.data == num:
                cnt += 1
            temp = temp.next
        print("Occ - >", cnt)            


    def swip(self):

        he = self.head
                    
                    
        current = self.head
        while current:
            
            current = current.next
        current = self.head
            

# Testing the code
ll = LL()

ll.count_occ(2)
ll.in_at_b(1)
ll.in_at_b(2)
ll.append(3)
ll.append(4)
ll.delete(3)

print("Current List:")
ll.print()

print("\nReversing the list...")
ll.rev()
ll.print()