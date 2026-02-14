#create class
class IOString():
    #Conductor-set the values to the variables
    def __init__(self):
        #assign a blank value to my var
        self.str1=""
        #method- get input from user
    def get_input(self):
            self.str1=input("Enter String:")#accessed str1 from constructor, assign it the user input
        #method-print the sting uppercase
    def print_string(self):
            print("Result:",self.str1.upper())#accessed str1 and converted it to uppercase
#object - execute the methods in the class
ob=IOString()
ob.get_input()
ob.print_string()
                  
        