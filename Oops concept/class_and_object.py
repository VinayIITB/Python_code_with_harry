class Employee:
    language="Python"
    salary=1200000
    
    def getinfo(self):
        print(f"The salary of vinay is {self.salary},and the language known is {self.language}")


vinay=Employee()
# print(vinay.language,vinay.salary)
vinay.getinfo()