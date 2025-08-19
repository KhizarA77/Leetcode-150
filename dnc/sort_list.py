# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def sortList(self, head: Optional[ListNode]) -> Optional[ListNode]:

        def getMid(node):
            prev = None
            slow = node
            fast = node

            while fast and fast.next:
                prev = slow
                slow = slow.next
                fast = fast.next.next
            prev.next = None
            return slow
        
        def merge(node1, node2):
            dummy = ListNode()
            curr = dummy
            while node1 and node2:
                if node1.val <= node2.val:
                    curr.next = node1
                    node1 = node1.next
                else:
                    curr.next = node2
                    node2 = node2.next
                curr = curr.next
            if node1:
                curr.next = node1
            if node2:
                curr.next = node2
            return dummy.next

        def dnc(node):
            if not node or not node.next:
                return node

            left = node
            right = getMid(node)
            l = dnc(left)
            r = dnc(right)
            return merge(l, r)
        return dnc(head)
        