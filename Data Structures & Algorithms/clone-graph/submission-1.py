"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if node is None:
            return None

        hm = {}

        # dfs for all nodes
        stack = []
        stack.append(node)
        
        root = Node(node.val)
        hm[node] = root

        while stack:
            n = stack.pop()
            copy = hm[n]

            for neighbor in n.neighbors:
                ncopy = None
                if neighbor not in hm:
                    # first time seeing node
                    ncopy = Node(neighbor.val)
                    hm[neighbor] = ncopy
                    stack.append(neighbor)
                else:
                    ncopy = hm[neighbor]
                
                copy.neighbors.append(ncopy)

        return root