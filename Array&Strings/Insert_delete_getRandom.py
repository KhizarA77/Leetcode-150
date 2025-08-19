class RandomizedSet:
    def __init__(self):
        self.map = {}
        self.store = []
        
    def insert(self, val: int) -> bool:
        if val in self.map:
            return False
        self.store.append(val)
        self.map[val] = len(self.store) - 1
        return True
    
    def remove(self, val: int) -> bool:
        if val not in self.map:
            return False
        
        index = self.map[val]
        last_element = self.store[-1]
        
        self.store[index] = last_element
        self.map[last_element] = index
        
        self.store.pop()
        del self.map[val]
        
        return True
        
    def getRandom(self) -> int:
        import random
        return random.choice(self.store)