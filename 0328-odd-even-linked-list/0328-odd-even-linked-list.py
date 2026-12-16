# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def oddEvenList(self, head):
        """
        :type head: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        if head is None or head.next is None:
            return head

        odd = head
        even = head.next
        even_hd = even

        while even is not None and even.next is not None:
            odd.next = odd.next.next
            odd = odd.next
            even.next = even.next.next
            even = even.next

        odd.next = even_hd

        return head    


        if not head or not head.next:
            return head  # Empty list or single node - nothing to rearrange

        odd = head          # Pointer for odd-positioned nodes
        even = head.next    # Pointer for even-positioned nodes
        even_head = even    # Remember where even group starts

        # Traverse the list, rearranging odd and even nodes
        while even and even.next:
            odd.next = odd.next.next    # Connect current odd to next odd
            odd = odd.next              # Move odd pointer forward
            even.next = even.next.next  # Connect current even to next even
            even = even.next            # Move even pointer forward

        # Append the even list to the end of the odd list
        odd.next = even_head

        return head

        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna