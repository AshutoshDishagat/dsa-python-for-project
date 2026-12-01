def del(self, rt, val):
    if rt is None:
        return rt

    if val < rt.data:
        rt.left = self.del_node(rt.left, val)

    elif val > rt.data:
        rt.right = self.del_node(rt.right, val)
    else:
        if rt.left is None:
            return rt.right
        if rt.right is None:
            return rt.left

        succ = self.get_successor(rt)

        rt.data = succ.data
        rt.right = self.del_node(rt.right, succ.data)        

def succe(self, temp):
    temp = temp.right
    while temp.left is not None:
        temp = temp.left
    return temp            