class Solution:
    def addTwoNumbers(self, l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
        dummy_node = ListNode(0)
        cur = dummy_node
        def _add_num_to_node(node, val):
            #Given a node and a val->return a node with updated val
            carry, sum_val = (node.val+val)//10, (node.val + val)%10
            return (ListNode(sum_val), carry)
        #end def
        carry = 0
        while l1 or l2:
            if l1 and l2:
                cur.next, carry = _add_num_to_node(l1, l2.val+carry)
                l1 = l1.next
                l2 = l2.next
            elif l1:
                cur.next,carry = _add_num_to_node(l1, 0+carry)
                l1 = l1.next
            else:
                cur.next,carry = _add_num_to_node(l2, 0+carry)
                l2 = l2.next              
            #end if
            cur = cur.next
        #end while
        if carry:
            cur.next = ListNode(carry)
        #end if
        return dummy_node.next