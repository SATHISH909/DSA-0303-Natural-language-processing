class Node:
    def __init__(self, val):
        self.val = val
        self.child = []

    def show(self, n=0):
        print(" "*n + self.val)
        for c in self.child:
            c.show(n+2)
S = Node("S")
NP = Node("NP")
VP = Node("VP")
NP.child.append(Node("John"))
VP.child.append(Node("runs"))
S.child.append(NP)
S.child.append(VP)
S.show()
