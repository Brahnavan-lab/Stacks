class Stack():
    #constructor
    def __init__(self,n):
        self.stack = []
        self.maxsize=n
    def push(self,value):
        if len(self.stack) >=10:
            print("Stack is full")
        else:
            self.stack.append(value)
            self.display()
    def pop(self):
        if len(self.stack) <=0:
            print("Stack is empty")
        else: 
            self.stack.pop(-1)
            self.display()
    def Clear(self):
        self.stack = []
    def top(self):
        print(self.stack[-1])
    def is_empty(self):
        if len(self.stack) == 0:
            print("True")
        else:
            print("False")
    def display(self):
        print(self.stack)
    def size(self):
        print(len(self.stack))

S = Stack(10)
S.push(5)
S.push(10)
S.push(15)
S.pop()





