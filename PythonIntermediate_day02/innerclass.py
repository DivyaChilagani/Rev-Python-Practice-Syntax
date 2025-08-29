#outer class
class Color:
    def __init__(self):
        self.name = 'Green'
        self.lg = self.LightGreen() # inner class invocation

    def show(self):
        print('Name:', self.name)

    # inner class created with the name LightGreen
    class LightGreen:
        def __init__(self):
            self.name = 'Light Green'
            self.code = '024avc'

        def display(self):
            print('Name:', self.name)
            print('Code:', self.code)

outer = Color()    #outer class object creation
outer.show()       #outer class method invocation

inner = outer.lg    #inner class object creation
inner.display()     #inner class method invocation