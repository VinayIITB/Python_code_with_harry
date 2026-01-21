"""
Dunder method are those method which is automatically called ,
when the object is created
"""
class Employee:
    language="python"
    salary=12000000

    def __init__(self):
        print("I am creating when the object is created")
    def getinfo(self):
        print(f"Language is {self.language} and the salary is {self.salary}")

vinay=Employee()
vinay.getinfo()