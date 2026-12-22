"""
146. LRU Cache  (Medium)  -  Linked List
https://leetcode.com/problems/lru-cache/

The problem: Build a cache with a fixed capacity that supports get(key) and put(key, value), both
in O(1) average time. When the cache is full, adding a new key throws out the least recently used
one.

TLDR
- A dict gives O(1) lookup from key to node. A doubly linked list keeps the usage order.
- The most recently used node sits next to the right dummy, the least recently used next to the
  left dummy.
- On get or put, move the node to the right end. When over capacity, remove the node right after
  the left dummy and delete its key from the dict.

Key learning points
- Brute force keeps a list of keys in usage order, but moving or removing a key from the middle is
  O(n). The doubly linked list makes that O(1) because each node knows its neighbours.
- Two dummy nodes (left and right) mean I never have to special case an empty list or the ends.
- Each node stores its key as well as its value, so when I evict a node I know which key to delete
  from the dict.
- collections.OrderedDict with move_to_end and popitem(last=False) does this in a few lines, but
  interviewers usually want the hand-built version. LFU Cache is the harder follow-up.

Time: O(1) for get and put   Space: O(capacity)
"""


class Node:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.prev = None
        self.next = None


#my code
class LRUCache:
    def __init__(self, capacity):
        self.capacity = capacity
        self.cache = {}  # Maps key -> node, for O(1) lookup

        # Dummy ends. left.next is the least recently used, right.prev the most recently used
        self.left = Node(0, 0)
        self.right = Node(0, 0)
        self.left.next = self.right
        self.right.prev = self.left

    def remove(self, node):
        # Unlink the node by joining its neighbours to each other
        before = node.prev
        after = node.next
        before.next = after
        after.prev = before

    def insert(self, node):
        # Put the node just before the right dummy, marking it most recently used
        before = self.right.prev
        before.next = node
        node.prev = before
        node.next = self.right
        self.right.prev = node

    def get(self, key):
        if key not in self.cache:
            return -1
        node = self.cache[key]
        # Using a key makes it the most recently used, so move it to the right end
        self.remove(node)
        self.insert(node)
        return node.value

    def put(self, key, value):
        # If the key already exists, drop the old node first
        if key in self.cache:
            self.remove(self.cache[key])

        node = Node(key, value)
        self.cache[key] = node
        self.insert(node)

        # Over capacity, so evict the least recently used node
        if len(self.cache) > self.capacity:
            oldest = self.left.next
            self.remove(oldest)
            del self.cache[oldest.key]


if __name__ == "__main__":
    # Examples from the LeetCode problem
    lru = LRUCache(2)
    lru.put(1, 1)
    lru.put(2, 2)
    assert lru.get(1) == 1
    lru.put(3, 3)
    assert lru.get(2) == -1
    lru.put(4, 4)
    assert lru.get(1) == -1
    assert lru.get(3) == 3
    assert lru.get(4) == 4
    # My own extra edge cases
    single = LRUCache(1)
    single.put(1, 10)
    single.put(1, 20)
    assert single.get(1) == 20
    single.put(2, 30)
    assert single.get(1) == -1
    assert single.get(2) == 30
    update = LRUCache(2)
    update.put(1, 1)
    update.put(2, 2)
    update.put(1, 5)
    update.put(3, 3)
    assert update.get(2) == -1
    assert update.get(1) == 5
    print("all good")
