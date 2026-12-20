class Node:

    def __init__(self, data, next=None, prev=None):
        self.data = data
        self.next = None
        self.prev = None

class LRUCache:
    """
    Design a data structure that follows the constraints of a Least Recently Used (LRU) cache.

    Implement the LRUCache class:

        LRUCache(int capacity) Initialize the LRU cache with positive size capacity.
        int get(int key) Return the value of the key if the key exists, otherwise return -1.
        void put(int key, int value) Update the value of the key if the key exists. Otherwise, add the key-value pair to the cache. If the number of keys exceeds the capacity from this operation, evict the least recently used key.

    The functions get and put must each run in O(1) average time complexity.

    

    Example 1:

    Input
    ["LRUCache", "put", "put", "get", "put", "get", "put", "get", "get", "get"]
    [[2], [1, 1], [2, 2], [1], [3, 3], [2], [4, 4], [1], [3], [4]]
    Output
    [null, null, null, 1, null, -1, null, -1, 3, 4]

    Explanation
    LRUCache lRUCache = new LRUCache(2);
    lRUCache.put(1, 1); // cache is {1=1}
    lRUCache.put(2, 2); // cache is {1=1, 2=2}
    lRUCache.get(1);    // return 1
    lRUCache.put(3, 3); // LRU key was 2, evicts key 2, cache is {1=1, 3=3}
    lRUCache.get(2);    // returns -1 (not found)
    lRUCache.put(4, 4); // LRU key was 1, evicts key 1, cache is {4=4, 3=3}
    lRUCache.get(1);    // return -1 (not found)
    lRUCache.get(3);    // return 3
    lRUCache.get(4);    // return 4

    

    Constraints:

        1 <= capacity <= 3000
        0 <= key <= 104
        0 <= value <= 105
        At most 2 * 105 calls will be made to get and put
    """

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.size = 0
        self.map = {} # key, node
        # head is a dummy. 
        # LRU <- head -> MRU
        self.head = Node(None) 
    
    def insert_node_for_mru(self, node):
        if self.head.next is None:
            node.next = self.head #single node bocmes both mru and lru
            node.prev = self.head 
            self.head.next = node # first item is mru
            self.head.prev = node # first item is lru


        else:
            tmp = self.head.next #mru
            self.head.next.prev = node
            self.head.next = node
            node.next = tmp
            node.prev = self.head
    
    def remove_lru(self):
        self.head.prev.prev.next = self.head
        self.head.prev = head.prev.prev

    def get(self, key: int) -> int:
        # print(f"get key: {key}")
        if key in self.map:
            node = self.map[key]
            # print(f"node found: {node.data}, next: {node.next}")
            # remove the node from the dbly link list 
            node.prev.next = node.next
            node.next.prev = node.prev
            
            #add to the end of the dbly linked list
            self.insert_node_for_mru(node)
            return node.data[1]
        else:
            return -1
        

    def put(self, key: int, value: int) -> None:
        # print(f"put key: {key}, value: {value}")
        # if key exsisits update the value and make the node most recently used (head)
        # if not make a new node and make it most recently accessed
        # if capcity is receached remove the lru before insert
        if key in self.map:
            # updating the key makes it most recently used
            self.map[key].data = (key, value)
            node = self.map[key]
            # remove the node from the dbly link list 
            node.prev.next = node.next
            node.next.prev = node.prev
            
            #add to the end of the dbly linked list
            self.insert_node_for_mru(node)
        else:
            if self.capacity <= len(self.map.keys()):
                # remove the lru key
                tmp = self.head
                lru = self.head.prev

                self.head.prev.prev.next = self.head
                self.head.prev = self.head.prev.prev
                old = self.map.pop(lru.data[0], None)

                # old.data = (key, value)
                # add to the map's new key
                new = Node((key, value))
                self.insert_node_for_mru(new)
                self.map[key] = new
                # print(f"capacity reached, updated map: {self.map}")
                # so I keep the same node ith its value updated but the references instact
            else:
                # when adding it become the most recently used key
                new = Node((key, value))
                self.insert_node_for_mru(new)
                self.map[key] = new # new key
        # print(f"after put {key} {self.map}")
        