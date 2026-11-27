class Node:
    def __init__(self,val):
        self.data = val
        self.next = None

class LinkedList:

    count = 0
    def __init__(self):
        self.head = None

    def append(self, new_node):
        if(self.head==None):
            self.head= new_node
        else:
            temp = self.head
            while(temp.next):
                temp = temp.next
            temp.next= new_node  #appending new node


    def insert(self,new_node,pos): #inserting at first position
            
            temp=self.head
            if pos==1:
                new_node.next = self.head
                self.head=new_node
            else:
                p=1
                while(p!= pos -1 and temp.next!=None):
                    temp = temp.next
                    p+=1
                new_node.next = temp.next
                temp.next=new_node    

    def print(self):
        # count = 0
        # sum =0
        temp = self.head
        
        while temp:
            # count +=1
            print(temp.data, end = " > ")
            temp = temp.next;
            # sum += temp.data
        # print(count)
        # print(sum)

    def del_node(self,value): #deleting first node (only)
        temp = self.head

        if temp.data == value:
            self.head= self.head.next
            return

        while(temp):
            if temp.data == value:
                break
            else:
                prev = temp
                temp = temp.next
        if temp.next == None:
                print("Value is not in ll")
                return
        prev.next=temp.next
        temp =None            

    def reverse(self):
        curr =self.head
        prev = None
        while(curr):
            
            nextnode = curr.next
            curr.next= prev

            prev = curr
            curr= nextnode
        self.head=prev
        # return   


list=LinkedList()
n1=Node(10)
n2=Node(20)
n3=Node(30)

list.append(n1)
list.append(n2)
list.append(n3)

list.append(Node(40))

list.insert(Node(100),1)



list.insert(Node(100),4)
list.insert(Node(34),9)
# list.del_node(40)
# list.del_node(30)
list.reverse()
list.print()

#hw -> print sum of 2 consecutive nodes in sll6