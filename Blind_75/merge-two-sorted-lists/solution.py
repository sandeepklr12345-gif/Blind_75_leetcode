# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def mergeTwoLists(self, list1, list2):
        """
        :type list1: Optional[ListNode]
        :type list2: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        if not list1 or not list2:
            return list1 or list2
        dummy = ListNode()
        current = dummy
         
        while list1 and list2:
            if list1.val == list2.val:
                current.next = ListNode(list1.val)
                current = current.next
                current.next = ListNode(list2.val)
                current = current.next
                list1 = list1.next
                list2 = list2.next
            elif list1.val < list2.val:
                current.next = ListNode(list1.val)
                current = current.next
                list1 = list1.next
            else:
                current.next = ListNode(list2.val)
                current = current.next
                list2 = list2.next
        while list1:
            current.next = ListNode(list1.val)
            current = current.next
            list1 = list1.next
        while list2:
            current.next = ListNode(list2.val)
            current = current.next
            list2 = list2.next
        return dummy.next


