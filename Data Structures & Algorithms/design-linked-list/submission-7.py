
class nodeList:
    def __init__(self,val):
        self.val=val
        self.next=None
        self.prev=None
class MyLinkedList:

    def __init__(self):
        self.left=nodeList(None)
        self.right=nodeList(None)
        self.left.next=self.right
        self.right.prev=self.left
        

    def get(self, index: int) -> int:
        curr=self.left.next
        while curr and index>0:
            curr=curr.next
            index-=1
        if curr and curr!=self.right and index==0:
            return curr.val
        else:
            return -1        

        

    def addAtHead(self, val: int) -> None:
        new_node=nodeList(val)
        temp=self.left.next
        self.left.next=new_node
        new_node.prev=self.left
        temp.prev=new_node
        new_node.next=temp
        
        

    def addAtTail(self, val: int) -> None:
        new_node=nodeList(val)
        temp=self.right.prev
        self.right.prev=new_node
        new_node.next=self.right
        temp.next=new_node
        new_node.prev=temp
        

    def addAtIndex(self, index: int, val: int) -> None:
        if index<0:
            return
        new_node=nodeList(val)
        curr=self.left.next
        while curr and index>0:
            curr=curr.next
            index-=1
        if curr and index==0:
            temp=curr.prev
            curr.prev=new_node
            new_node.next=curr
            new_node.prev=temp
            temp.next=new_node
    def deleteAtIndex(self, index: int) -> None:
        if index<0:
            return
        curr=self.left.next
        while curr and index>0:
            curr=curr.next
            index-=1
        if curr and index==0 and curr!=self.right:
            temp=curr.prev
            curr.prev.next=curr.next 
            curr.next.prev=temp
        return    


        


# Your MyLinkedList object will be instantiated and called as such:
# obj = MyLinkedList()
# param_1 = obj.get(index)
# obj.addAtHead(val)
# obj.addAtTail(val)
# obj.addAtIndex(index,val)
# obj.deleteAtIndex(index)