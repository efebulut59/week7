class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None
        
class DoubleLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None

    def add_front(self, new):
        if self.head is None:
            self.head = new
            self.tail = new

        else:
            new.next = self.head
            self.head.prev = new
            self.head = new

    def add_tail(self, new):
        if self.tail is None:
            self.head = new
            self.tail = new

        else:
            self.tail.next = new
            new.prev = self.tail
            self.tail = new

    def add_between(self, search, new):
        temp = None
        if self.head is None:
            self.head = new
            self.tail = new
        else:
            temp = self.head
        while temp is not None and temp.data != search.data:
            print(f"new: {new.data} search: {search.data} temp: {temp.data}")
            temp = temp.next

        if temp is None:
            print("not found")
            pass
        else:
            new.prev = temp.prev
            new.next = temp

        if temp.prev is not None:
            temp.prev.next = new
        else:
            self.head = new

        temp.prev = new


    def reverse(self):
        temp = self.tail
        while temp is not None:
            print(temp.data)
            temp = temp.prev

ll = DoubleLinkedList()
n1 = Node("1")
n2 = Node("2")
n3 = Node("3")
n4 = Node("4")

ll.add_front(n1)
ll.add_tail(n2)
ll.add_tail(n3)
ll.add_tail(n4)
ll.reverse()


         


        
     
               
            
        



          

        


        

 


    
