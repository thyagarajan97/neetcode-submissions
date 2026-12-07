class MedianFinder:
    import heapq

    def __init__(self):
        self.min_heap = []
        heapq.heapify(self.min_heap)
        self.max_heap = []
        heapq.heapify(self.max_heap)

    def addNum(self, num: int) -> None:
        if not self.min_heap and not self.max_heap:
            #Insert to min-heap
            heapq.heappush(self.min_heap, num)
            return
        #end if
        #Compare if we want to insert in the lower-half or upper-half
        if num >= self.min_heap[0]: #Need to insert in the min-heap; i.e upper half
            heapq.heappush(self.min_heap, num)
        else:
            heapq.heappush(self.max_heap, -1*num)
        #end if
        #Check the diff in length of both the heaps
        if abs(len(self.min_heap) - len(self.max_heap)) < 2:
            return
        if len(self.min_heap) > len(self.max_heap):
            #Need to pop from min and push to max
            elem = heapq.heappop(self.min_heap)
            heapq.heappush(self.max_heap, -1 * elem)
        else:
            #Need to pop from max and push to min
            elem = -1 * heapq.heappop(self.max_heap)
            heapq.heappush(self.min_heap, elem)          
        #end if

    def findMedian(self) -> float:
        if len(self.min_heap) == len(self.max_heap):
            return ((self.min_heap[0] + (-1*self.max_heap[0]))/2)
        elif len(self.min_heap) > len(self.max_heap):
            return self.min_heap[0]
        else:
            return -1*self.max_heap[0]
        #end else
        