"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        #Sort the intervals
        sorted_interval = sorted(intervals, key = lambda x: (x.start, x.end))
        temp_stack = []
        for interval in sorted_interval:
            if temp_stack and interval.start < temp_stack[-1].end:
                return False
            temp_stack.append(interval)
        return True