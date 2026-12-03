class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        #n1 should be minimuum of the 2 lists to make the number of searches less
        n1 = nums1
        n2 = nums2
        if len(n1) > len(n2):
            #swap n1, n2
            n1, n2 = n2, n1
        #end if
        no_of_left_elems = 0
        #Find if we have even or odd num of elements
        if (len(n1) + len(n2))%2 == 0:
            #even
            no_of_left_elems = (len(n1) + len(n2))//2 
        else:
            #odd
            no_of_left_elems = (len(n1) + len(n2))//2 + 1
        #end if
        l = 0 #no elems from n1
        r = len(n1)
        while l<=r:
            m1 = (l + r)//2#No of elems from n1
            m1_index = m1-1
            m2 = no_of_left_elems - m1 #No of elems from n2
            m2_index = m2 - 1
            #print(f'no_of_left_elems: {no_of_left_elems}, m1: {m1}, m2: {m2}, l = {l}, r = {r}')
            l1 = float('-inf') if (m1_index < 0 or m1_index >= len(n1)) else n1[m1_index]
            l2 = float('-inf') if (m2_index < 0 or m2_index >= len(n2)) else n2[m2_index]
            r1 = float('inf') if (m1_index+1 < 0 or m1_index+1 >= len(n1)) else n1[m1_index+1]
            r2 = float('inf') if (m2_index+1 < 0 or m2_index+1 >= len(n2)) else n2[m2_index+1]
            #print(f'l1: {l1}, l2: {l2}, r1: {r1}, r2: {r2}')
            if l1 <= r2 and l2 <= r1:
                #found mid
                if (len(n1) + len(n2))%2 == 0:
                    #print('Even nos')
                    #even no of elems
                    return (max(l1, l2) + min(r1, r2))/2
                #end if
                return max(l1, l2)
            #end if mid is found
            if l1 > r2:
                r = m1 - 1
                #print(f'Shifting right')
            else:
                l = m1+1
                #print(f'Shifting left')
            #end if
        #end while
    #end def findMedianSortedArrays
#end Soltuion



