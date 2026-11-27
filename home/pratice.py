class Node:
    def __init__(self,data):
        self.head = data
        self.next = None

class LiL:
    def __init__(self):
        self.head = None


    def append(self,data):
        new_node = Node(data)

        if not self.head:
            self.head = new_node
            return
        
        curr = self.head

        while curr.next:
            curr = curr.next

        curr.next = new_node


    def beg(self,data):
        new_node = Node(data)

        curr = self.head

        if not curr:
            self.head = new_node

        new_node.next = self.head
        self.head = new_node   



    #insert

    def insert(self,data, pos):
        new_node = Node(data)

        curr = self.head
        # prev = None

        if not self.head:
            self.head = new_node
            return

        for i in range(pos - 1):
            curr = curr.next

        new_node.next = curr.next
        curr.next = new_node    



    #Length
    def leng(self):
        count = 0
        curr = self.head

        while curr:
            count +=1
            curr = curr.next

        return count    


    def mid(self):
        curr = self.head
        mid = ((self.leng()) // 2)

        for i in range(mid):
            curr = curr.next
        a = curr.head
        return a

         

    def dele(self,data):
        curr = self.head
        prev = None

        # if curr.data == data:
        #     self.next = self.head

        while curr.next:

            if curr.next.head == data:
                curr.next = curr.next.next
                return
            curr = curr.next    
        


    def rev(self):
        curr = self.head
        prev = None
        # nextnode = curr.next

        while(curr):
            nextnode = curr.next
            curr.next = prev

            prev = curr
            curr = nextnode

        self.head = prev

    #print
    
    def printt(self):

        print("Length of LinkedList is : " ,self.leng())
        print("Mid Is : ", self.mid())
        curr = self.head

        while curr:
            print(curr.head, "-> ", end= " ") 
            curr = curr.next    

ll = LiL()

ll.append(1)
ll.append(2)
ll.append(3)
ll.append(4)

#begi
# ll.beg(0)

#insert
ll.insert(5,2)

#delete
ll.dele(5)
ll.rev()
ll.printt()
