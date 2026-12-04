"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        l1_sorted  = sorted(intervals, key = lambda x: (x.start, x.end))
        import heapq
        temp_list = []
        heapq.heapify(temp_list)
        meet_count = 0
        for elem in l1_sorted:
            if temp_list and temp_list[0][0] <= elem.start:
                heapq.heappop(temp_list)
            #end if
            heapq.heappush(temp_list, tuple([elem.end, elem.start]))
        #end for
        return len(temp_list)
        