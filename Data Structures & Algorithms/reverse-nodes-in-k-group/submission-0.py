# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        temp_stack = deque()
        cur = head
        result_head = ListNode(0) #Dummy-node
        result_cur = result_head
        while cur:
            if len(temp_stack) == k:
                while temp_stack:
                    elem = temp_stack.pop()
                    result_cur.next = elem
                    result_cur = result_cur.next
                #end while
                #print(f'Finished processing stack')
            #end if
            temp = cur.next
            cur.next = None
            temp_stack.append(cur)
            cur = temp
        #end while
        temp_stack_len = len(temp_stack)
        while temp_stack:
            if temp_stack_len == k:
                elem = temp_stack.pop()
            else:
                elem = temp_stack.popleft()
            result_cur.next = elem
            result_cur = result_cur.next
        #end while
        #print(f'Finished processing stack')
        #print(result_head)
        #print(temp_stack)
        return result_head.next
