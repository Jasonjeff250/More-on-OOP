#create the class
class Employee:
    #constructor
    def __init__(self):
        print("Employee created")
    #create a destructor
    def __del__(self):
        print("Destructor called")
#function to create the object
def create_obj():
    print("Making object...")
    ob=Employee()
    return ob #output the object of the class
print('Calling the object')
obj=create_obj()
print("program end....")
