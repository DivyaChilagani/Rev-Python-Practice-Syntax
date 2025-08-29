class Parent():
    def show(self):
        print("Inside Parent")

class Child(Parent):
    def show(self):

        #calling the parent's class
        #method
        super().show() #invoking the super class method
        print("Inside child")

obj = Child()
obj.show()