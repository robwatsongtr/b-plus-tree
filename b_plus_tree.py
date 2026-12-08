from bisect import bisect_right
from bisect import bisect_left


class LeafNode:
    def __init__(self, keys=None, values=None, next=None):
        # keys and values need to mutate together as they are only tied by index
        self.keys = keys if keys is not None else []
        self.values = values if values is not None else []

        self.next = next 
        

class InternalNode:
    def __init__(self, keys=None, children=None):
        self.keys = keys if keys is not None else []
        self.children = children if children is not None else []


class BPlusTree:
    def __init__(self, order):
        self.root = None

        # order is the max number of children an internal node can have (branching factor)
        # Key capacity is order - 1 in every node
        # N children only need N-1 'dividers' between them.                                                                                  
        self.order = order 

    # this is the canonical bisect lookup pattern 
    def find(self, key):
        if self.root is None:
            raise KeyError(key)

        curr = self.root

        # descend to leaf. bisect right to get the correct bucket or child node 
        while isinstance(curr, InternalNode):
            idx = bisect_right(curr.keys, key)
            curr = curr.children[idx]

        # now in leaf. We use bisect left to match the key index
        idx = bisect_left(curr.keys, key)

        # guard for out of range or key not matching 
        if idx >= len(curr.keys) or curr.keys[idx] != key:
            raise KeyError(key)

        return curr.values[idx]

    def find_recur(self, key):
        if self.root is None:
            raise KeyError(key)

        # reminder: gets the key via closure 
        def __find(node):
            if not isinstance(node, InternalNode):
                idx = bisect_left(node.keys, key)

                if idx >= len(node.keys) or node.keys[idx] != key:
                    raise KeyError(key)
                
                return node.values[idx]

            idx = bisect_right(node.keys, key)
            return __find(node.children[idx])

        return __find(self.root)


    # insert entry point ------------------------------------------------------
    def insert(self, key, value):
        pass

        # recursive helper. Gets key and value via closure 
        def _insert(node):
            pass


    # insert heper methods ---------------------------------------------------
    def _split_leaf(self, leaf_node):
        pass


    def _split_internal(self, internal_node):
        pass

    


if __name__ == "__main__":
    # hand build a one level tree to test find --------------------------------: 

    r"""
    
    the keys of the tree:

                    64 77
                /    |     \
        13 21 40    64 70   77 96 98

    """
    
    leaf3 = LeafNode(keys=[77, 96, 98], values=['F','G','H'], next=None)
    leaf2 = LeafNode(keys=[64, 70], values=['D', 'E'], next=leaf3)
    leaf1 = LeafNode(keys=[13, 21, 40], values=['A', 'B', 'C'], next=leaf2)
    root = InternalNode(keys=[64, 77], children=[leaf1, leaf2, leaf3])

    bptree = BPlusTree(order=5)
    bptree.root = root 

    print(f'find key 21: {bptree.find(21)}')
    print(f'find key 64: {bptree.find(64)}')
    print(f'find key 77: {bptree.find(77)}')
    print(f'find key 98: {bptree.find(98)}')
    
    try:
        print(f'find key 100: {bptree.find(100)}')
    except KeyError as e:
        print(f'key {e} not found ')

    try:
        print(f'find key 76: {bptree.find(76)}')
    except KeyError as e:
        print(f'key {e} not found ')

    # --------------------------------------------------------------------------