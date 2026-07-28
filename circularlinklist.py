class node:
    def __init__(self,item = None , next = None):
        self.data= item
        self.next= next

class circular_linked_list:

    def __init__(self):
        self.last = None
    def is_empty(self):
        return self.last == None
    def insert_at_first(self,item):
        n = node(item)
        if self.is_empty():
            n.next = n
            self.last = n 
        else:
            n.next = self.last.next
            self.last.next = n 


    def insert_at_last(self,item):
        n = node(item)
        if self.is_empty():
            n.next = n
            self.last = n
        else:
            n.next = self.last.next
            self.last.next = n
            self.last = n



    def delete_at_first(self):
        if not self.is_empty():
            if self.last.next == self.last:
                self.last = None
            else:
                self.last.next = self.last.next.next

    def delete_at_last(self):
        if not self.is_empty():
            if self.last.next == self.last:
                self.last = None
            else:
                temp = self.last.next
                while temp.next != self.last:
                    temp = temp.next
                temp.next = self.last.next
                self.last = temp