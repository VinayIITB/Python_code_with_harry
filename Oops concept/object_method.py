class Employee:
    language="Python"
    salary=12000000
    
    def getinfo(self):
        print(f"The salary and the language known by the programmer is {self.salary} and {self.language}")


vinay=Employee()
#vinay.language="Java Script"
vinay.getinfo()