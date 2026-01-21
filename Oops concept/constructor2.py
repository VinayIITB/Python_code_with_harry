class Employee:
    language="Python"
    salary=12000000

    def __init__(self,name,language,salary):
        self.name=name
        self.language=language
        self.salary=salary
        print("I am a init constructor and i am created when an object is created")
    def getinfo(self):
        print(f"Language and salary is {self.language} and {self.salary}")


vinay=Employee("Vinay","Java-script",13000000)
print(vinay.name,vinay.language,vinay.salary)