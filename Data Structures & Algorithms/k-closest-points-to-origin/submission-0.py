class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        import heapq
        import math
        
        #K-smallest elements
        return heapq.nsmallest(k, points, lambda x: math.dist((x[0], x[1]), (0,0)))
