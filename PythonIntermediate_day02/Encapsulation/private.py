class Private:
    def __init__(self):
        self.__salary = 50000

    def salary(self):
        return self.__salary
    
ob = Private()
print(ob.salary())
print(ob.__salary)