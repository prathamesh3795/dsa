class Node:
    def __init__(self,data):
        self.data=data
        self.next=None

class Link:
    def __init__(self):
        self.head=None

    def add(self,new_node):
        if self.head==None:
            self.head=new_node

        else:
            temp=self.head
            while temp.next:
                temp=temp.next
            temp.next=new_node

        

        