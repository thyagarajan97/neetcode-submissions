class MyHashSet:

    def __init__(self):
        self.arr = [None] * 10000 #Initialized to 10 elems
        

    def add(self, key: int) -> None:
        self.arr[hash(str(key))%(len(self.arr))] = key

    def remove(self, key: int) -> None:
        index = hash(str(key))%len(self.arr)
        if self.arr[index] == key:
            self.arr[index] = None #Reset value to None

    def contains(self, key: int) -> bool:
        index = hash(str(key))%len(self.arr)
        print(f'elem = {self.arr[index]}, key: {key}, hash-key: {hash(key)}, index: {index}')
        if self.arr[index] == key:
            return True
        return False
        


# Your MyHashSet object will be instantiated and called as such:
# obj = MyHashSet()
# obj.add(key)
# obj.remove(key)
# param_3 = obj.contains(key)