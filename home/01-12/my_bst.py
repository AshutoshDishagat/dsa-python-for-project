class Node:
    def __init__(self,value):
        self.left = None
        self.data = value
        self.right = None

class BST:
    def __init__(self):
        self.root = None

    def insert(self, new_node):
        if self.root is None:
            self.root = new_node
        else:
            curr = self.root

            while True:
                if new_node.data < curr.data:
                    if curr.left is None:
                        curr.left = new_node
                        return
                    else:
                        curr = curr.left
                else:
                    if curr.right is None:
                        curr.right = new_node
                        return
                    else:
                        curr = curr.right

    def inorder(self, rt):
        if rt is None:
            return
        else:
            self.inorder(rt.left)
            print(rt.data, end= " ")
            self.inorder(rt.right)

    def preoder(self, rt):
        if rt is None:
            return
        else:
            print(rt.data, end = " ")
            self.preoder(rt.left)
            self.preoder(rt.right)

    def postorder(self, rt):
        if rt is None:
            return
        else:
            self.postorder(rt.left)
            self.postorder(rt.right)
            print(rt.data, end=" ")

    # def findminmax(self):
    #     temp = self.root

    #     while temp.left:
    #         temp = temp.left
    #     print                            

b1 = BST()
b1.insert(Node(100))
b1.insert(Node(10))
b1.insert(Node(450))
b1.insert(Node(0))
b1.insert(Node(65))
b1.insert(Node(300))

print("\nInorder: ")
b1.inorder(b1.root)

# print("\nNo of nodes: ",b1.cnt)

print("\nPreorder: ")
b1.preoder(b1.root)

print("\nPostorder: ")
b1.postorder(b1.root)