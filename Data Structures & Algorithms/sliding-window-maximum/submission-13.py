class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        from collections import deque
        l1 = deque() #A monotonic increasing deque
        l = 0
        result_max = []
        for r in range(len(nums)):
            while l1 and nums[l1[-1]] < nums[r]:
                #print(f'Removing element from right')
                #Need to remove elems from the queue
                l1.pop()
            #end while
            l1.append(r)
            #print([nums[i] for i in l1])
            if (r - l + 1) == k:
                #print(f'Sliding window')
                #get the max-val
                result_max.append(nums[l1[0]])
                l+=1 #Slide the window
                if l > l1[0]: #If after sliding the window has moved ahead
                    elem = l1.popleft()
                    #print(f'Removing element {nums[elem]} from left')
                #end if
            #end if
        #end for
        return result_max

