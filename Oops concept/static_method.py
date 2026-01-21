"""
if any mothod is not doing any good work means 
it only print the things then passing whole object as a parameter is not good 
so for that method we cannot pass any parameter we make that method as a static method 
and then print the things which is inside that method

"""
class Employee:
    language="python"
    salary=12000000
    def get_info(self):
        print(f"salary and the language is {self.salary} and {self.language}")
    @staticmethod
    def print_things():
        print("Hii i am printing the things")


vinay=Employee()
vinay.get_info()
vinay.print_things()