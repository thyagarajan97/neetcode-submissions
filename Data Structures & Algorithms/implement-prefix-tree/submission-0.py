class TrieNode:
    def __init__(self):
        self.isendofword = False
        self.child = dict()

class PrefixTree:

    def __init__(self):
        self.root = TrieNode()
        

    def insert(self, word: str) -> None:
        cur = self.root
        for char in word:
            #We can either create a new-node or attach to existing node
            if char not in cur.child:
                #print(f'Creaing new node for {char}')
                cur.child[char] = TrieNode()
            #end if
            #Update cur pointer
            cur = cur.child[char]
        #end for
        cur.isendofword = True
    #end for

    def search(self, word: str) -> bool:
        cur = self.root
        for char in word:
            #We can either create a new-node or attach to existing node
            if char not in cur.child:
                return False
            #end if
            cur = cur.child[char]
        #end for
        if not cur.isendofword:
            return False
        return True     

    def startsWith(self, prefix: str) -> bool:
        cur = self.root
        for char in prefix:
            if char not in cur.child:
                return False
            cur = cur.child[char]
        #end for
        return True
        