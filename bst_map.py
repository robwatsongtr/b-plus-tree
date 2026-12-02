
class BSTNode:
    def __init__(self, key, val, left=None, right=None):
        self.key = key
        self.val = val 
        self.left = left
        self.right = right


class BST:
    def __init__(self):
        self.root = None

    def insert_bst(self, key, val):
        if self.root is None:
            self.root = BSTNode(key, val)
            return self 

        curr = self.root # cursor 

        while True:
            if key == curr.key:
                curr.val = val # replace value 

            if key < curr.key:
                if curr.left is None:
                    curr.left = BSTNode(key, val)
                    return self 
                # find smaller 
                curr = curr.left 

            else:
                if curr.right is None:
                    curr.right = BSTNode(key, val)
                    return self 
                # find bigger
                curr = curr.right 

    def find(self, key):
        if self.root is None:
            raise KeyError(key)

        curr = self.root

        while True:
            if key == curr.key:
                return curr.val

            if key < curr.key:
                if curr.left is None:
                    raise KeyError(key)
                curr = curr.left
            else:
                if curr.right is None:
                    raise KeyError(key)
                curr = curr.right 



    def dfs_inorder(self, root, result=None):
        if result is None:
            result = []

        if root is None:
            return

        self.dfs_inorder(root.left, result)
        result.append((root.key, root.val))
        self.dfs_inorder(root.right, result)

        return result 


if __name__ == "__main__":

    bst1 = BST()

    ( 
        bst1.insert_bst(5, "Michael")
        .insert_bst(12, "Jill")
        .insert_bst(3, "Ana")
        .insert_bst(32, "Robert")
        .insert_bst(15, "Louise")
        .insert_bst(7, "Jerry")
    )


    print(f'sorted output of bst: {bst1.dfs_inorder(bst1.root)}')
    print(f'search for 15: {bst1.find(15)}')
    print(f'search for 7: {bst1.find(7)}')