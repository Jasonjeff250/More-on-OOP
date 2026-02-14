#code to calculate the perimeter and area of a rectangle#taking input from the user with the use of methods, functions and constructors
class Rectangle:
    #constructor to set the values of length and breadth
    def __init__(self):
        self.length=0
        self.breadth=0
    #method to get the input from the user
    def get_input(self):
        self.length=float(input("Enter the length of the rectangle:"))
        self.breadth=float(input("Enter the breadth of the rectangle:"))
    #method to calculate the area of the rectangle
    def area(self):
        return self.length*self.breadth
    #method to calculate the perimeter of the rectangle
    def perimeter(self):
        return 2*(self.length+self.breadth)
#object to execute the methods in the class
rect=Rectangle()
rect.get_input()
print("Area of the rectangle:",rect.area())
print("Perimeter of the rectangle:",rect.perimeter())
