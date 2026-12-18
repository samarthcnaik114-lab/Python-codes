class sam:
    def __init__(self,length,breadth):
        self.length = length
        self.breadth = breadth
    def area(self):
        print(f"the area of rectangle is : {self.length*self.breadth} ")


s1 = sam(10,30)

s1.area()
