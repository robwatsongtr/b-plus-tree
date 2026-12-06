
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
        self.order = order # order is max branching. key capacity is + 1 greater 


if __name__ == "__main__":
    # hand build a tree:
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