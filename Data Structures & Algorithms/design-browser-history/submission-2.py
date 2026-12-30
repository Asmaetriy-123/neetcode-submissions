class tab:
    def __init__(self,url=""):
        self.url=url
        self.next=None
        self.prev=None
class BrowserHistory:

    def __init__(self, homepage: str):
        self.homepage=tab(homepage)
        self.curr=self.homepage
    def visit(self, url: str) -> None:
        new_tab=tab(url)
        new_tab.prev=self.curr
        self.curr.next=new_tab
        self.curr=self.curr.next
    def back(self, steps: int) -> str:
        count=0
        while self.curr.prev and count!=steps:
                self.curr=self.curr.prev
                count+=1
        if count<=steps:
            return self.curr.url      
    def forward(self, steps: int) -> str:
        count=0
        while self.curr.next and count!=steps:
                self.curr=self.curr.next
                count+=1
        if count<=steps:
            return self.curr.url    
        


# Your BrowserHistory object will be instantiated and called as such:
# obj = BrowserHistory(homepage)
# obj.visit(url)
# param_2 = obj.back(steps)
# param_3 = obj.forward(steps)