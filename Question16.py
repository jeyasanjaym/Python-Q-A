class Node:
    def __init__(self,val):
        self.val=val
        self.left=None
        self.right=None

def inorder(root):
        if root is not None:
            inorder(root.left)
            print(root.val, end=" ")
            inorder(root.right)

def preorder(root):
        if root is not None:
            print(root.val, end=" ")
            inorder(root.left)
            inorder(root.right)
def postorder(root):
        if root is not None:
            inorder(root.left)
            inorder(root.right)
            print(root.val, end=" ")
root = Node(1)
root.left = Node(2)
root.right = Node(3)
root.left.left = Node(4)
root.left.left.right = Node(5)

print("Inorder")
inorder(root)
print("\nPreorder")
preorder(root)
print("\npostorder")
postorder(root)
    