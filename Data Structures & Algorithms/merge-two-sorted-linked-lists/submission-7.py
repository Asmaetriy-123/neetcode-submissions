# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        #the moment we finish iterating over one of them we exit the loop.
        curr_1=list1
        curr_2=list2
        #filling the merged list with a dummy value first
        #curr_3=0
        #but maybe we need to define the third list as a ListNode first
        list3=ListNode(0)
        #idk if i should've used list3=self.ListNode(0) (since the ListNode() is another class and we're using it inside the solution class and last time we said even if we're inside the same class and we want sth to be used by any metjod inside the same class then we should use the self keyword)
        curr_3=list3
        while curr_1 and curr_2:
            if curr_1.val<curr_2.val :
                curr_3.next=curr_1
                
                curr_1=curr_1.next
            elif curr_1.val==curr_2.val:
                curr_3.next=curr_1
                curr_1=curr_1.next 
                #curr_2=curr_2.next 
            else:
                curr_3.next=curr_2
                curr_2=curr_2.next
            curr_3=curr_3.next    
        #if one of the lists ended before the other one :
        #here list1 got empty  and list2 still has elements
        if not curr_1 and curr_2:
            curr_3.next=curr_2
            #here list2 got empty but list1 still has elements inside
        elif not  curr_2 and curr_1:
            curr_3.next=curr_1          
        return list3.next              
                 

        