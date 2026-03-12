class Node:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.prev = None
        self.next = None

class LRUCache:
    def __init__(self, capacity):
        self.capacity = capacity
        self.cache = {}
        self.head = Node(0, 0)
        self.tail = Node(0, 0)
        self.head.next = self.tail
        self.tail.prev = self.head
    
    def _remove(self, node):
        node.prev.next = node.next
        node.next.prev = node.prev
    
    def _add_to_head(self, node):
        node.next = self.head.next
        node.prev = self.head
        self.head.next.prev = node
        self.head.next = node
    
    def get(self, key):
        if key in self.cache:
            node = self.cache[key]
            self._remove(node)
            self._add_to_head(node)
            return node.value
        return -1
    
    def put(self, key, value):
        if key in self.cache:
            self._remove(self.cache[key])
        node = Node(key, value)
        self._add_to_head(node)
        self.cache[key] = node
        if len(self.cache) > self.capacity:
            lru = self.tail.prev
            self._remove(lru)
            del self.cache[lru.key]

if __name__ == "__main__":
    print("\n=== LRU CACHE ===")
    capacity = int(input("Enter cache capacity: "))
    cache = LRUCache(capacity)
    
    while True:
        print("\n" + "="*40)
        print("1. Put (key, value)")
        print("2. Get (key)")
        print("3. Exit")
        choice = input("Enter choice: ")
        
        if choice == '1':
            key = int(input("Enter key: "))
            value = int(input("Enter value: "))
            cache.put(key, value)
            print(f"✓ Added ({key}, {value}) to cache")
        elif choice == '2':
            key = int(input("Enter key: "))
            result = cache.get(key)
            if result == -1:
                print(f"✗ Key {key} not found")
            else:
                print(f"✓ Value: {result}")
        elif choice == '3':
            break
